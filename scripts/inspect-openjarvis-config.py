from pathlib import Path
import json
import re
import tomllib

path = Path(r"C:\Users\GOD\.openjarvis\config.toml")
data = tomllib.loads(path.read_text(encoding="utf-8"))
sensitive = re.compile(r"api[_-]?key|token|secret|password|credential|authorization|cookie|private[_-]?key", re.I)

def sanitize(value, key=""):
    if sensitive.search(key):
        return "[REDACTED]"
    if isinstance(value, dict):
        return {k: sanitize(v, k) for k, v in value.items()}
    if isinstance(value, list):
        return [sanitize(item, key) for item in value]
    if isinstance(value, str) and len(value) > 300:
        return value[:300] + " …[truncated]"
    return value

print(json.dumps(sanitize(data), indent=2, ensure_ascii=False, default=str))
