from codemind.framework_detector import detect_frameworks

def test_detects_fastapi(tmp_path):
    (tmp_path / "requirements.txt").write_text("fastapi>=0.100\nuvicorn\n", encoding="utf-8")
    assert "FastAPI" in detect_frameworks(tmp_path)
