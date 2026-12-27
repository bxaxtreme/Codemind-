from pathlib import Path
from .language_detector import detect_languages
from .framework_detector import detect_frameworks
from .structure import analyze_structure
from .security import scan_secret_indicators

def analyze_project(root: str | Path) -> dict:
    path = Path(root).expanduser().resolve()
    if not path.exists() or not path.is_dir():
        raise ValueError(f"Project path is not a directory: {path}")
    return {
        "root": str(path),
        "languages": detect_languages(path),
        "frameworks": detect_frameworks(path),
        "structure": analyze_structure(path),
        "security_indicators": scan_secret_indicators(path),
    }
