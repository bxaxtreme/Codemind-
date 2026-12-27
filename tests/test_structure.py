from codemind.structure import analyze_structure

def test_structure_warns_when_readme_missing(tmp_path):
    result = analyze_structure(tmp_path)
    assert any("README" in warning for warning in result["warnings"])
