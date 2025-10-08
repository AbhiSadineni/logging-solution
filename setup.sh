#!/bin/bash

# Setup script for FastAPI logging with Alloy and Loki

echo "Setting up FastAPI logging with Alloy..."

# Create necessary directories
mkdir -p logs loki-data grafana-data

# Set proper permissions
chmod 755 logs

echo "Starting services with Docker Compose..."
docker-compose up -d

echo "Services started!"
echo ""
echo "Access your services:"
echo "- FastAPI app: http://localhost:8000"
echo "- Grafana: http://localhost:3000 (admin/admin)"
echo "- Loki API: http://localhost:3100"
echo "- Alloy UI: http://localhost:12345"
echo ""
echo "To view logs:"
echo "docker-compose logs -f fastapi-app"
echo ""
echo "To stop services:"
echo "docker-compose down"
