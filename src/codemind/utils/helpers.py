from pathlib import Path

IGNORED_DIRS = {
    ".git", ".venv", "venv", "node_modules", "dist", "build",
    "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache",
    ".idea", ".vscode", "coverage", "vendor"
}
SECRET_NAMES = {
    ".env", ".env.local", ".env.production", "id_rsa", "id_ed25519",
    "credentials.json", "secrets.json"
}
SECRET_SUFFIXES = (".pem", ".key", ".p12", ".pfx")

def is_secret_file(path: Path) -> bool:
    name = path.name.lower()
    return name in SECRET_NAMES or name.startswith(".env.") or name.endswith(SECRET_SUFFIXES)

def is_ignored_path(path: Path) -> bool:
    return any(part in IGNORED_DIRS for part in path.parts)
