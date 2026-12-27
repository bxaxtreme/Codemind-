import json
from pathlib import Path
from .utils.file_utils import read_text_safe

INDICATORS = {
    "FastAPI": {"files": set(), "needles": ("fastapi",)},
    "Django": {"files": set(), "needles": ("django",)},
    "Flask": {"files": set(), "needles": ("flask",)},
    "React": {"files": set(), "needles": ('"react"', "'react'")},
    "Next.js": {"files": set(), "needles": ("next",)},
    "Express": {"files": set(), "needles": ("express",)},
    "Discord.py": {"files": set(), "needles": ("discord.py", "discord.py")},
    "Discord.js": {"files": set(), "needles": ("discord.js",)},
    "Spring Boot": {"files": set(), "needles": ("spring-boot",)},
    "Laravel": {"files": {"artisan"}, "needles": ("laravel/framework",)},
    "Flutter": {"files": set(), "needles": ("flutter:",)},
    "React Native": {"files": set(), "needles": ("react-native",)},
}

MANIFESTS = ("pyproject.toml", "requirements.txt", "Pipfile", "package.json",
             "pom.xml", "build.gradle", "build.gradle.kts", "composer.json",
             "pubspec.yaml", "Cargo.toml")

def detect_frameworks(root: str | Path) -> list[str]:
    root = Path(root).resolve()
    texts = []
    for name in MANIFESTS:
        path = root / name
        if path.is_file():
            text = read_text_safe(path, 500_000)
            if text:
                texts.append(text.lower())
    package = root / "package.json"
    if package.is_file():
        try:
            data = json.loads(read_text_safe(package) or "{}")
            texts.append(json.dumps(data).lower())
        except (ValueError, TypeError):
            pass
    combined = "\n".join(texts)
    found = []
    for framework, spec in INDICATORS.items():
        file_hit = any((root / name).exists() for name in spec["files"])
        text_hit = any(needle in combined for needle in spec["needles"])
        if file_hit or text_hit:
            found.append(framework)
    return sorted(set(found))
