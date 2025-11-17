#!/bin/bash

echo "🚀 Setting up AI Agentic Project Delivery Platform..."

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

# Check if .env exists, if not copy from .env.example
if [ ! -f .env ]; then
    echo "📝 Creating .env file from .env.example..."
    cp .env.example .env
    echo "⚠️  Please update .env with your configuration, especially OPENAI_API_KEY"
    echo "Press Enter to continue after updating .env, or Ctrl+C to exit"
    read
fi

# Create necessary directories
echo "📁 Creating directories..."
mkdir -p backend/alembic/versions
mkdir -p deployment/docker/ssl
mkdir -p logs

# Build and start services
echo "🐳 Building Docker containers..."
docker-compose build

echo "🚀 Starting services..."
docker-compose up -d

# Wait for PostgreSQL to be ready
echo "⏳ Waiting for database to be ready..."
sleep 10

# Run database migrations
echo "📊 Running database migrations..."
docker-compose exec -T backend alembic upgrade head

# Create initial admin user
echo "👤 Creating initial admin user..."
docker-compose exec -T backend python scripts/create_admin.py || echo "Note: Admin user creation script needs to be implemented"

echo "✅ Setup complete!"
echo ""
echo "🌐 Access the application:"
echo "   - Frontend: http://localhost:3000"
echo "   - Backend API: http://localhost:8000"
echo "   - API Docs: http://localhost:8000/docs"
echo "   - MinIO Console: http://localhost:9001"
echo ""
echo "📝 Default credentials (if admin user was created):"
echo "   Email: admin@example.com"
echo "   Password: admin123"
echo ""
echo "🛑 To stop the application: docker-compose down"
echo "🔄 To view logs: docker-compose logs -f"
