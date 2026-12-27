from collections import Counter
from pathlib import Path
from .utils.file_utils import iter_project_files

EXTENSIONS = {
    ".py": "Python", ".js": "JavaScript", ".jsx": "JavaScript",
    ".mjs": "JavaScript", ".cjs": "JavaScript", ".ts": "TypeScript",
    ".tsx": "TypeScript", ".java": "Java", ".c": "C", ".h": "C",
    ".cc": "C++", ".cpp": "C++", ".cxx": "C++", ".hpp": "C++",
    ".cs": "C#", ".go": "Go", ".rs": "Rust", ".php": "PHP",
    ".rb": "Ruby", ".swift": "Swift", ".kt": "Kotlin", ".kts": "Kotlin",
    ".dart": "Dart", ".html": "HTML", ".htm": "HTML", ".css": "CSS",
    ".scss": "CSS", ".sql": "SQL", ".sh": "Shell", ".bash": "Shell",
    ".ps1": "PowerShell", ".pl": "Perl", ".r": "R", ".lua": "Lua",
    ".scala": "Scala",
}
MANIFEST_HINTS = {
    "pyproject.toml": "Python", "requirements.txt": "Python",
    "Pipfile": "Python", "package.json": "JavaScript",
    "tsconfig.json": "TypeScript", "Cargo.toml": "Rust",
    "go.mod": "Go", "pom.xml": "Java", "build.gradle": "Java",
    "build.gradle.kts": "Kotlin", "composer.json": "PHP",
    "Gemfile": "Ruby", "pubspec.yaml": "Dart",
    "Package.swift": "Swift", "CMakeLists.txt": "C++",
}

def detect_languages(root: str | Path) -> dict[str, int]:
    root = Path(root).resolve()
    counts = Counter()
    for path in iter_project_files(root):
        language = EXTENSIONS.get(path.suffix.lower())
        if language:
            counts[language] += 1
        if path.name in MANIFEST_HINTS:
            counts[MANIFEST_HINTS[path.name]] += 1
    return dict(sorted(counts.items(), key=lambda item: (-item[1], item[0])))
