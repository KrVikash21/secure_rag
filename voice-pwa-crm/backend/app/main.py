from fastapi import FastAPI
from app.schemas import ExtractRequest, ExtractResponse
from app.extractor import extract
from fastapi.middleware.cors import CORSMiddleware

#add cors middleware
origins = [
    "http://localhost",
    "http://localhost:3000",
    "http://localhost:5173",
]

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.post("/extract", response_model=ExtractResponse)
def extract_data(req: ExtractRequest):
    return extract(req.transcript)
