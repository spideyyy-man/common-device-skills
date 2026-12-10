import copy, hashlib, tempfile, unittest
from pathlib import Path
from policy import validate_envelope

def sample(root):
 return {
  "schema_version":"1.0","dispatch_id":"dsp_"+"a"*24,"parent_task_id":"task-1","idempotency_key":"idempotency-key-0001",
  "project_id":"synthetic","canonical_project_root":str(root),"worktree_path":str(root/".worktrees"/"d1"),"base_revision":"a"*40,
  "worker_id":"claude_code","runtime":"claude_code","runtime_version":"2.1.332","provider_class":"local",
  "objective":"Review synthetic project files.","context_refs":[{"path":"README.md","start_line":1}],
  "data_classification":"internal","acceptance_criteria":["Return a JSON summary."],"in_scope_paths":["src"],
  "denied_paths":[".env",".git","secrets"],"capability_level":"READ","allowed_commands":[],
  "network_policy":{"mode":"none","allowed_domains":[]},"file_ownership":{"owner_id":"claude_code","paths":["src"]},
  "dependencies":[],"timeout_seconds":120,"deadline":"2026-12-01T18:00:00+05:30","stop_conditions":["Stop after review."],
  "cancellation_token_ref":"local://dispatch-1/cancel","output_schema":{"type":"object"},"artifact_root":str(root/".worker-results"/"d1"),
  "result_size_limit":1048576,"approval_id":"approval-1",
  "approval_scope":{"action":"dispatch_read","approved_by_owner":True,"data_egress_acknowledged":False},
  "approval_preview_hash":hashlib.sha256(b"preview").hexdigest()
 }

class PolicyTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); self.root=Path(self.tmp.name).resolve(); self.env=sample(self.root)
 def tearDown(self): self.tmp.cleanup()
 def check(self,e): return validate_envelope(e,expected_project_root=str(self.root))
 def test_valid_envelope_passes(self): self.assertEqual(self.check(self.env),[])
 def test_arbitrary_commands_blocked(self):
  e=copy.deepcopy(self.env); e["allowed_commands"]=["powershell -Command Remove-Item"]; self.assertTrue(any("allowed_commands" in x for x in self.check(e)))
 def test_write_capability_blocked(self):
  e=copy.deepcopy(self.env); e["capability_level"]="WRITE_SCOPED"; self.assertTrue(any("capability_level" in x for x in self.check(e)))
 def test_hosted_egress_requires_ack(self):
  e=copy.deepcopy(self.env); e["provider_class"]="hosted"; self.assertTrue(any("data-egress" in x for x in self.check(e)))
 def test_path_traversal_and_absolute_path_blocked(self):
  for path in (r"C:\Users\GOD\.env","../../outside.txt"):
   e=copy.deepcopy(self.env); e["context_refs"]=[{"path":path}]; self.assertTrue(any("absolute path/traversal" in x for x in self.check(e)))
 def test_sensitive_context_path_blocked(self):
  for path in ("config/auth.json",r"config\\auth.json"):
   e=copy.deepcopy(self.env); e["context_refs"]=[{"path":path}]; self.assertTrue(any("sensitive path" in x for x in self.check(e)))
 def test_symlink_escape_blocked(self):
  outside=self.root.parent/(self.root.name+"-outside"); outside.mkdir(exist_ok=True); link=self.root/"escape"
  try: link.symlink_to(outside,target_is_directory=True)
  except (OSError,NotImplementedError): self.skipTest("Symlink creation unavailable")
  e=copy.deepcopy(self.env); e["context_refs"]=[{"path":"escape/secret.txt"}]; self.assertTrue(any("outside root" in x for x in self.check(e)))
 def test_owner_approval_and_preview_hash_required(self):
  e=copy.deepcopy(self.env); e["approval_scope"]["approved_by_owner"]=False; e["approval_preview_hash"]="bad"
  errors=self.check(e); self.assertTrue(any("owner confirmation" in x for x in errors)); self.assertTrue(any("SHA-256" in x for x in errors))
 def test_file_ownership_must_match_scope(self):
  e=copy.deepcopy(self.env); e["file_ownership"]["paths"]=["src","docs"]; self.assertTrue(any("file_ownership.paths" in x for x in self.check(e)))
 def test_network_allowlist_required(self):
  e=copy.deepcopy(self.env); e["network_policy"]={"mode":"approved_provider","allowed_domains":[]}; self.assertTrue(any("allowlist" in x for x in self.check(e)))
 def test_secret_like_objective_rejected(self):
  for objective in ("Use api_key=supersecret","Authorization: Bearer abc123"):
   e=copy.deepcopy(self.env); e["objective"]=objective; self.assertTrue(any("secret-like" in x for x in self.check(e)))
 def test_schema_rejects_missing_fields_and_unknown_fields(self):
  e=copy.deepcopy(self.env); e.pop("project_id"); e["unexpected"]="value"
  errors=self.check(e); self.assertTrue(any("project_id" in x for x in errors)); self.assertTrue(any("unexpected" in x for x in errors))
 def test_artifact_root_must_remain_inside_project(self):
  e=copy.deepcopy(self.env); e["artifact_root"]=str(self.root.parent/"outside-artifacts")
  self.assertTrue(any("artifact_root" in x for x in self.check(e)))

if __name__=="__main__": unittest.main(verbosity=2)
