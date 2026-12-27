from pathlib import Path
from .analyzer import analyze_project

def validate_project(root: str | Path) -> dict:
    report = analyze_project(root)
    checks = [
        {"name": "project_directory", "passed": True, "detail": "Project directory exists."},
        {"name": "source_files_detected", "passed": bool(report["languages"]),
         "detail": "At least one recognized language was detected." if report["languages"] else "No recognized source language detected."},
        {"name": "readme_present", "passed": not any("No README" in warning for warning in report["structure"]["warnings"]),
         "detail": "README present." if not any("No README" in warning for warning in report["structure"]["warnings"]) else "README missing."},
        {"name": "possible_secrets", "passed": not report["security_indicators"],
         "detail": "No configured secret markers found." if not report["security_indicators"] else f"{len(report['security_indicators'])} possible secret indicator(s) found."},
    ]
    return {"root": report["root"], "passed": all(item["passed"] for item in checks), "checks": checks}
