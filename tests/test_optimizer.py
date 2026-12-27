from codemind.optimizer import optimization_suggestions

def test_reports_long_lines_and_whitespace(tmp_path):
    (tmp_path / "sample.py").write_text("x = 1   \n" + "y = '" + ("a" * 130) + "'\n", encoding="utf-8")
    kinds = {item["kind"] for item in optimization_suggestions(tmp_path)}
    assert "trailing-whitespace" in kinds
    assert "long-line" in kinds
