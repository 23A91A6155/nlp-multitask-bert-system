#!/bin/bash
# Quick Start Script for Multi-Task NLP System

set -e

echo "================================================================"
echo "🚀 STARTING MULTI-TASK NLP SYSTEM"
echo "================================================================"
echo ""

# Check prerequisites
echo "[1] Checking prerequisites..."
if ! command -v docker &> /dev/null; then
    echo "❌ Docker not found. Please install Docker Desktop."
    exit 1
fi
echo "✓ Docker installed"

if ! command -v docker-compose &> /dev/null; then
    echo "⚠️  docker-compose command not found, trying 'docker compose'..."
fi
echo "✓ Docker Compose available"

# Start services
echo ""
echo "[2] Starting services..."
docker compose up --build -d
echo "✓ Services started (background)"

# Wait for services to be healthy
echo ""
echo "[3] Waiting for services to be healthy (up to 5 minutes)..."
for i in {1..60}; do
    if docker compose exec -T mlflow curl -f http://localhost:5000/health &>/dev/null && \
       docker compose exec -T nlp-api curl -f http://localhost:8000/health &>/dev/null; then
        echo "✓ All services healthy!"
        break
    fi
    echo "   Waiting... ($i/60)"
    sleep 5
done

# Check final status
echo ""
echo "[4] Service Status:"
docker compose ps

# Print access information
echo ""
echo "================================================================"
echo "✅ SYSTEM READY"
echo "================================================================"
echo ""
echo "📊 Access Points:"
echo "  - MLflow UI:     http://localhost:5000"
echo "  - API Health:    http://localhost:8000/health"
echo "  - API Docs:      http://localhost:8000/docs"
echo "  - API ReDoc:     http://localhost:8000/redoc"
echo ""
echo "📝 Example API Calls:"
echo ""
echo "Sentiment Analysis:"
echo '  curl -X POST http://localhost:8000/predict/sentiment \'
echo '    -H "Content-Type: application/json" \'
echo '    -d "{\"text\":\"I love this!\"}"'
echo ""
echo "NER:"
echo '  curl -X POST http://localhost:8000/predict/ner \'
echo '    -H "Content-Type: application/json" \'
echo '    -d "{\"text\":\"John works at Apple in Silicon Valley.\"}"'
echo ""
echo "QA:"
echo '  curl -X POST http://localhost:8000/predict/qa \'
echo '    -H "Content-Type: application/json" \'
echo '    -d "{\"context\":\"The sky is blue.\",\"question\":\"What color is the sky?\"}"'
echo ""
echo "Metrics:"
echo '  curl http://localhost:8000/metrics'
echo ""
echo "📋 View Logs:"
echo "  docker compose logs -f nlp-api"
echo "  docker compose logs -f mlflow"
echo ""
echo "🛑 Stop Services:"
echo "  docker compose down"
echo ""
echo "================================================================"
