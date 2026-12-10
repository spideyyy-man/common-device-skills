"""Fail-closed policy validation; never launches workers or reads credentials."""
from __future__ import annotations
import json
import re
from pathlib import Path, PurePosixPath, PureWindowsPath
from jsonschema import Draft202012Validator, FormatChecker
from typing import Any

RUNTIMES={"claude_code","gemini_cli","antigravity_cli","codex_cli"}
SECRET_SEGMENTS={".env",".account",".ssh",".aws",".azure",".gnupg","secrets","secret","credentials","credential","auth.json","cookies","browser-profiles","tokens","private-keys","id_rsa","id_ed25519",".git"}
SECRET_TEXT=re.compile(r"(?i)(api[_-]?key|access[_-]?token|refresh[_-]?token|password|client[_-]?secret|private[_-]?key|authorization\s*:\s*bearer)")
SHA256=re.compile(r"^[a-f0-9]{64}$")
SCHEMA=json.loads((Path(__file__).with_name("dispatch-envelope.schema.json")).read_text(encoding="utf-8"))
SCHEMA_VALIDATOR=Draft202012Validator(SCHEMA, format_checker=FormatChecker())

def _relative(value: Any, field: str, errors: list[str], allow_sensitive: bool=False):
    if not isinstance(value,str) or not value.strip():
        errors.append(f"{field}: expected relative path"); return None
    win=PureWindowsPath(value); posix=PurePosixPath(value.replace("\\","/"))
    if win.is_absolute() or win.drive or posix.is_absolute() or ".." in posix.parts:
        errors.append(f"{field}: absolute path/traversal forbidden"); return None
    if not allow_sensitive and any(x.lower() in SECRET_SEGMENTS for x in posix.parts):
        errors.append(f"{field}: sensitive path forbidden"); return None
    return Path(*posix.parts)

def _inside(root: Path, candidate: Path) -> bool:
    try: candidate.resolve(strict=False).relative_to(root.resolve(strict=False)); return True
    except (ValueError,OSError,RuntimeError): return False

def validate_envelope(envelope: dict[str,Any], *, expected_project_root: str) -> list[str]:
    errors=[]
    if not isinstance(envelope,dict): return ["envelope: expected object"]
    errors.extend(f"schema: {err.message}" for err in SCHEMA_VALIDATOR.iter_errors(envelope))
    if envelope.get("schema_version")!="1.0": errors.append("schema_version: unsupported")
    if envelope.get("runtime") not in RUNTIMES or envelope.get("worker_id") not in RUNTIMES: errors.append("runtime: not allowlisted")
    if envelope.get("runtime")!=envelope.get("worker_id"): errors.append("runtime: worker mismatch")
    if envelope.get("capability_level") not in {"READ","PROPOSE"}: errors.append("capability_level: only READ/PROPOSE enabled")
    if envelope.get("allowed_commands")!=[]: errors.append("allowed_commands: disabled in Stage 1")
    expected=Path(expected_project_root).resolve(strict=False)
    try: root=Path(envelope.get("canonical_project_root")).resolve(strict=False)
    except (TypeError,OSError,RuntimeError): root=expected; errors.append("canonical_project_root: invalid")
    if root!=expected: errors.append("canonical_project_root: does not match approved root")
    try:
        worktree=Path(envelope.get("worktree_path")).resolve(strict=False)
        if worktree==root or not _inside(root,worktree): errors.append("worktree_path: must be a dedicated path inside approved root")
    except (TypeError,OSError,RuntimeError): errors.append("worktree_path: invalid")
    try:
        artifact=Path(envelope.get("artifact_root")).resolve(strict=False)
        if artifact==root or not _inside(root,artifact): errors.append("artifact_root: must be inside approved project root and separate from project root")
    except (TypeError,OSError,RuntimeError): errors.append("artifact_root: invalid")
    refs=envelope.get("context_refs",[])
    if not isinstance(refs,list): errors.append("context_refs: expected array")
    else:
        for i,ref in enumerate(refs):
            if not isinstance(ref,dict): errors.append(f"context_refs[{i}]: expected object"); continue
            rel=_relative(ref.get("path"),f"context_refs[{i}].path",errors)
            if rel is not None and not _inside(root,root/rel): errors.append(f"context_refs[{i}]: outside root")
    for field in ("in_scope_paths","denied_paths"):
        vals=envelope.get(field,[])
        if not isinstance(vals,list): errors.append(f"{field}: expected array"); continue
        for i,value in enumerate(vals):
            rel=_relative(value,f"{field}[{i}]",errors,allow_sensitive=(field=="denied_paths"))
            if rel is not None and not _inside(root,root/rel): errors.append(f"{field}[{i}]: outside root")
    own=envelope.get("file_ownership",{})
    if not isinstance(own,dict) or own.get("owner_id")!=envelope.get("worker_id"): errors.append("file_ownership.owner_id: mismatch")
    elif own.get("paths")!=envelope.get("in_scope_paths"): errors.append("file_ownership.paths: must equal in_scope_paths")
    approval=envelope.get("approval_scope",{}); network=envelope.get("network_policy",{})
    if envelope.get("provider_class")=="hosted" and approval.get("data_egress_acknowledged") is not True: errors.append("approval: hosted data-egress acknowledgement required")
    if not isinstance(approval.get("data_egress_acknowledged"),bool): errors.append("approval: egress acknowledgement must be explicit")
    if network.get("mode")=="none" and network.get("allowed_domains")!=[]: errors.append("network: domains forbidden when disabled")
    if network.get("mode")=="approved_provider" and not network.get("allowed_domains"): errors.append("network: explicit provider domain allowlist required")
    action="dispatch_read" if envelope.get("capability_level")=="READ" else "dispatch_propose"
    if approval.get("action")!=action: errors.append("approval.action: capability mismatch")
    if approval.get("approved_by_owner") is not True: errors.append("approval: owner confirmation required")
    h=envelope.get("approval_preview_hash")
    if not isinstance(h,str) or not SHA256.fullmatch(h): errors.append("approval_preview_hash: expected SHA-256")
    if envelope.get("data_classification") not in {"public","internal","confidential"}: errors.append("data_classification: restricted/unknown data forbidden")
    timeout=envelope.get("timeout_seconds")
    if not isinstance(timeout,int) or not 1<=timeout<=600: errors.append("timeout_seconds: outside 1..600")
    size=envelope.get("result_size_limit")
    if not isinstance(size,int) or not 1024<=size<=20*1024*1024: errors.append("result_size_limit: outside 1 KiB..20 MiB")
    objective=envelope.get("objective","")
    if isinstance(objective,str) and SECRET_TEXT.search(objective): errors.append("objective: secret-like credential text forbidden")
    return errors
