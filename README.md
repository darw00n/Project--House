# AI Agentic Project Delivery Platform

A comprehensive AI-powered platform for managing digital transformation projects, ERP implementations, and enterprise-scale project delivery with intelligent agents supporting PMO and delivery teams.

## 🎯 Overview

This platform leverages AI agents to automate and enhance project delivery across all phases - from project initialization through execution to completion. It combines traditional PMO capabilities with cutting-edge AI assistance to improve delivery quality, reduce risk, and enhance team productivity.

## ✨ Key Features

### 1. **Intelligent Project Initialization Wizard**
- **Inputs**: Statement of Work (SOW), Client Vision, RFP, Methodology
- **AI Processing**: Automatically analyzes inputs and generates:
  - Phase-based deliverables list
  - Team structure and role assignments
  - Governance framework
  - Project timeline and milestones
  - Risk assessment baseline
- **Admin Refinement**: Complete editing capabilities before platform activation

### 2. **Methodology-Driven Phase Management**
Supports standard project phases:
- **Prepare**: Discovery, planning, and setup
- **Imagine**: Design and architecture
- **Build**: Development and implementation
- **Test**: Quality assurance and validation
- **Run**: Deployment and operations

Each phase includes:
- Pre-populated deliverables from knowledge base
- AI-assisted deliverable creation
- Acceptance criteria management
- Quality scoring and readiness checks

### 3. **AI Agents Ecosystem**

#### **Conversational Agent**
- Natural language interaction
- Answers project-related questions
- Executes commands (add/update RAID items, create deliverables)
- Context-aware responses using project knowledge base
- Available 24/7 across all platform interfaces

#### **RAID Log Agent**
- **Real-time Monitoring**: Analyzes Teams transcripts, chat logs, emails
- **Intelligent Detection**: Identifies risks, assumptions, issues, dependencies
- **Proactive Suggestions**: Recommends adding, updating, or closing RAID items
- **Severity Scoring**: Automatically assesses impact and urgency
- **Trend Analysis**: Identifies patterns and recurring issues

#### **Notification Agent**
- **Role-based Alerts**: Targeted notifications by user role
- **Smart Timing**: Sends alerts based on criticality and user preferences
- **Multiple Channels**: Email, in-app, SMS, Teams integration
- **Escalation Rules**: Auto-escalates based on response time
- **Customizable**: Per-user and per-project notification settings

#### **Onboarding Agent**
- **Automated Process**: Creates personalized onboarding journeys
- **Email Integration**: Sends secure onboarding links
- **Interactive Guidance**: Step-by-step navigation
- **Knowledge Transfer**: Uses project-specific knowledge base
- **Progress Tracking**: Monitors completion and engagement
- **Role-specific Content**: Tailored materials by team member role

### 4. **Deliverable Quality Management**

#### **Definition of Ready (DoR) & Definition of Done (DoD)**
- Set acceptance criteria per deliverable
- AI-powered quality scoring (0-100%)
- Automated compliance checking
- Gap analysis and recommendations
- Version tracking and history

#### **Quality Check Process**
1. User initiates deliverable creation
2. AI generates content from templates and knowledge base
3. System compares against acceptance criteria
4. Scores readiness level with detailed feedback
5. Iterative improvement until criteria met

### 5. **Comprehensive Audit Trail**
- **Complete Logging**: Every AI action and user request
- **Immutable Records**: Tamper-proof audit logs
- **Searchable History**: Query by user, date, action type, entity
- **Compliance Ready**: Meets enterprise audit requirements
- **Analytics**: Insights into AI usage and impact

### 6. **Knowledge Base Management**
- **Document Repository**: SOW, project plans, specifications, templates
- **Meeting Transcripts**: Auto-indexed and searchable
- **Vector Search**: Semantic search across all content
- **Smart Curation**: AI organizes by relevance and project phase
- **Version Control**: Track document evolution
- **Access Control**: Role-based document permissions

### 7. **Live Project Status Dashboard**
- **Real-time Updates**: Instant reflection of all changes
- **Phase Progress**: Visual timeline with completion metrics
- **Deliverable Status**: Current state of all deliverables
- **Team Capacity**: Resource allocation and availability
- **RAID Summary**: Active risks, issues, and dependencies
- **Health Indicators**: Overall project health scoring

## 🏗️ Architecture

### Technology Stack

#### **Backend**
- **Framework**: FastAPI (Python 3.11+)
- **Database**: PostgreSQL 15+
- **Vector Database**: ChromaDB for knowledge base
- **Cache**: Redis for session and real-time data
- **Task Queue**: Celery with Redis broker
- **AI/ML**: OpenAI API (GPT-4), LangChain
- **Authentication**: JWT with refresh tokens
- **Real-time**: WebSockets (FastAPI WebSocket)

#### **Frontend**
- **Framework**: React 18+ with TypeScript
- **State Management**: Redux Toolkit
- **UI Library**: Material-UI (MUI) v5
- **Charts**: Recharts, D3.js
- **Forms**: React Hook Form with Zod validation
- **API Client**: Axios with React Query
- **Real-time**: Socket.io-client

#### **Infrastructure**
- **Containerization**: Docker, Docker Compose
- **Reverse Proxy**: Nginx
- **File Storage**: MinIO (S3-compatible)
- **Email**: SMTP (SendGrid, AWS SES)
- **Monitoring**: Prometheus, Grafana
- **Logging**: ELK Stack (Elasticsearch, Logstash, Kibana)

### System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                       Frontend (React)                       │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌───────────────┐  │
│  │ Wizard   │ │Dashboard │ │Deliverable││ Chat Interface│  │
│  │ UI       │ │          │ │ Manager  ││               │  │
│  └──────────┘ └──────────┘ └──────────┘ └───────────────┘  │
└────────────────────────┬────────────────────────────────────┘
                         │ REST API / WebSocket
┌────────────────────────┴────────────────────────────────────┐
│                    API Gateway (FastAPI)                     │
│  ┌────────────────────────────────────────────────────────┐ │
│  │              Authentication & Authorization            │ │
│  └────────────────────────────────────────────────────────┘ │
└─────┬──────────┬──────────┬──────────┬─────────────────────┘
      │          │          │          │
┌─────▼───┐ ┌───▼────┐ ┌───▼────┐ ┌───▼────────────────────┐
│Project  │ │Deliver-│ │ RAID   │ │   AI Agents Layer      │
│Service  │ │able    │ │Service │ │  ┌──────────────────┐  │
│         │ │Service │ │        │ │  │ Conversational   │  │
└────┬────┘ └───┬────┘ └───┬────┘ │  │     Agent        │  │
     │          │          │      │  ├──────────────────┤  │
┌────▼──────────▼──────────▼────┐ │  │ RAID Log Agent   │  │
│      PostgreSQL Database      │ │  ├──────────────────┤  │
│  ┌──────────┐  ┌───────────┐  │ │  │ Notification     │  │
│  │Projects  │  │Deliverable│  │ │  │     Agent        │  │
│  │Teams     │  │RAID       │  │ │  ├──────────────────┤  │
│  │Audit Log │  │Users      │  │ │  │ Onboarding Agent │  │
│  └──────────┘  └───────────┘  │ │  └──────────────────┘  │
└───────────────────────────────┘ └────────┬────────────────┘
                                           │
                    ┌──────────────────────▼────────────┐
                    │    Knowledge Base (ChromaDB)      │
                    │  ┌────────────────────────────┐   │
                    │  │ Document Embeddings        │   │
                    │  │ - SOW, RFP, Templates      │   │
                    │  │ - Meeting Transcripts      │   │
                    │  │ - Project Documentation    │   │
                    │  └────────────────────────────┘   │
                    └────────────────────────────────────┘
```

## 📊 Database Schema

### Core Entities

#### **Projects**
```sql
- id: UUID (PK)
- name: VARCHAR(255)
- description: TEXT
- methodology: ENUM(Agile, Waterfall, Hybrid)
- status: ENUM(Draft, Active, OnHold, Completed, Cancelled)
- phase: ENUM(Prepare, Imagine, Build, Test, Run)
- client_name: VARCHAR(255)
- start_date: DATE
- end_date: DATE
- created_by: UUID (FK -> Users)
- created_at: TIMESTAMP
- updated_at: TIMESTAMP
```

#### **Deliverables**
```sql
- id: UUID (PK)
- project_id: UUID (FK -> Projects)
- name: VARCHAR(255)
- description: TEXT
- phase: ENUM(Prepare, Imagine, Build, Test, Run)
- status: ENUM(NotStarted, InProgress, Review, Completed)
- ai_generated: BOOLEAN
- content: TEXT
- acceptance_criteria: JSONB
- quality_score: FLOAT (0-100)
- dor_met: BOOLEAN
- dod_met: BOOLEAN
- assigned_to: UUID (FK -> Users)
- due_date: DATE
- created_at: TIMESTAMP
- updated_at: TIMESTAMP
```

#### **RAID_Items**
```sql
- id: UUID (PK)
- project_id: UUID (FK -> Projects)
- type: ENUM(Risk, Assumption, Issue, Dependency)
- title: VARCHAR(255)
- description: TEXT
- severity: ENUM(Low, Medium, High, Critical)
- status: ENUM(Open, InProgress, Mitigated, Closed)
- ai_suggested: BOOLEAN
- source: VARCHAR(255) (e.g., "Teams Transcript", "User Input")
- owner: UUID (FK -> Users)
- created_at: TIMESTAMP
- updated_at: TIMESTAMP
- closed_at: TIMESTAMP
```

#### **Team_Members**
```sql
- id: UUID (PK)
- project_id: UUID (FK -> Projects)
- user_id: UUID (FK -> Users)
- role: VARCHAR(100) (e.g., PM, Developer, Architect)
- join_date: DATE
- onboarding_status: ENUM(NotStarted, InProgress, Completed)
- created_at: TIMESTAMP
```

#### **Audit_Logs**
```sql
- id: UUID (PK)
- project_id: UUID (FK -> Projects)
- user_id: UUID (FK -> Users) (nullable)
- agent_name: VARCHAR(100) (nullable)
- action_type: VARCHAR(100)
- entity_type: VARCHAR(100)
- entity_id: UUID
- changes: JSONB
- timestamp: TIMESTAMP
- ip_address: VARCHAR(45)
```

#### **Onboarding_Sessions**
```sql
- id: UUID (PK)
- project_id: UUID (FK -> Projects)
- team_member_id: UUID (FK -> Team_Members)
- token: VARCHAR(255) (unique)
- steps: JSONB
- current_step: INTEGER
- status: ENUM(Pending, InProgress, Completed)
- created_at: TIMESTAMP
- expires_at: TIMESTAMP
- completed_at: TIMESTAMP
```

#### **Knowledge_Documents**
```sql
- id: UUID (PK)
- project_id: UUID (FK -> Projects)
- title: VARCHAR(255)
- document_type: VARCHAR(100) (SOW, RFP, Transcript, etc.)
- file_path: VARCHAR(500)
- vector_id: VARCHAR(255) (reference to ChromaDB)
- uploaded_by: UUID (FK -> Users)
- uploaded_at: TIMESTAMP
- metadata: JSONB
```

## 🚀 Getting Started

### Prerequisites

- Docker & Docker Compose
- Python 3.11+
- Node.js 18+
- PostgreSQL 15+
- OpenAI API Key

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd agentic-delivery-platform
```

2. **Set up environment variables**
```bash
cp .env.example .env
# Edit .env with your configuration
```

Required environment variables:
```
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/project_delivery
REDIS_URL=redis://localhost:6379

# AI
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-4-turbo-preview

# Authentication
JWT_SECRET_KEY=your_secret_key
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Email
SMTP_HOST=smtp.sendgrid.net
SMTP_PORT=587
SMTP_USER=your_user
SMTP_PASSWORD=your_password
FROM_EMAIL=noreply@yourcompany.com

# Storage
MINIO_ENDPOINT=localhost:9000
MINIO_ACCESS_KEY=minioadmin
MINIO_SECRET_KEY=minioadmin
```

3. **Start with Docker Compose**
```bash
docker-compose up -d
```

This will start:
- Backend API (Port 8000)
- Frontend (Port 3000)
- PostgreSQL (Port 5432)
- Redis (Port 6379)
- MinIO (Port 9000)
- ChromaDB (Port 8001)

4. **Run database migrations**
```bash
docker-compose exec backend alembic upgrade head
```

5. **Create initial admin user**
```bash
docker-compose exec backend python scripts/create_admin.py
```

6. **Access the application**
- Frontend: http://localhost:3000
- API Documentation: http://localhost:8000/docs
- MinIO Console: http://localhost:9001

## 📖 Usage Guide

### Project Initialization Workflow

1. **Navigate to "New Project" wizard**
2. **Upload initialization documents**:
   - Statement of Work (SOW)
   - RFP/Proposal
   - Client vision documents
   - Any relevant specifications
3. **Select methodology**: Agile, Waterfall, or Hybrid
4. **AI Processing**: Platform analyzes inputs (~2-3 minutes)
5. **Review AI-generated setup**:
   - Deliverables by phase
   - Team structure
   - Governance framework
   - Initial RAID items
6. **Edit and refine**: Adjust any AI suggestions
7. **Activate project**: Finalize setup and launch platform

### Working with Deliverables

1. **Navigate to project phase** (Prepare, Imagine, Build, Test, Run)
2. **Select deliverable** or click "Create New Deliverable"
3. **Set acceptance criteria**:
   - Add specific requirements
   - Define DoR/DoD checklists
4. **Request AI generation**:
   - AI creates content based on templates and knowledge base
   - Initial draft generated in seconds
5. **Review quality score**:
   - System shows compliance percentage
   - Highlights gaps and missing criteria
6. **Iterate and improve**:
   - Edit content manually
   - Request AI refinements
   - Re-run quality checks
7. **Submit for review** when quality score meets threshold

### Interacting with AI Agents

#### **Conversational Agent**
Chat interface available on every page:
```
User: "What are our critical risks?"
Agent: "Currently, you have 3 critical risks:
        1. Database migration delay (Owner: John)
        2. Third-party API integration uncertainty
        3. Resource constraint on test team
        Would you like details on any of these?"

User: "Add a new risk: Vendor delivery delay"
Agent: "I've added a new risk 'Vendor delivery delay'.
        Would you like to set severity and assign an owner?"
```

#### **RAID Log Agent**
Automatic background processing:
- Monitors Teams transcripts every 5 minutes
- Sends notification when potential RAID item detected
- User can approve, modify, or reject suggestion

#### **Onboarding Agent**
For team leads:
```
User: "Start onboarding for Sarah Chen as Senior Developer"
Agent: "I'll create a personalized onboarding for Sarah.
        What areas should I emphasize?
        1. Technical architecture
        2. Development standards
        3. Team processes
        4. Client communication

        Or should I use the standard developer onboarding?"

User: "Standard with extra focus on architecture"
Agent: "Perfect. I've created a 7-step onboarding journey.
        Email sent to sarah.chen@company.com with secure link.
        You'll receive progress notifications."
```

## 🧪 API Documentation

### Authentication
```http
POST /api/v1/auth/login
POST /api/v1/auth/refresh
POST /api/v1/auth/logout
```

### Projects
```http
GET    /api/v1/projects
POST   /api/v1/projects
GET    /api/v1/projects/{project_id}
PUT    /api/v1/projects/{project_id}
DELETE /api/v1/projects/{project_id}
POST   /api/v1/projects/{project_id}/initialize (Wizard)
```

### Deliverables
```http
GET    /api/v1/projects/{project_id}/deliverables
POST   /api/v1/projects/{project_id}/deliverables
GET    /api/v1/deliverables/{deliverable_id}
PUT    /api/v1/deliverables/{deliverable_id}
POST   /api/v1/deliverables/{deliverable_id}/generate (AI)
POST   /api/v1/deliverables/{deliverable_id}/quality-check
```

### RAID
```http
GET    /api/v1/projects/{project_id}/raid
POST   /api/v1/projects/{project_id}/raid
PUT    /api/v1/raid/{item_id}
DELETE /api/v1/raid/{item_id}
```

### AI Agents
```http
POST   /api/v1/chat (Conversational Agent)
WS     /api/v1/ws/chat (WebSocket)
POST   /api/v1/agents/raid/analyze (RAID Analysis)
POST   /api/v1/agents/onboarding/create
GET    /api/v1/agents/onboarding/{token}
```

### Knowledge Base
```http
POST   /api/v1/knowledge/upload
GET    /api/v1/knowledge/search
GET    /api/v1/knowledge/documents
DELETE /api/v1/knowledge/{document_id}
```

## 🔧 Configuration

### Agent Configuration

Each agent can be configured in `backend/config/agents.yaml`:

```yaml
conversational_agent:
  model: gpt-4-turbo-preview
  temperature: 0.7
  max_tokens: 1000
  context_window: 10 # Number of previous messages

raid_agent:
  model: gpt-4-turbo-preview
  analysis_interval: 300 # seconds
  confidence_threshold: 0.75
  auto_create: false # Require user approval

notification_agent:
  channels:
    - email
    - in_app
    - teams
  escalation_delay: 3600 # seconds
  batch_notifications: true

onboarding_agent:
  model: gpt-4-turbo-preview
  token_expiry: 604800 # 7 days
  default_steps: 5
```

## 🧪 Testing

### Run backend tests
```bash
cd backend
pytest tests/ -v --cov=app
```

### Run frontend tests
```bash
cd frontend
npm test -- --coverage
```

### End-to-end tests
```bash
npm run test:e2e
```

## 📈 Monitoring & Analytics

Access Grafana dashboard: http://localhost:3001

Key metrics:
- AI agent response times
- Quality score trends
- User engagement
- Project health indicators
- RAID item velocity
- Deliverable completion rates

## 🔐 Security

- JWT-based authentication with refresh tokens
- Role-based access control (RBAC)
- Audit logging for all operations
- Encrypted data at rest (database)
- Encrypted data in transit (TLS/SSL)
- API rate limiting
- Input validation and sanitization
- OWASP Top 10 compliance

## 🤝 Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for development guidelines.

## 📄 License

MIT License - see [LICENSE](LICENSE) file

## 🆘 Support

- Documentation: [docs/](docs/)
- Issues: GitHub Issues
- Email: support@yourcompany.com

## 🗺️ Roadmap

### Phase 1 (Current)
- ✅ Core platform with all agents
- ✅ Project initialization wizard
- ✅ Deliverable quality management
- ✅ Knowledge base integration

### Phase 2 (Q2 2025)
- [ ] Microsoft Teams deep integration
- [ ] Advanced analytics and reporting
- [ ] Multi-language support
- [ ] Mobile application

### Phase 3 (Q3 2025)
- [ ] Jira/Azure DevOps integration
- [ ] Custom workflow builder
- [ ] Advanced AI models (fine-tuned)
- [ ] Predictive analytics

### Phase 4 (Q4 2025)
- [ ] Enterprise SSO (SAML, OAuth)
- [ ] Multi-tenant architecture
- [ ] White-labeling support
- [ ] API marketplace

## 📚 Additional Resources

- [Architecture Deep Dive](docs/architecture.md)
- [AI Agents Guide](docs/agents.md)
- [API Reference](docs/api-reference.md)
- [Deployment Guide](docs/deployment.md)
- [Security Best Practices](docs/security.md)

---

**Built with ❤️ for Project Delivery Excellence**
