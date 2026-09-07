from pathlib import Path

from claims_rag.ingestion.loader import parse_metadata
from claims_rag.ingestion.metadata import extract_metadata


def test_metadata_uses_file_and_parent() -> None:
    assert extract_metadata(Path("data/policies/example.txt")) == {"filename": "example.txt", "category": "policies"}


def test_parse_metadata() -> None:
    text = """---
policy_number: POL-2026-001
line_of_business: commercial_property
state: IL
document_type: policy
---

Commercial Property Coverage Form
"""

    metadata, content = parse_metadata(text)

    assert metadata["policy_number"] == "POL-2026-001"
    assert metadata["line_of_business"] == "commercial_property"
    assert metadata["state"] == "IL"
    assert metadata["document_type"] == "policy"
    assert content == "Commercial Property Coverage Form"
