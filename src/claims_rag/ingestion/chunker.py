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

        start = end
        
    return chunks

