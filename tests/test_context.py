from codemind.context import select_context_files

def test_context_ranks_keyword_matches(tmp_path):
    (tmp_path / "README.md").write_text("project overview", encoding="utf-8")
    (tmp_path / "auth.py").write_text("def authenticate_user(): pass", encoding="utf-8")
    result = select_context_files(tmp_path, ["authenticate"])
    assert result[0]["path"] == "auth.py"
