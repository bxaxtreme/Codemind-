from pathlib import Path
from .utils.file_utils import iter_project_files, read_text_safe

def select_context_files(root: str | Path, keywords: list[str] | None = None,
                         max_files: int = 40, max_file_bytes: int = 80_000) -> list[dict]:
    root = Path(root).resolve()
    keywords = [word.lower() for word in (keywords or []) if word.strip()]
    ranked = []
    for path in iter_project_files(root):
        relative = str(path.relative_to(root))
        text = read_text_safe(path, max_file_bytes)
        if text is None:
            continue
        score = sum(relative.lower().count(word) * 3 for word in keywords)
        score += sum(text.lower().count(word) for word in keywords)
        if not keywords and path.name.lower() in {"readme.md", "pyproject.toml", "package.json", "Cargo.toml", "go.mod"}:
            score += 1
        ranked.append((score, relative, len(text.encode("utf-8"))))
    ranked.sort(key=lambda item: (-item[0], item[1]))
    return [
        {"path": path, "score": score, "bytes": size}
        for score, path, size in ranked[:max_files]
    ]
