#!/bin/bash

PROJECT_NAME="secure-rag"

echo "Creating project structure: $PROJECT_NAME"

# Root directory
mkdir -p $PROJECT_NAME
cd $PROJECT_NAME || exit 1

# App structure
mkdir -p app/api/routes
mkdir -p app/core
mkdir -p app/services
mkdir -p app/models
mkdir -p app/workers
mkdir -p app/vectorstore

# Docker structure
mkdir -p docker

# Create files
touch app/main.py

touch app/api/routes/documents.py
touch app/api/routes/query.py
touch app/api/deps.py

touch app/core/config.py
touch app/core/logging.py

touch app/services/minio_service.py
touch app/services/ingestion_service.py
touch app/services/embedding_service.py
touch app/services/retrieval_service.py
touch app/services/rag_service.py

touch app/models/document.py

touch app/workers/tasks.py

touch app/vectorstore/faiss_store.py

touch docker/api.Dockerfile
touch docker/worker.Dockerfile

touch docker-compose.yml
touch requirements.txt
touch README.md

echo "✅ Project structure created successfully."
