from codemind.validator import validate_project

def test_validator_flags_missing_readme(tmp_path):
    (tmp_path / "main.py").write_text("print('ok')", encoding="utf-8")
    result = validate_project(tmp_path)
    assert not result["passed"]
    assert any(check["name"] == "readme_present" and not check["passed"] for check in result["checks"])
