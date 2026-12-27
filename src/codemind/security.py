from pathlib import Path
from .utils.file_utils import iter_project_files, read_text_safe

SECRET_PATTERNS = ("-----begin private key-----", "aws_secret_access_key", "ghp_")

def scan_secret_indicators(root: str | Path) -> list[dict]:
    root = Path(root).resolve()
    findings = []
    for path in iter_project_files(root):
        text = read_text_safe(path, 100_000)
        if text is None:
            continue
        lower = text.lower()
        for pattern in SECRET_PATTERNS:
            if pattern in lower:
                findings.append({
                    "file": str(path.relative_to(root)),
                    "kind": "possible-hardcoded-secret",
                    "message": "Possible credential marker detected; inspect locally and rotate if genuine."
                })
                break
    return findings
