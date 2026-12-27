from codemind.analyzer import analyze_project

def test_analyze_project(tmp_path):
    (tmp_path / "README.md").write_text("# Demo", encoding="utf-8")
    (tmp_path / "main.py").write_text("print('hello')", encoding="utf-8")
    report = analyze_project(tmp_path)
    assert report["languages"]["Python"] == 1
    assert report["structure"]["file_count"] == 2
