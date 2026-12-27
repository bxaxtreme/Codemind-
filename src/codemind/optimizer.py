from pathlib import Path
from .duplication import find_duplicate_lines
from .utils.file_utils import iter_project_files, read_text_safe

def optimization_suggestions(root: str | Path) -> list[dict]:
    root = Path(root).resolve()
    suggestions = []
    for path in iter_project_files(root):
        text = read_text_safe(path, 200_000)
        if text is None:
            continue
        lines = text.splitlines()
        for number, line in enumerate(lines, 1):
            if line.rstrip() != line and line.strip():
                suggestions.append({
                    "file": str(path.relative_to(root)), "line": number,
                    "kind": "trailing-whitespace",
                    "message": "Remove trailing whitespace using the project's formatter."
                })
            if len(line) > 120:
                suggestions.append({
                    "file": str(path.relative_to(root)), "line": number,
                    "kind": "long-line",
                    "message": "Review whether this line can be made easier to read."
                })
    for item in find_duplicate_lines(root):
        suggestions.append({
            "file": ", ".join(item["occurrences"]), "line": None,
            "kind": "repeated-line",
            "message": f"Potential repeated line found at {len(item['occurrences'])} locations; review whether shared logic is appropriate."
        })
    return suggestions
