from codemind.language_detector import detect_languages

def test_detects_languages_and_skips_venv(tmp_path):
    (tmp_path / "main.py").write_text("print('hi')", encoding="utf-8")
    (tmp_path / "app.ts").write_text("const x: number = 1", encoding="utf-8")
    ignored = tmp_path / "node_modules"
    ignored.mkdir()
    (ignored / "lib.js").write_text("ignored", encoding="utf-8")
    result = detect_languages(tmp_path)
    assert result["Python"] == 1
    assert result["TypeScript"] == 1
    assert "JavaScript" not in result
