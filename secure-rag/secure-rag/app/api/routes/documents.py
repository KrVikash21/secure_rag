from fastapi import APIRouter, UploadFile
from app.services.minio_service import upload_file
from app.workers.tasks import ingest_document

router = APIRouter()

@router.post("/upload")
async def upload_document(file: UploadFile):
    path = f"/tmp/{file.filename}"
    with open(path, "wb") as f:
        f.write(await file.read())

    upload_file("documents", file.filename, path)

    ingest_document.delay(file.filename)
    return {"status": "uploaded", "doc": file.filename}
