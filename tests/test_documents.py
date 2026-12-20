from rag_slim.documents import load_documents


def test_loads_only_supported_file(tmp_path):
    (tmp_path / "rag-slim-project.md").write_text("# The rag-slim project", encoding="utf-8")
    (tmp_path / "diagram.png").write_bytes(b"x")

    docs = load_documents(tmp_path)

    assert [d.source for d in docs] == ["rag-slim-project.md"]

def test_skips_empty_and_whitespace_only_files(tmp_path):
    (tmp_path / "empty.txt").write_text("", encoding="utf-8")
    (tmp_path / "blank.md").write_text("   \n  \t ", encoding="utf-8")
    (tmp_path / "notes.txt").write_text("Real content", encoding="utf-8")

    docs = load_documents(tmp_path)

    assert [d.source for d in docs] == ["notes.txt"]
    assert docs[0].text == "Real content"


def test_returns_empty_list_when_folder_has_no_files(tmp_path):
    (tmp_path / "subfolder").mkdir()

    docs = load_documents(tmp_path)

    assert docs == []