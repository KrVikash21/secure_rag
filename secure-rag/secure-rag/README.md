# Secure RAG Assistant for Regulated Environments

## Overview
This project implements a Retrieval-Augmented Generation (RAG) system designed for
internal policy and audit document search in regulated, air-gapped environments
such as BFSI organizations.

The system prioritizes:
- Security
- Deterministic behavior
- Auditability
- Offline operation

## Architecture
- FastAPI for API services
- MinIO for secure document storage
- Celery + Redis for background ingestion
- FAISS for vector similarity search
- LangChain for LLM orchestration
- Optional vLLM for local inference

## Key Features
- Secure PDF ingestion with background processing
- Deterministic chunking and embedding generation
- Semantic search with similarity scoring
- Context-controlled LLM responses
- Evaluation pipelines to detect hallucinations
- Containerized deployment with network isolation

## Security Considerations
- No outbound internet access
- Local embedding and inference models
- Strict service-to-service communication
- Structured prompts with refusal handling
- Audit-friendly logging and traceability

## Running the System

```bash
docker-compose up --build
```
Access API:

FastAPI: http://localhost:8000

MinIO Console: http://localhost:9001

Evaluation

Run offline evaluation:

python evaluation/evaluate_rag.py

Intended Use

This system is designed for internal enterprise usage only and is not intended
for public-facing conversational applications.

License

Internal / Educational Use