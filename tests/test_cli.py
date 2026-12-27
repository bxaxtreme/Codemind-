from codemind.cli import main

def test_version(capsys):
    assert main(["version"]) == 0
    assert "CODEMIND" in capsys.readouterr().out

def test_analyze_json(tmp_path, capsys):
    (tmp_path / "main.py").write_text("print('ok')", encoding="utf-8")
    assert main(["analyze", str(tmp_path), "--json"]) == 0
    assert '"languages"' in capsys.readouterr().out
