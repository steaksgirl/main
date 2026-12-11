from claims_rag.domain.document import Document, DocumentChunk

# size 800: make chunks of 800 characters with 120 characters of overlap; overlap helps prevent
# chopping an important sentence in the middle at a chunk boundary.
# Overlap gives adjacent chunks some shared context, helping retrieval find meaningful passages.
def chunk_document(document: Document, size: int = 800, overlap: int = 120) -> list[DocumentChunk]:
    if size <= overlap:
        raise ValueError("size must be greater than overlap")
    
    text = document.content.strip()
    chunks = []
    start = 0

    while start < len(text):
        end = min(len(text), start + size)

        # Find the last space within the chunk boundary.
        if end < len(text):
            boundary = text.rfind(" ", start, end)

            if boundary > start:
                end = boundary

        chunk_text = text[start:end].strip()

        chunks.append(DocumentChunk(
            chunk_id=f"{document.document_id}:{len(chunks)}", 
            document_id=document.document_id,
            text=chunk_text, 
            category=document.category,
            metadata=document.metadata
        ))

        if end == len(text):
            break

        # Calculate the proposed next starting position.
        next_start = max(start + 1, end - overlap)

        # Move forward to a word boundary if we're inside a word.
        while next_start < end and not text[next_start].isspace():
            next_start += 1

        # If no word boundary was found, use character-based overlap.
        if next_start >= end:
            next_start = end - overlap

        start = next_start

    return chunks

