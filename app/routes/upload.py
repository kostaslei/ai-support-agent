from fastapi import APIRouter, File, UploadFile
from services.chunking import chunk_text
from services.store import add_chunks
from services.embeddings import embed_text


router = APIRouter()

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    content = await file.read()
    text = content.decode("utf-8", errors="ignore")

    chunks = chunk_text(text)

    add_chunks(chunks, embed_text)

    return {
        "message": "File processed",
        "chunks_added": len(chunks)
    }