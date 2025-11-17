# Quick Start Guide

Get the AI Agentic Project Delivery Platform up and running in minutes!

## Prerequisites

- Docker & Docker Compose installed
- OpenAI API key (get one at https://platform.openai.com)
- 8GB RAM minimum
- 20GB free disk space

## Quick Start (5 minutes)

### 1. Clone and Configure

```bash
git clone <repository-url>
cd agentic-delivery-platform

# Copy environment template
cp .env.example .env

# Edit .env and add your OpenAI API key
nano .env  # or use your preferred editor
```

**Important:** Update these variables in `.env`:
```
OPENAI_API_KEY=your_actual_api_key_here
JWT_SECRET_KEY=generate_a_random_secret_key
```

### 2. Run Setup Script

```bash
chmod +x scripts/setup.sh
./scripts/setup.sh
```

This script will:
- ✅ Check prerequisites
- ✅ Build Docker containers
- ✅ Start all services
- ✅ Run database migrations
- ✅ Create initial admin user

### 3. Access the Platform

Once setup completes, access:

- **Frontend Application**: http://localhost:3000
- **API Documentation**: http://localhost:8000/docs
- **Backend API**: http://localhost:8000
- **MinIO Console**: http://localhost:9001 (minioadmin/minioadmin)

### 4. Login

Default credentials:
- Email: `admin@example.com`
- Password: `admin123`

**⚠️ Change these credentials immediately in production!**

## Common Commands

### Start the platform
```bash
docker-compose up -d
```

### Stop the platform
```bash
docker-compose down
```

### View logs
```bash
docker-compose logs -f
```

### View specific service logs
```bash
docker-compose logs -f backend
docker-compose logs -f frontend
```

### Rebuild after code changes
```bash
docker-compose down
docker-compose build
docker-compose up -d
```

### Access database
```bash
docker-compose exec postgres psql -U postgres -d project_delivery
```

### Run migrations
```bash
docker-compose exec backend alembic upgrade head
```

## First Steps

### 1. Create Your First Project

1. Click **"New Project"** button on dashboard
2. Fill in project details:
   - Project name
   - Client name
   - Methodology (Agile/Waterfall/Hybrid)
3. Upload documents (SOW, RFP, etc.)
4. Let AI analyze and generate setup
5. Review and adjust AI suggestions
6. Launch your project!

### 2. Explore AI Agents

**Conversational Agent**
- Click the chat icon (💬) in bottom-right
- Ask questions about your project
- Request actions like "Add a risk about vendor delay"

**RAID Log Agent**
- Automatically monitors project communications
- Suggests risks, assumptions, issues, and dependencies
- Review suggestions in RAID Log section

**Deliverable Quality Agent**
- Request AI to generate deliverable content
- Set acceptance criteria
- Get quality scores and feedback
- Iterate until DoR/DoD met

**Onboarding Agent**
- Add team members to your project
- Click "Start Onboarding" for new members
- Agent creates personalized onboarding journey
- Secure link sent via email

### 3. Explore Features

**Dashboard**
- Overview of all projects
- Project health scores
- Team metrics
- Quick access to deliverables and RAID items

**Project Phases**
- Navigate through: Prepare → Imagine → Build → Test → Run
- View deliverables for each phase
- Track progress and completion

**Deliverables**
- Create manually or with AI
- Set acceptance criteria
- Request quality checks
- Track DoR/DoD compliance

**RAID Log**
- View all risks, assumptions, issues, dependencies
- AI-suggested items highlighted
- Filter by type, severity, status
- Assign owners and track mitigation

**Knowledge Base**
- Upload project documents
- Semantic search across all content
- AI uses this for contextual responses

**Audit Trail**
- Complete log of all actions
- User and AI activities tracked
- Compliance-ready reports

## Troubleshooting

### Services won't start

```bash
# Check Docker is running
docker ps

# View detailed logs
docker-compose logs

# Reset everything
docker-compose down -v
docker-compose up -d
```

### Database connection errors

```bash
# Wait for PostgreSQL to be ready (can take 30 seconds)
docker-compose logs postgres

# Manually run migrations
docker-compose exec backend alembic upgrade head
```

### Frontend not loading

```bash
# Check frontend logs
docker-compose logs frontend

# Rebuild frontend
docker-compose build frontend
docker-compose up -d frontend
```

### AI features not working

Check your OpenAI API key in `.env`:
```bash
# View current config (secrets hidden)
docker-compose config

# Update .env and restart
docker-compose restart backend
```

### Port conflicts

If ports 3000, 8000, 5432, 6379, 9000, or 8001 are in use:

1. Stop conflicting services
2. Or update ports in `docker-compose.yml`

## Production Deployment

For production deployment:

1. **Update `.env`**:
   - Change all default passwords
   - Use production database
   - Configure SMTP for emails
   - Set DEBUG=false

2. **Use external services**:
   - Managed PostgreSQL (AWS RDS, Azure Database)
   - Managed Redis (AWS ElastiCache, Azure Cache)
   - S3 or Azure Blob Storage (instead of MinIO)

3. **Enable HTTPS**:
   - Configure SSL certificates
   - Update nginx configuration
   - Use Let's Encrypt for free certs

4. **Scale services**:
   - Use Kubernetes (see `deployment/kubernetes/`)
   - Configure horizontal pod autoscaling
   - Set up monitoring and alerting

See [DEPLOYMENT.md](docs/deployment.md) for detailed production guide.

## Support

- **Documentation**: See [docs/](docs/) directory
- **Issues**: GitHub Issues
- **Email**: support@yourcompany.com

## Next Steps

- [ ] Explore the [API Documentation](http://localhost:8000/docs)
- [ ] Read [Architecture Guide](docs/architecture.md)
- [ ] Review [Best Practices](docs/best-practices.md)
- [ ] Set up [CI/CD Pipeline](docs/cicd.md)
- [ ] Configure [Monitoring](docs/monitoring.md)

---

**Happy Project Delivering! 🚀**
