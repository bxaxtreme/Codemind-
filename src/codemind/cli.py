import argparse
import json
import sys
from . import __version__
from .analyzer import analyze_project
from .structure import analyze_structure
from .optimizer import optimization_suggestions
from .validator import validate_project

def _parser():
    parser = argparse.ArgumentParser(prog="codemind", description="Read-only project analysis and AI coding skill tools.")
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("analyze", "structure", "optimize", "validate"):
        command = sub.add_parser(name)
        command.add_argument("path", nargs="?", default=".")
        command.add_argument("--json", action="store_true", dest="as_json")
    sub.add_parser("version")
    return parser

def main(argv=None):
    args = _parser().parse_args(argv)
    if args.command == "version":
        print(f"CODEMIND {__version__}")
        return 0
    try:
        if args.command == "analyze":
            result = analyze_project(args.path)
        elif args.command == "structure":
            result = analyze_structure(args.path)
        elif args.command == "optimize":
            result = {"suggestions": optimization_suggestions(args.path)}
        else:
            result = validate_project(args.path)
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    if args.as_json:
        print(json.dumps(result, indent=2))
    else:
        print(_format(args.command, result))
    if args.command == "validate" and not result["passed"]:
        return 1
    return 0

def _format(command, result):
    if command == "analyze":
        lines = [f"Project: {result['root']}", "Languages:"]
        lines.extend(f"  - {name}: {count}" for name, count in result["languages"].items())
        lines.append("Frameworks: " + (", ".join(result["frameworks"]) or "None detected"))
        lines.append(f"Files: {result['structure']['file_count']}")
        lines.extend("Warning: " + warning for warning in result["structure"]["warnings"])
        lines.extend("Security: " + item["message"] for item in result["security_indicators"])
        return "\n".join(lines)
    if command == "structure":
        return "\n".join([
            f"Files: {result['file_count']}",
            f"Directories: {result['directory_count']}",
            *[f"Warning: {item}" for item in result["warnings"]]
        ])
    if command == "optimize":
        items = result["suggestions"]
        return "\n".join([f"Suggestions: {len(items)}"] + [
            f"- {item['kind']} | {item['file']} | {item['message']}" for item in items
        ])
    return "\n".join([
        f"Validation: {'PASSED' if result['passed'] else 'ISSUES FOUND'}",
        *[f"[{'OK' if item['passed'] else 'WARN'}] {item['name']}: {item['detail']}" for item in result["checks"]]
    ])
