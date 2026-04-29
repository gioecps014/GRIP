# SYSTEM ARCHITECTURE: GST Reconciliation Intelligence Platform (GRIP)
## Technical Architecture & Design Specification

**Version**: 1.0  
**Date**: April 29, 2026  
**Audience**: Development Team, Tech Leads, DevOps  
**Status**: Final - Ready for Implementation  

---

## TABLE OF CONTENTS

1. [Architecture Overview](#architecture-overview)
2. [Technology Stack](#technology-stack)
3. [System Design](#system-design)
4. [Data Architecture](#data-architecture)
5. [API Architecture](#api-architecture)
6. [Deployment Architecture](#deployment-architecture)
7. [Security Architecture](#security-architecture)
8. [Scalability Strategy](#scalability-strategy)
9. [Monitoring & Observability](#monitoring--observability)
10. [Disaster Recovery](#disaster-recovery)

---

## 1. ARCHITECTURE OVERVIEW

### 1.1 High-Level Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────┐
│                           CLIENT LAYER                                 │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌─────────────────┐  ┌──────────────┐  ┌──────────────────────────┐   │
│  │  React Web App  │  │ Cytoscape.js │  │ Mobile (Responsive)      │   │
│  │  (SPA)          │  │ (Graph Viz)  │  │                          │   │
│  │ (TailwindCSS)   │  │              │  │                          │   │
│  └────────┬────────┘  └──────┬───────┘  └────────────┬─────────────┘   │
│           │                  │                       │                  │
│           └──────────────────┼───────────────────────┘                 │
│                              ↓                                          │
│                    HTTPS / Secure WebSocket                             │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
                                 ↓
┌─────────────────────────────────────────────────────────────────────────┐
│                        API GATEWAY LAYER                                │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌─────────────────────────────────────────────────────────────────┐   │
│  │  CloudFlare / AWS API Gateway (Optional)                        │   │
│  │  - Rate Limiting (100 req/min per user)                         │   │
│  │  - CORS Handling                                                │   │
│  │  - SSL/TLS Termination                                          │   │
│  │  - DDoS Protection                                              │   │
│  └─────────────────────────────────────────────────────────────────┘   │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
                                 ↓
┌─────────────────────────────────────────────────────────────────────────┐
│                        APPLICATION LAYER                               │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌────────────────────────────────────────────────────────────────┐    │
│  │  Load Balancer (AWS ELB / Nginx)                               │    │
│  │  - Health checks (every 10 sec)                                │    │
│  │  - Round-robin / least-connection routing                     │    │
│  │  - SSL/TLS certificates                                       │    │
│  └──────┬──────────────────────────────────────────────┬──────────┘    │
│         ↓                      ↓                      ↓                 │
│  ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐          │
│  │ FastAPI Pod 1   │ │ FastAPI Pod 2   │ │ FastAPI Pod N   │          │
│  │ (Python 3.11)   │ │ (Python 3.11)   │ │ (Python 3.11)   │          │
│  │ - Auth Service  │ │ - Auth Service  │ │ - Auth Service  │          │
│  │ - File Upload   │ │ - File Upload   │ │ - File Upload   │          │
│  │ - Reconcile API │ │ - Reconcile API │ │ - Reconcile API │          │
│  │ - Graph Queries │ │ - Graph Queries │ │ - Graph Queries │          │
│  │ - Risk Scoring  │ │ - Risk Scoring  │ │ - Risk Scoring  │          │
│  │ - Reports       │ │ - Reports       │ │ - Reports       │          │
│  └────────┬────────┘ └────────┬────────┘ └────────┬────────┘          │
│           │                   │                    │                    │
│           └───────────────────┼────────────────────┘                   │
│                              ↓                                          │
│          ┌──────────────────────────────────────┐                     │
│          │  Celery Job Queue (RabbitMQ)         │                     │
│          │  - Async reconciliation jobs         │                     │
│          │  - Batch processing                  │                     │
│          │  - Email notifications               │                     │
│          │  - Report generation                 │                     │
│          └──────────┬───────────────────────────┘                     │
│                     ↓                                                  │
│          ┌──────────────────────────────────────┐                     │
│          │  Celery Workers (5-10 instances)    │                     │
│          │  - Reconciliation processor          │                     │
│          │  - Report generator                  │                     │
│          │  - Risk scorer                       │                     │
│          │  - Email sender                      │                     │
│          └──────────────────────────────────────┘                     │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
         ↓                    ↓                      ↓
    ┌─────────┐         ┌──────────┐          ┌───────────┐
    │ Redis   │         │PostgreSQL│          │  Neo4j    │
    └─────────┘         └──────────┘          └───────────┘
      (Cache)           (Audit,Users)         (Graph DB)
      
      ↓                      ↓                       ↓
    ┌─────────────────────────────────────────────────────┐
    │           DATA PERSISTENCE LAYER                    │
    │  - Session tokens (Redis)                           │
    │  - User accounts (PostgreSQL)                       │
    │  - Audit trail (PostgreSQL immutable)               │
    │  - Graph relationships (Neo4j)                      │
    │  - Backups: S3 (geo-redundant)                      │
    └─────────────────────────────────────────────────────┘
      
      ↓
    ┌──────────────────────────────────────┐
    │     FILE STORAGE LAYER               │
    │     AWS S3 / MinIO                   │
    │     - Uploaded CSV/Excel files       │
    │     - Generated reports              │
    │     - Encrypted (AES-256)            │
    │     - Versioning enabled             │
    └──────────────────────────────────────┘
      
      ↓
    ┌──────────────────────────────────────┐
    │    MONITORING & LOGGING              │
    │    - Prometheus (metrics)            │
    │    - ELK Stack (logs)                │
    │    - Grafana (dashboards)            │
    │    - Sentry (error tracking)         │
    └──────────────────────────────────────┘
```

### 1.2 Architecture Principles

**Design Principles:**
1. **Microservices-Ready**: Modular structure allows splitting into services later
2. **Scalability**: Horizontal scaling for API & workers
3. **Reliability**: Redundancy, failover, disaster recovery
4. **Security**: Encryption, authentication, audit trails
5. **Observability**: Comprehensive logging, metrics, tracing
6. **Performance**: Caching, async processing, optimization

**Deployment Model:**
- **Development**: Docker Compose (single machine)
- **Staging**: Kubernetes (optional, for testing scale)
- **Production**: Kubernetes (multi-region) or AWS managed services

---

## 2. TECHNOLOGY STACK

### 2.1 Frontend Stack

```
┌─ Frontend Technologies ─────────────────┐
│ Framework:     React 18 + TypeScript    │
│ Styling:       TailwindCSS + shadcn/ui  │
│ State:         Zustand (lightweight)    │
│ Graph Viz:     Cytoscape.js + D3.js     │
│ Charts:        Recharts + Plotly        │
│ Forms:         React Hook Form + Zod    │
│ HTTP:          Axios + React Query      │
│ Build:         Vite (fast HMR)          │
│ Testing:       Vitest + React Testing   │
│ Icons:         Lucide React             │
│ Notifications: React Toastify           │
└─────────────────────────────────────────┘

Project Structure:
src/
├── components/          (Reusable UI)
│   ├── Dashboard
│   ├── Reconciliation
│   ├── Graph
│   ├── Reports
│   └── Common
├── pages/               (Route components)
├── hooks/               (Custom React hooks)
├── store/               (Zustand state)
├── services/            (API calls)
├── types/               (TypeScript interfaces)
├── utils/               (Helper functions)
└── assets/              (Images, fonts)
```

### 2.2 Backend Stack

```
┌─ Backend Technologies ──────────────────┐
│ Framework:     FastAPI (Python 3.11+)   │
│ Async:         AsyncIO + Uvicorn        │
│ Background:    Celery + RabbitMQ        │
│ Graph DB:      Neo4j Python driver      │
│ Graph Algo:    NetworkX                 │
│ SQL ORM:       SQLAlchemy 2.0           │
│ Validation:    Pydantic v2              │
│ Auth:          python-jose + JWT        │
│ File Process:  Pandas + openpyxl        │
│ API Docs:      Swagger/OpenAPI          │
│ Testing:       pytest + pytest-asyncio  │
│ Linting:       Black + Flake8 + mypy    │
│ Logging:       Structlog (JSON)         │
└─────────────────────────────────────────┘

Project Structure:
app/
├── main.py              (Entry point)
├── config.py            (Settings)
├── routers/             (API endpoints)
│   ├── auth.py
│   ├── files.py
│   ├── reconciliations.py
│   ├── mismatches.py
│   ├── graph.py
│   └── reports.py
├── services/            (Business logic)
│   ├── reconciliation_service.py
│   ├── graph_service.py
│   ├── risk_scoring_service.py
│   └── report_service.py
├── models/              (Database models)
│   ├── user.py
│   ├── reconciliation.py
│   └── audit_trail.py
├── schemas/             (Pydantic schemas)
├── database/            (DB connections)
├── workers/             (Celery tasks)
├── utils/               (Helper functions)
└── tests/               (Test suite)
```

### 2.3 Database Stack

```
┌─ Primary Databases ─────────────────────┐
│ Graph DB:      Neo4j 5.x Community      │
│ Relational:    PostgreSQL 15+           │
│ Cache:         Redis 7+                 │
│ Message Queue: RabbitMQ 3.12            │
│ File Storage:  AWS S3 / MinIO           │
└─────────────────────────────────────────┘

Neo4j Configuration:
- Memory: 4GB (development), 16GB+ (production)
- Connections: Connection pooling (50 connections)
- Query optimization: Indexes on GSTIN, invoice_date, amount
- Backup: Daily snapshots to S3

PostgreSQL Configuration:
- Version: 15+
- Replication: Read replicas for reporting queries
- Connection pooling: PgBouncer (100-200 connections)
- Backup: Hourly incremental, daily full
- Indexes: On user_id, organization_id, created_at

Redis Configuration:
- Memory: 2GB (development), 8GB+ (production)
- Persistence: RDB snapshots + AOF
- Replication: Master-slave for redundancy
- TTLs: Session (1 hour), risk scores (1 hour), cache (30 sec)

RabbitMQ Configuration:
- Queues: reconciliation_jobs, report_generation, email_notifications
- Persistence: Enabled (survives restarts)
- Mirroring: High availability (3 nodes)
```

### 2.4 Infrastructure Stack

```
┌─ Deployment & Infrastructure ───────────┐
│ Containerization: Docker + Docker       │
│ Compose                                 │
│ Orchestration:   Kubernetes (optional)  │
│ CI/CD:          GitHub Actions          │
│ IaaS:           AWS / GCP / Azure       │
│ DNS:            CloudFlare              │
│ CDN:            CloudFlare              │
│ Secrets:        AWS Secrets Manager     │
│ Monitoring:     Prometheus + Grafana    │
│ Logging:        ELK Stack               │
│ Error Tracking: Sentry                  │
│ Code Quality:   SonarQube               │
└─────────────────────────────────────────┘

Kubernetes Resources:
- Deployments: fastapi, celery-worker, celery-beat
- Services: api-service, celery-service
- ConfigMaps: Application configuration
- Secrets: API keys, DB credentials
- PersistentVolumes: Database storage
- HorizontalPodAutoscalers: Auto-scaling rules
- Ingress: API routing, TLS termination
```

---

## 3. SYSTEM DESIGN

### 3.1 Reconciliation Engine Architecture

```
┌─ Reconciliation Flow ────────────────────────┐
│                                             │
│  1. User Upload CSV/Excel                  │
│     ↓                                       │
│  2. File Validation (Pydantic)              │
│     ↓                                       │
│  3. Parse & Standardize Format              │
│     ↓                                       │
│  4. Transform to Nodes/Edges (Neo4j)        │
│     ↓                                       │
│  5. Store in Neo4j + PostgreSQL             │
│     ├─ Neo4j: Graph relationships          │
│     └─ PG: Metadata, timestamps            │
│     ↓                                       │
│  6. Trigger Reconciliation Job (Celery)    │
│     ├─ Async processing (< 5 min)          │
│     └─ User gets notification when done    │
│     ↓                                       │
│  7. Four-Bucket Matching Logic              │
│     ├─ Match books ↔ GSTR-1                │
│     ├─ Match books ↔ GSTR-2B               │
│     ├─ Classify by bucket                  │
│     └─ Store results                       │
│     ↓                                       │
│  8. Risk Scoring Engine                     │
│     ├─ Calculate vendor risk scores        │
│     ├─ Calculate transaction risk          │
│     ├─ Detect anomalies                    │
│     └─ Store scores (cache in Redis)       │
│     ↓                                       │
│  9. Generate Explanations (XAI)             │
│     ├─ For each mismatch                   │
│     ├─ Show graph path                     │
│     ├─ Natural language reason             │
│     └─ Suggested action                    │
│     ↓                                       │
│  10. Store Results & Audit Trail            │
│     ├─ Immutable audit log                 │
│     ├─ Digital signatures                  │
│     └─ Available for export                │
│     ↓                                       │
│  11. Cache in Redis                         │
│     ├─ Dashboard metrics (30 sec TTL)      │
│     ├─ Risk scores (1 hour TTL)            │
│     └─ User can view instantly             │
│     ↓                                       │
│  12. Notify User                            │
│     └─ Dashboard update + email             │
│                                             │
└─────────────────────────────────────────────┘

Processing Parallelization:
- Upload parsing: Parallel per file
- Graph insertion: Batch inserts (1000 nodes at a time)
- Reconciliation: Parallel buckets (GSTR-1, GSTR-2B, GSTR-3B)
- Risk scoring: Parallel per vendor
- Report generation: Parallel per report type

Performance Targets:
- 10,000 invoices: < 5 minutes
- 100,000 invoices: < 15 minutes (Celery cluster)
- 1,000,000 invoices: < 60 minutes (with sharding)
```

### 3.2 Graph-Based Intelligence Architecture

```
┌─ Graph Processing Pipeline ──────────────┐
│                                         │
│  1. Data Ingestion                      │
│     └─ CSV → Neo4j Nodes & Edges       │
│                                         │
│  2. Graph Queries (Cypher)              │
│     ├─ Find missing invoices            │
│     ├─ Detect duplicates                │
│     ├─ Identify circular trading        │
│     └─ Validate multi-hop chains       │
│                                         │
│  3. Graph Algorithms (NetworkX)         │
│     ├─ Shortest path (troubleshooting) │
│     ├─ Centrality (identify hubs)      │
│     ├─ Cycle detection (fraud)         │
│     └─ Community detection (rings)     │
│                                         │
│  4. Risk Scoring                        │
│     ├─ Network centrality → risk       │
│     ├─ Path anomalies → fraud flags    │
│     └─ Component scores combined       │
│                                         │
│  5. Visualization (Cytoscape.js)        │
│     ├─ Nodes: Suppliers, Invoices      │
│     ├─ Edges: Relationships            │
│     ├─ Colors: Risk levels             │
│     └─ Interactive exploration         │
│                                         │
└─────────────────────────────────────────┘

Neo4j Query Examples:

# Find missing invoices
MATCH (b:Invoice {source: 'books'})
WHERE NOT exists((b)-[:REPORTED_IN]->(g:GSTR1))
RETURN b.invoice_number, b.amount

# Detect circular trading
MATCH (a:Supplier)-[*2..5]->(a)
WHERE length(relationships) > 0
RETURN a.gstin, length(relationships) as depth

# Calculate centrality
MATCH (s:Supplier)
RETURN s.gstin, size((s)-[:SUPPLIED_TO]->()) as out_degree
ORDER BY out_degree DESC

# Find multi-hop chains
MATCH path = (s1:Supplier)-[:SUPPLIED_TO*1..5]->(s2:Supplier)
WHERE s1.gstin = '05ABCDE1234F1ZZ'
RETURN path
```

### 3.3 Risk Scoring Architecture

```
┌─ Risk Scoring Engine ─────────────────┐
│                                      │
│  INPUT: Vendor GSTIN                │
│                                      │
│  ├─ Component 1: Filing Risk        │
│  │  ├─ Filing status (on-time/late) │
│  │  ├─ Days late (if applicable)    │
│  │  └─ → Calculate filing_risk      │
│  │                                  │
│  ├─ Component 2: Mismatch Risk      │
│  │  ├─ Mismatch count               │
│  │  ├─ Mismatch frequency (%)       │
│  │  └─ → Calculate mismatch_risk    │
│  │                                  │
│  ├─ Component 3: Network Risk       │
│  │  ├─ Centrality score (0-1)       │
│  │  ├─ Connections to risky vendors │
│  │  └─ → Calculate network_risk     │
│  │                                  │
│  └─ Component 4: Pattern Risk       │
│     ├─ ITC spike (vs. 3-month avg)  │
│     ├─ Sudden volume increase       │
│     ├─ Frequency anomalies          │
│     └─ → Calculate pattern_risk     │
│                                      │
│  COMBINE:                            │
│  score = (filing × 0.30) +          │
│           (mismatch × 0.30) +        │
│           (network × 0.20) +         │
│           (pattern × 0.20)           │
│                                      │
│  OUTPUT:                             │
│  {                                   │
│    "vendor_gstin": "...",            │
│    "risk_score": 72,                 │
│    "risk_level": "HIGH",             │
│    "components": {...},              │
│    "factors": [...]                  │
│  }                                   │
│                                      │
│  CACHE: Redis (1 hour TTL)           │
│  UPDATE: Real-time on reconcile      │
│  BATCH: Nightly refresh job          │
│                                      │
└──────────────────────────────────────┘
```

---

## 4. DATA ARCHITECTURE

### 4.1 Database Schema (Neo4j + PostgreSQL)

**Neo4j Schema:**
```cypher
// Indexes for performance
CREATE INDEX idx_taxpayer_gstin ON (:Taxpayer) {gstin}
CREATE INDEX idx_invoice_date ON (:Invoice) {date}
CREATE INDEX idx_supplier_gstin ON (:Supplier) {gstin}

// Constraints (data integrity)
CREATE CONSTRAINT constraint_taxpayer_gstin ON (t:Taxpayer) ASSERT t.gstin IS UNIQUE
CREATE CONSTRAINT constraint_supplier_gstin ON (s:Supplier) ASSERT s.gstin IS UNIQUE
```

**PostgreSQL Schema:**
```sql
-- Users & Auth
CREATE TABLE users (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  email VARCHAR(255) UNIQUE NOT NULL,
  password_hash VARCHAR(255) NOT NULL,
  role VARCHAR(50) NOT NULL CHECK (role IN ('BUSINESS_USER', 'TAX_MANAGER', 'CA', 'CA_ADMIN', 'GOVT_OFFICIAL', 'SUPER_ADMIN')),
  organization_id UUID NOT NULL,
  is_active BOOLEAN DEFAULT TRUE,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  last_login TIMESTAMP,
  FOREIGN KEY (organization_id) REFERENCES organizations(id) ON DELETE CASCADE
);

CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_organization ON users(organization_id);

-- Organizations
CREATE TABLE organizations (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name VARCHAR(255) NOT NULL,
  type VARCHAR(50) NOT NULL CHECK (type IN ('BUSINESS', 'CA_FIRM', 'GOVERNMENT')),
  gstin_array TEXT[] NOT NULL,
  pan VARCHAR(20),
  subscription_plan VARCHAR(50),
  subscription_start_date DATE,
  subscription_end_date DATE,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Reconciliations
CREATE TABLE reconciliations (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  organization_id UUID NOT NULL,
  gstin VARCHAR(50) NOT NULL,
  period VARCHAR(10) NOT NULL,
  status VARCHAR(50) CHECK (status IN ('PENDING', 'IN_PROGRESS', 'COMPLETED', 'FAILED')),
  matched_count INTEGER DEFAULT 0,
  mismatch_count INTEGER DEFAULT 0,
  missing_count INTEGER DEFAULT 0,
  processing_time_seconds INTEGER,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  completed_at TIMESTAMP,
  created_by UUID NOT NULL,
  FOREIGN KEY (organization_id) REFERENCES organizations(id),
  FOREIGN KEY (created_by) REFERENCES users(id)
);

CREATE INDEX idx_reconciliations_org ON reconciliations(organization_id);
CREATE INDEX idx_reconciliations_period ON reconciliations(period);
CREATE INDEX idx_reconciliations_status ON reconciliations(status);

-- Immutable Audit Trail (Write-once, blockchain-style)
CREATE TABLE audit_trail (
  id BIGSERIAL PRIMARY KEY,
  user_id UUID NOT NULL,
  user_email VARCHAR(255),
  organization_id UUID NOT NULL,
  action_type VARCHAR(100) NOT NULL,
  table_name VARCHAR(100),
  record_id VARCHAR(255),
  old_value JSONB,
  new_value JSONB,
  timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP NOT NULL,
  ip_address INET,
  user_agent TEXT,
  digital_signature VARCHAR(256),
  previous_hash VARCHAR(256),
  current_hash VARCHAR(256),
  hash_chain_position BIGINT,
  is_tampered BOOLEAN DEFAULT FALSE,
  tamper_detected_at TIMESTAMP,
  
  CONSTRAINT audit_immutable AS (timestamp IS NOT NULL) NOT DEFERRABLE
);

-- Trigger to enforce immutability (prevent updates/deletes)
CREATE RULE audit_no_update AS ON UPDATE TO audit_trail DO INSTEAD NOTHING;
CREATE RULE audit_no_delete AS ON DELETE TO audit_trail DO INSTEAD NOTHING;

CREATE INDEX idx_audit_user ON audit_trail(user_id);
CREATE INDEX idx_audit_timestamp ON audit_trail(timestamp DESC);
CREATE INDEX idx_audit_organization ON audit_trail(organization_id);
CREATE INDEX idx_audit_action ON audit_trail(action_type);

-- Risk Scores (Cached, refreshed hourly)
CREATE TABLE risk_scores (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  reconciliation_id UUID NOT NULL,
  vendor_gstin VARCHAR(50) NOT NULL,
  vendor_name VARCHAR(255),
  risk_score NUMERIC(5,2) NOT NULL CHECK (risk_score >= 0 AND risk_score <= 100),
  risk_level VARCHAR(20) CHECK (risk_level IN ('LOW', 'MEDIUM', 'HIGH')),
  filing_risk NUMERIC(5,2),
  mismatch_risk NUMERIC(5,2),
  network_risk NUMERIC(5,2),
  pattern_risk NUMERIC(5,2),
  anomalies JSONB,
  calculated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (reconciliation_id) REFERENCES reconciliations(id) ON DELETE CASCADE
);

CREATE INDEX idx_risk_scores_vendor ON risk_scores(vendor_gstin);
CREATE INDEX idx_risk_scores_reconciliation ON risk_scores(reconciliation_id);
CREATE INDEX idx_risk_scores_level ON risk_scores(risk_level);

-- Mismatches (Detailed mismatch records)
CREATE TABLE mismatches (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  reconciliation_id UUID NOT NULL,
  invoice_id_books VARCHAR(255),
  invoice_id_gstr VARCHAR(255),
  mismatch_type VARCHAR(50) CHECK (mismatch_type IN ('VALUE', 'GSTIN', 'DATE', 'RATE', 'MISSING_IN_BOOKS', 'MISSING_IN_GSTR')),
  root_cause VARCHAR(255),
  severity VARCHAR(50) CHECK (severity IN ('LOW', 'MEDIUM', 'HIGH', 'CRITICAL')),
  explanation TEXT,
  suggested_action TEXT,
  confidence_score NUMERIC(3,2),
  resolved BOOLEAN DEFAULT FALSE,
  resolved_at TIMESTAMP,
  resolution_notes TEXT,
  resolved_by UUID,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (reconciliation_id) REFERENCES reconciliations(id) ON DELETE CASCADE,
  FOREIGN KEY (resolved_by) REFERENCES users(id)
);

CREATE INDEX idx_mismatches_reconciliation ON mismatches(reconciliation_id);
CREATE INDEX idx_mismatches_severity ON mismatches(severity);
CREATE INDEX idx_mismatches_resolved ON mismatches(resolved);

-- Reports (Generated reports metadata)
CREATE TABLE reports (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  reconciliation_id UUID NOT NULL,
  report_type VARCHAR(100) NOT NULL,
  file_path VARCHAR(500),
  file_size_bytes BIGINT,
  file_format VARCHAR(10) CHECK (file_format IN ('PDF', 'XLSX')),
  generated_by UUID NOT NULL,
  generated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  download_count INTEGER DEFAULT 0,
  last_downloaded_at TIMESTAMP,
  expires_at TIMESTAMP,
  FOREIGN KEY (reconciliation_id) REFERENCES reconciliations(id) ON DELETE CASCADE,
  FOREIGN KEY (generated_by) REFERENCES users(id)
);

CREATE INDEX idx_reports_reconciliation ON reports(reconciliation_id);
CREATE INDEX idx_reports_type ON reports(report_type);
```

### 4.2 Data Flow Architecture

```
┌─ Data Ingestion ─────────────────────┐
│                                     │
│  CSV Upload (Books)                 │
│    ↓                                │
│  Validation & Parsing               │
│    ↓                                │
│  Standardization                    │
│    ↓                                │
│  Transform to Nodes                 │
│    ↓                                │
│  ┌─────────────────────────────┐   │
│  │ Neo4j Bulk Insert (Cypher)  │   │
│  │ - 1000 nodes per batch      │   │
│  │ - Parallel import           │   │
│  │ - < 30 sec for 10k nodes    │   │
│  └─────────────────────────────┘   │
│    ↓                                │
│  PostgreSQL Metadata Storage        │
│    (timestamps, user, org)          │
│    ↓                                │
│  Redis Cache                        │
│    (ready for quick access)         │
│                                     │
│  S3 Archive (backup)                │
│                                     │
└─────────────────────────────────────┘

┌─ Data Processing ────────────────────┐
│                                     │
│  Reconciliation Job (Celery)        │
│    ├─ Match books ↔ GSTR            │
│    ├─ Classify buckets              │
│    ├─ Calculate risk scores         │
│    ├─ Generate explanations         │
│    └─ Store results                 │
│                                     │
│  Results Destinations:              │
│    ├─ Neo4j: Graph relationships   │
│    ├─ PostgreSQL: Metadata         │
│    ├─ Redis: Cache (dashboard)     │
│    └─ S3: Archived results         │
│                                     │
└─────────────────────────────────────┘

┌─ Data Retrieval ─────────────────────┐
│                                     │
│  API Request (Dashboard)            │
│    ↓                                │
│  Check Redis Cache (30 sec TTL)    │
│    ├─ Hit: Return cached data      │
│    └─ Miss: Query database         │
│           ├─ PostgreSQL (metadata)  │
│           ├─ Neo4j (graph queries) │
│           └─ Store in Redis        │
│    ↓                                │
│  Return to Frontend                 │
│    ├─ Real-time dashboard          │
│    ├─ Interactive graph            │
│    └─ Risk heatmaps                │
│                                     │
└─────────────────────────────────────┘
```

---

## 5. API ARCHITECTURE

### 5.1 API Design (REST + Async)

**API Versioning:**
```
All endpoints: /api/v1/...
Backwards compatibility: v1 maintained for 2+ versions
```

**Core Endpoint Groups:**

| Group | Endpoints | Purpose |
|---|---|---|
| **Auth** | `/auth/register`, `/auth/login`, `/auth/refresh` | User authentication |
| **Files** | `POST /files/upload`, `GET /files/{id}` | File upload/download |
| **Reconciliation** | `POST /reconciliations/start`, `GET /reconciliations/{id}` | Core reconciliation |
| **Mismatches** | `GET /mismatches`, `GET /mismatches/{id}` | Mismatch details |
| **Risk** | `GET /vendors/{gstin}/risk-score` | Risk scoring |
| **Graph** | `GET /graph/nodes`, `POST /graph/query` | Graph queries |
| **Reports** | `POST /reports/generate`, `GET /reports/{id}` | Report generation |
| **Audit** | `GET /audit-trail` | Audit logs |

### 5.2 Example API Responses

**POST /api/v1/reconciliations/start (Async)**
```json
Request:
{
  "gstin": "05ABCDE1234F1ZZ",
  "period": "2026-04",
  "files": {
    "books": "file_id_123",
    "gstr_1": "file_id_456",
    "gstr_2b": "file_id_789"
  }
}

Response (202 Accepted):
{
  "job_id": "celery_job_xyz",
  "status": "queued",
  "estimated_completion": 300,  // seconds
  "polling_endpoint": "/api/v1/reconciliations/celery_job_xyz/status",
  "notification": "You'll be notified when complete"
}

// Later, user polls:
GET /api/v1/reconciliations/celery_job_xyz/status

Response (if completed):
{
  "status": "completed",
  "reconciliation_id": "recon_abc123",
  "summary": {
    "total": 10000,
    "matched": 8500,
    "mismatches": 1200,
    "missing": 300
  }
}
```

**Async Processing Benefits:**
- Non-blocking: User gets instant response
- Scalable: Multiple jobs processed in parallel
- Reliable: Jobs persist in queue (survives restarts)
- Transparent: User can check status anytime

---

## 6. DEPLOYMENT ARCHITECTURE

### 6.1 Development Environment

**Docker Compose Stack:**
```yaml
version: '3.9'
services:
  api:
    image: grip-api:latest
    ports:
      - "8000:8000"
    environment:
      DATABASE_URL: postgresql://user:pass@postgres:5432/grip
      NEO4J_URL: bolt://neo4j:7687
      REDIS_URL: redis://redis:6379
    depends_on:
      - postgres
      - neo4j
      - redis
      - rabbitmq

  postgres:
    image: postgres:15
    environment:
      POSTGRES_DB: grip
      POSTGRES_USER: user
      POSTGRES_PASSWORD: pass
    volumes:
      - postgres_data:/var/lib/postgresql/data

  neo4j:
    image: neo4j:5
    environment:
      NEO4J_AUTH: neo4j/password
    ports:
      - "7474:7474"
      - "7687:7687"
    volumes:
      - neo4j_data:/data

  redis:
    image: redis:7

  rabbitmq:
    image: rabbitmq:3.12
    ports:
      - "5672:5672"
      - "15672:15672"

  celery-worker:
    build: .
    command: celery -A app.workers worker --loglevel=info
    depends_on:
      - rabbitmq
      - postgres
      - neo4j

  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
    environment:
      REACT_APP_API_URL: http://localhost:8000/api/v1

volumes:
  postgres_data:
  neo4j_data:
```

### 6.2 Production Deployment (Kubernetes)

**Kubernetes Architecture:**
```yaml
# Namespace
apiVersion: v1
kind: Namespace
metadata:
  name: grip

# FastAPI Deployment (replicated)
apiVersion: apps/v1
kind: Deployment
metadata:
  name: grip-api
  namespace: grip
spec:
  replicas: 3
  selector:
    matchLabels:
      app: grip-api
  template:
    metadata:
      labels:
        app: grip-api
    spec:
      containers:
      - name: api
        image: grip-api:v1.0.0
        ports:
        - containerPort: 8000
        resources:
          requests:
            memory: "512Mi"
            cpu: "500m"
          limits:
            memory: "1Gi"
            cpu: "1000m"
        env:
        - name: DATABASE_URL
          valueFrom:
            secretKeyRef:
              name: db-credentials
              key: url
        livenessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 10
          periodSeconds: 10

---
# Service
apiVersion: v1
kind: Service
metadata:
  name: grip-api-service
  namespace: grip
spec:
  type: LoadBalancer
  selector:
    app: grip-api
  ports:
  - protocol: TCP
    port: 80
    targetPort: 8000

---
# HorizontalPodAutoscaler
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: grip-api-hpa
  namespace: grip
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: grip-api
  minReplicas: 3
  maxReplicas: 10
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 70
  - type: Resource
    resource:
      name: memory
      target:
        type: Utilization
        averageUtilization: 80
```

---

## 7. SECURITY ARCHITECTURE

### 7.1 Authentication & Authorization

```
┌─ Authentication Flow ──────────────┐
│                                   │
│  1. User Login (Email + Password) │
│     ↓                             │
│  2. Validate credentials          │
│     ├─ Bcrypt check (12 rounds)   │
│     └─ Rate limit (5 attempts)    │
│     ↓                             │
│  3. Generate JWT token            │
│     ├─ Claim: user_id             │
│     ├─ Claim: organization_id     │
│     ├─ Claim: role                │
│     ├─ Expiry: 1 hour             │
│     └─ Refresh token: 7 days      │
│     ↓                             │
│  4. Return tokens (secure cookie) │
│     ├─ HttpOnly (no JS access)    │
│     ├─ Secure (HTTPS only)        │
│     └─ SameSite (CSRF protection) │
│     ↓                             │
│  5. Subsequent Requests           │
│     ├─ Include JWT in header      │
│     ├─ Verify signature           │
│     ├─ Check expiry               │
│     └─ Validate claims            │
│                                   │
└───────────────────────────────────┘

RBAC (Role-Based Access Control):

Role: BUSINESS_USER
├─ Can: Upload own books
├─ Can: View own reconciliation
└─ Cannot: View other orgs' data

Role: CA
├─ Can: View all assigned clients
├─ Can: Perform reconciliation
└─ Can: Generate reports for clients

Role: GOVT_OFFICIAL
├─ Can: View assigned taxpayers (read-only)
├─ Can: See risk scores
└─ Can: Issue notices

Role: SUPER_ADMIN
├─ Can: Access everything
└─ Can: Manage users & system config
```

### 7.2 Data Encryption

```
┌─ Encryption Strategy ──────────────┐
│                                   │
│ Data at Rest:                     │
│  ├─ Sensitive fields (AES-256)    │
│  │  ├─ GSTIN                      │
│  │  ├─ PAN                        │
│  │  ├─ Invoice amounts            │
│  │  └─ Credit card (if any)       │
│  ├─ Database-level encryption     │
│  │  ├─ PostgreSQL: PgCrypto       │
│  │  └─ S3: AES-256 default        │
│  └─ Key management                │
│     ├─ AWS Secrets Manager        │
│     ├─ Rotation: Quarterly        │
│     └─ Audit: All key access      │
│                                   │
│ Data in Transit:                  │
│  ├─ TLS 1.3 (all connections)     │
│  ├─ HTTPS (frontend ↔ API)        │
│  ├─ Encrypted WebSockets (graphs) │
│  └─ Database connections (TLS)    │
│                                   │
│ API Keys & Secrets:               │
│  ├─ Never in code                 │
│  ├─ Environment variables only    │
│  ├─ Rotated regularly             │
│  └─ Encrypted in transit          │
│                                   │
└───────────────────────────────────┘
```

---

## 8. SCALABILITY STRATEGY

### 8.1 Horizontal Scaling

```
Load Increases → Add more API pods/workers

FastAPI:
├─ Stateless design (no session affinity)
├─ Connection pooling (PostgreSQL, Neo4j)
├─ Load balancer distributes traffic
└─ Auto-scale based on CPU/Memory

Workers (Celery):
├─ Multiple worker pods (5-20)
├─ RabbitMQ queues job distribution
├─ Each worker processes independently
└─ Auto-scale based on queue depth

Database:
├─ Read replicas (PostgreSQL)
├─ Connection pooling (PgBouncer)
├─ Neo4j clustering (enterprise feature, optional)
└─ Query optimization (indexes)

Caching:
├─ Redis cluster (multi-node)
├─ Session data (replicated)
├─ Dashboard metrics (TTL-based)
└─ Risk scores (hourly refresh)
```

### 8.2 Vertical Scaling

```
For CPU-intensive operations:
├─ Increase pod resource limits
├─ Use compute-optimized instances
└─ Optimize queries (Neo4j)

For memory-intensive operations:
├─ Increase memory limits
├─ Optimize data structures
└─ Implement pagination
```

### 8.3 Data Scaling

```
For large invoice volumes:

Sharding Strategy:
├─ Shard key: GSTIN
├─ Multiple databases per shard
├─ Separate reconciliation jobs
└─ Merge results for reporting

Archiving Strategy:
├─ Keep last 3 years of data online
├─ Archive to cold storage (S3 Glacier)
├─ Searchable indices for queries
└─ Restore from archive on demand
```

---

## 9. MONITORING & OBSERVABILITY

### 9.1 Metrics (Prometheus)

```
Application Metrics:
├─ Request latency (p50, p95, p99)
├─ Request rate (requests/sec)
├─ Error rate (5xx, 4xx)
├─ Reconciliation job duration
├─ Database query time
├─ Cache hit ratio
└─ Active users (concurrent)

System Metrics:
├─ CPU usage (%)
├─ Memory usage (%)
├─ Disk I/O (MB/s)
├─ Network I/O (packets/sec)
├─ Pod restarts
└─ Node availability

Database Metrics:
├─ Query latency
├─ Connection pool usage
├─ Slow queries (> 1 sec)
├─ Index usage
├─ Replication lag
└─ Backup success
```

### 9.2 Logging (ELK Stack)

```
Centralized Logging:
├─ Elasticsearch (storage)
├─ Logstash (processing)
├─ Kibana (visualization)

Log Levels:
├─ ERROR: System errors, exceptions
├─ WARN: Potential issues
├─ INFO: Major events (login, reconciliation start/end)
└─ DEBUG: Detailed execution (queries, values)

Structured Logging (JSON):
{
  "timestamp": "2026-04-30T10:30:00Z",
  "level": "INFO",
  "service": "grip-api",
  "user_id": "user_123",
  "organization_id": "org_456",
  "action": "reconciliation_start",
  "gstin": "05ABCDE1234F1ZZ",
  "period": "2026-04",
  "duration_ms": 250,
  "status": "success"
}

Audit Logging (Immutable):
├─ Every user action logged
├─ Before/after values
├─ Digital signatures
└─ Tamper detection
```

### 9.3 Alerting (Grafana)

```
Critical Alerts:
├─ API down (no requests for 5 min)
├─ Database down (connection error)
├─ High error rate (> 5%)
├─ Slow reconciliation (> 10 min)
└─ Queue depth (> 1000 jobs)

Warning Alerts:
├─ CPU high (> 80% for 5 min)
├─ Memory high (> 85% for 5 min)
├─ Slow queries (> 1 sec, top 10)
├─ Cache hit ratio low (< 50%)
└─ Disk space low (< 10% remaining)

Notification Channels:
├─ Email (critical)
├─ Slack (all alerts)
├─ PagerDuty (on-call)
└─ Dashboard (visible to team)
```

---

## 10. DISASTER RECOVERY

### 10.1 Backup Strategy

```
Backup Schedule:
├─ PostgreSQL:
│  ├─ Hourly incremental (differential)
│  ├─ Daily full backup (midnight UTC)
│  └─ Geo-redundant (S3 + secondary region)
│
├─ Neo4j:
│  ├─ Daily snapshots (midnight)
│  └─ Transaction logs (hourly)
│
├─ Redis:
│  ├─ Hourly RDB snapshots
│  └─ Non-critical (can rebuild from DB)
│
└─ Application Data:
   ├─ Uploaded files (versioned in S3)
   └─ Generated reports (archived)

Retention Policy:
├─ Daily backups: 7 days
├─ Weekly backups: 4 weeks
├─ Monthly backups: 12 months
└─ Compliance archive: 7 years (legal requirement)
```

### 10.2 Disaster Recovery Plan

```
RTO (Recovery Time Objective): < 1 hour
RPO (Recovery Point Objective): < 15 minutes

Failure Scenario 1: Single Pod Failure
├─ Detection: Liveness probe fails
├─ Action: Auto-restart pod
├─ Recovery Time: < 30 seconds
├─ Data Loss: None (stateless)
└─ User Impact: Transparent (load balancer redirects)

Failure Scenario 2: Database Failure
├─ Detection: Connection error from all pods
├─ Action: Failover to read replica → promote
├─ Recovery Time: < 5 minutes
├─ Data Loss: < 15 minutes (since last backup)
└─ User Impact: Partial (read-only during failover)

Failure Scenario 3: Regional Outage
├─ Detection: Multiple components down
├─ Action: DNS switch to secondary region
├─ Recovery Time: < 10 minutes
├─ Data Loss: None (geo-redundant backups)
└─ User Impact: DNS propagation delay (1-5 min)

Failure Scenario 4: Ransomware Attack
├─ Detection: Unusual activity in audit logs
├─ Action: Isolate affected systems
├─ Recovery: Restore from encrypted backups
├─ Recovery Time: < 1 hour
├─ Data Loss: None (immutable audit trail)
└─ Forensics: Full audit trail available
```

### 10.3 Business Continuity

```
High Availability Setup:
├─ Multi-AZ deployment (AWS 3+ AZs)
├─ API replicas: 3+ (auto-scale up to 10)
├─ Database: Primary + 2 read replicas
├─ Cache: Cluster (3+ nodes)
├─ Load balancer: Managed service (99.99% SLA)

SLA Commitments:
├─ Uptime: 99.9% (43 minutes/month downtime allowed)
├─ Response time (p95): < 500ms
├─ Data availability: 99.99%
└─ Support response: < 1 hour (critical)
```

---

## APPENDIX: Technology Justifications

### Why Neo4j for Graph Data?

**Pros:**
- Native graph database (optimized for relationships)
- Fast traversal (multi-hop queries in milliseconds)
- Pattern matching (Cypher language is intuitive)
- Scalability (billions of nodes/edges)
- Community Edition free (paid Enterprise for clustering)

**Cons:**
- Another database to maintain
- Requires Neo4j expertise
- Transaction support not as mature as SQL

**Mitigation:**
- Use PostgreSQL for transactional data, Neo4j for relationships
- Hire/train team on Neo4j
- Use ORM-like libraries (neomodel for Python)

### Why Celery for Async Jobs?

**Pros:**
- Distributed task queue (scales horizontally)
- Reliable (jobs persist in queue)
- Monitoring (Flower dashboard)
- Flexible (supports multiple brokers: RabbitMQ, Redis)
- Industry standard (used by major companies)

**Cons:**
- Adds operational complexity
- Requires message broker (RabbitMQ/Redis)
- Learning curve (task definitions, retries, etc.)

**Mitigation:**
- Start with single worker, scale to cluster
- Use managed RabbitMQ (AWS MQ) to reduce ops
- Comprehensive monitoring & alerting

### Why Kubernetes for Production?

**Pros:**
- Auto-scaling based on demand
- Self-healing (restarts failed pods)
- Rolling updates (zero-downtime deployments)
- Resource management (CPU/memory limits)
- Industry standard (jobs at all major tech companies)

**Cons:**
- Steep learning curve
- Operational overhead (requires DevOps expertise)
- Potential over-engineering for MVP

**Mitigation:**
- Use managed Kubernetes (AWS EKS, GCP GKE) to reduce ops
- Start with minimal setup, expand as needed
- Use IaC (Terraform) for infrastructure

---

**End of System Architecture Document**

**Status**: ✅ Complete & Ready for Development

