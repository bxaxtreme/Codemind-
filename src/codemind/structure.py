from pathlib import Path
from .utils.file_utils import iter_project_files

def analyze_structure(root: str | Path) -> dict:
    root = Path(root).resolve()
    files = list(iter_project_files(root))
    directories = sorted({
        str(path.parent.relative_to(root))
        for path in files if path.parent != root
    })
    warnings = []
    if len(files) > 5000:
        warnings.append("Large source tree; consider narrowing analysis scope.")
    if not any((root / name).exists() for name in
               ("README.md", "README.rst", "README.txt")):
        warnings.append("No README file found at project root.")
    if not any((root / name).exists() for name in
               ("pyproject.toml", "package.json", "Cargo.toml", "go.mod",
                "pom.xml", "build.gradle", "composer.json", "Gemfile")):
        warnings.append("No common project manifest detected at root.")
    return {
        "file_count": len(files),
        "directory_count": len(directories),
        "directories": directories[:100],
        "warnings": warnings,
    }
