import pytest
from pathlib import Path
from claims_rag.domain.document import Document
from claims_rag.ingestion.chunker import chunk_document

# Verify that chunking preserves all content while applying the requested overlap
def test_chunker_preserves_content() -> None:
    document = Document(document_id="d", source_path=Path("d.txt"), content="abcdef", category="policies")
    assert [c.text for c in chunk_document(document, size=4, overlap=1)] == ["abcd", "def"]

# Ensure chunking carries document metadata into the resulting chunks
def test_chunker_preserves_metadata() -> None:
    document = Document(
        document_id="d", 
        source_path=Path("d.txt"), 
        content="abcdef",
        category="policies",
        metadata={"policy_number": "POL-001"}
    )

    chunks = chunk_document(document, size=4, overlap=1)

    for chunk in chunks:
        assert chunk.document_id == document.document_id
        assert chunk.category == document.category
        assert chunk.metadata == document.metadata

def test_chunker_rejects_invalid_overlap() -> None:
    document = Document(
        document_id="d",
        source_path=Path("d.txt"),
        content="abcdef",
        category="policies",
    )

    # Test expects a ValueError to be raised when the overlap is equal to the size.
    # This is exception testing - how our code handles invalid input. 
    with pytest.raises(ValueError):
        chunk_document(document, size=4, overlap=4)

def test_chunker_preserves_whole_words() -> None:
    document = Document(
        document_id="d",
        source_path=Path("d.txt"),
        content="The insured reports water damage",
        category="policies",
    )

    chunks = chunk_document(document, size=20, overlap=0)

    assert [chunk.text for chunk in chunks] == [
        "The insured reports",
        "water damage",
    ]

def test_chunker_preserves_overlap() -> None:
    document = Document(
        document_id="d",
        source_path=Path("d.txt"),
        content="The insured reports water damage to the building",
        category="policies",
    )

    chunks = chunk_document(document, size=25, overlap=5)

    # Check that the chunks preserve word boundaries
    assert [chunk.text for chunk in chunks] == [
        "The insured reports",
        "reports water damage to",
        "damage to the building",
    ]