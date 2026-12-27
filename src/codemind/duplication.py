from collections import defaultdict
from pathlib import Path
from .utils.file_utils import iter_project_files, read_text_safe

def find_duplicate_lines(root: str | Path, minimum_occurrences: int = 3,
                         minimum_length: int = 30) -> list[dict]:
    root = Path(root).resolve()
    occurrences = defaultdict(list)
    for path in iter_project_files(root):
        text = read_text_safe(path, 200_000)
        if text is None:
            continue
        for number, line in enumerate(text.splitlines(), 1):
            normalized = " ".join(line.strip().split())
            if len(normalized) >= minimum_length and not normalized.startswith(("#", "//", "*")):
                occurrences[normalized].append(f"{path.relative_to(root)}:{number}")
    return [
        {"line": line, "occurrences": locations}
        for line, locations in occurrences.items()
        if len(locations) >= minimum_occurrences
    ]
