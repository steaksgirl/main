from pathlib import Path
from claims_rag.domain.document import DocumentChunk
from claims_rag.retrieval.retriever import Retriever


def test_retriever_returns_relevant_chunk() -> None:
    retriever = Retriever()
    retriever.store.add([DocumentChunk(chunk_id="1", document_id="policy", text="Sudden pipe discharge is covered.", category="policies")])
    assert retriever.retrieve("pipe discharge")[0].document_id == "policy"

def test_retriever_filters_by_metadata() -> None:
    retriever = Retriever()

    retriever.store.add([
        DocumentChunk(
            chunk_id="1",
            document_id="policy-001",
            text="Sudden pipe discharge is covered.",
            category="policies",
            metadata={"policy_number": "POL-2026-001"},
        ),
        DocumentChunk(
            chunk_id="2",
            document_id="policy-002",
            text="Sudden pipe discharge is covered.",
            category="policies",
            metadata={"policy_number": "POL-2026-002"},
        ),
    ])

    results = retriever.retrieve(
        "pipe discharge",
        filters={"policy_number": "POL-2026-001"},
    )

    assert len(results) == 1
    assert results[0].document_id == "policy-001"