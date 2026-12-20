import pytest

from rag_slim.chunking import chunk_documents, split_text
from rag_slim.documents import Document


@pytest.mark.parametrize("size, overlap", [(10, 2), (50, 10), (800, 100)])
def test_no_piece_is_longer_than_size(size, overlap):
    text = "word " * 500

    pieces = split_text(text, size, overlap)

    assert all(len(p) <= size for p in pieces)


def test_overlap_not_smaller_than_size_raises_error():
    with pytest.raises(ValueError):
        split_text("abc", size=10, overlap=10)


def test_consecutive_pieces_overlap():
    pieces = split_text("abcdefghij", size=4, overlap=1)

    assert pieces == ["abcd", "defg", "ghij"]


def test_empty_or_blank_text_returns_no_pieces():
    assert split_text("") == []
    assert split_text("   \n  ") == []


def test_prefers_to_cut_at_end_of_sentence():
    text = "First sentence. Second sentence is longer."

    pieces = split_text(text, size=30, overlap=5)

    assert pieces[0] == "First sentence."


def test_prefers_to_cut_at_paragraph_break():
    text = "Intro line\n\nSecond paragraph goes here"

    pieces = split_text(text, size=25, overlap=3)

    assert pieces[0] == "Intro line"


def test_chunk_documents_builds_ids_from_source_and_number():
    docs = [
        Document(source="a.md", text="abcdefghij"),
        Document(source="b.md", text="hi"),
    ]

    chunks = chunk_documents(docs, size=4, overlap=1)

    assert [c.id for c in chunks] == ["a.md#0", "a.md#1", "a.md#2", "b.md#0"]
    assert [c.source for c in chunks] == ["a.md", "a.md", "a.md", "b.md"]
