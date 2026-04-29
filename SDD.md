# SDD: GST Reconciliation Intelligence Platform (GRIP)
## Specification-Driven Document

**Version**: 1.0  
**Date**: April 29, 2026  
**Status**: Final - Ready for Development  
**Confidentiality**: Internal Use  

---

## TABLE OF CONTENTS

1. [Executive Summary](#executive-summary)
2. [Project Overview](#project-overview)
3. [Business Context](#business-context)
4. [System Objectives](#system-objectives)
5. [Scope Definition](#scope-definition)
6. [User Analysis](#user-analysis)
7. [Functional Requirements](#functional-requirements)
8. [Non-Functional Requirements](#non-functional-requirements)
9. [Data Architecture](#data-architecture)
10. [Technology Stack](#technology-stack)
11. [Integration Points](#integration-points)
12. [Security & Compliance](#security--compliance)
13. [Risk Analysis](#risk-analysis)

---

## 1. EXECUTIVE SUMMARY

**GRIP (GST Reconciliation Intelligence Platform)** is an enterprise-grade, AI-powered SaaS platform designed to automate and intelligently manage GST reconciliation across India's tax ecosystem.

### Key Highlights:

**Problem Solved:**
- GST reconciliation is currently **manual, time-consuming, and error-prone**
- Businesses face ITC disallowance, penalties, and regulatory notices due to mismatches
- CAs spend 60-80% of their time on manual reconciliation tasks
- Government authorities lack real-time visibility into compliance risks

**Solution Provided:**
- **Automated reconciliation** with 4-bucket matching (rule-based, scalable to AI-driven)
- **Graph-based intelligent analysis** to detect fraud, circular trading, and fake ITC chains
- **Risk scoring engine** for vendors, transactions, and taxpayers
- **Explainable AI (XAI)** showing WHY mismatches occurred
- **Multi-role platform** serving Taxpayers, CAs, and Government Officials

**Business Impact:**
- **Reduce reconciliation time** from 20-30 hours/month to 2-3 hours/month per business
- **Prevent ITC leakage** and compliance risks
- **Enable Government** to detect fraud patterns in real-time
- **Create a scalable SaaS product** for 40,000-50,000 concurrent users

---

## 2. PROJECT OVERVIEW

### 2.1 Project Name
**GST Reconciliation Intelligence Platform (GRIP)**

### 2.2 Project Scope
- **Geographic**: India-only (GST framework specific)
- **Users**: 40,000-50,000 concurrent users
- **Industry**: Tax & Compliance Software (SaaS)
- **Classification**: Enterprise-grade, Production-ready

### 2.3 Key Stakeholders

| Stakeholder | Role | Interest |
|---|---|---|
| **Taxpayers (Businesses)** | End users | Ensure ITC compliance, reduce penalties |
| **CAs/Tax Advisors** | Multi-client users | Automate reconciliation for multiple clients |
| **GST Authorities** | Regulatory oversight | Real-time fraud detection, compliance monitoring |
| **Development Team** | Builders | Create scalable, intelligent system |
| **Product Management** | Strategy | Define features, roadmap, market fit |

### 2.4 High-Level Problem Statement

**Current State:**
- Businesses reconcile GST data using Excel, manual VLOOKUP, or semi-automated tools
- Mismatches arise from GSTR-1, GSTR-2B, GSTR-3B, and internal books discrepancies
- Root cause analysis is manual, subjective, and time-consuming
- Fraud patterns (fake ITC chains, circular trading) are detected reactively by authorities
- Government lacks real-time visibility into compliance risks across taxpayers

**Desired State:**
- Automated, intelligent reconciliation with explainable results
- Graph-based pattern detection for fraud prevention
- Risk scoring for vendors and transactions
- Real-time government oversight and fraud alerts
- CAs managing hundreds of clients with minimal manual effort

---

## 3. BUSINESS CONTEXT

### 3.1 GST Reconciliation Landscape (India)

**Regulatory Framework:**
- Goods and Services Tax (GST) Act, 2017 (India)
- GSTR-1, GSTR-2A/2B, GSTR-3B, GSTR-9/9C (return formats)
- Invoice Management System (IMS) - Mandatory from Oct 1, 2024
- e-Invoice & e-Way Bill integration
- Show-cause notices for material mismatches (Section 29(8))

**Current Market:**
- **Competitors**: ClearGST, Optotax, Hostbooks, EasyRecon
- **Market Gap**: No comprehensive fraud detection + risk scoring + explainability
- **Opportunity**: AI-powered intelligence vs. traditional matching

### 3.2 Pain Points Addressed

**For Taxpayers:**
1. Matching thousands of invoices monthly (5,000-50,000+ per GSTIN)
2. Identifying root causes of mismatches (supplier error? timing? data entry?)
3. Risk of ITC disallowance due to unresolved mismatches
4. Compliance deadline pressure (Nov 30 ITC amendment cutoff, GSTR-9/9C filing)

**For CAs:**
1. Manual reconciliation for 100+ clients
2. No standardized workflow or intelligence
3. Difficulty in detecting fraudulent patterns
4. Time-consuming notice response preparation

**For Government:**
1. Reactive fraud detection (only via show-cause notices)
2. No real-time visibility into ITC claims vs. GSTR-2B availability
3. Difficulty in identifying circular trading or fake invoice chains
4. Manual risk assessment for audit selection

### 3.3 Competitive Advantage of GRIP

| Aspect | Traditional Tools | GRIP |
|---|---|---|
| **Reconciliation** | 4-bucket matching | 4-bucket + graph analysis |
| **Fraud Detection** | None | Graph patterns, centrality, cycles |
| **Risk Scoring** | % matched | Network-based vendor/transaction/taxpayer scores |
| **Explainability** | "Amount mismatch" | "Supplier GSTIN mismatch → invoice not in GSTR-2B → ITC cannot be claimed" |
| **Audit Trail** | Basic logging | Immutable blockchain-style with graph paths |
| **Government Use** | N/A | Real-time compliance monitoring, fraud alerts |

---

## 4. SYSTEM OBJECTIVES

### 4.1 Primary Objectives (MVP)

**O1: Automated Reconciliation**
- Automatically match books, GSTR-1, GSTR-2B, GSTR-3B using rule-based logic
- Classify mismatches into 4 buckets: Matched, Mismatch-Value, Missing-in-Books, Missing-in-GSTR
- Achieve 95%+ accuracy on rule-based matching

**O2: Intelligent Analysis**
- Detect missing invoices, duplicates, wrong GSTINs at scale
- Identify multi-hop validation issues (Supplier → Distributor → Retailer chains)
- Detect circular trading patterns and fake ITC loops

**O3: Risk Scoring**
- Calculate risk scores per vendor, transaction, and taxpayer
- Identify high-risk vendors with unusual filing patterns
- Flag suspicious networks with anomaly detection

**O4: Explainable Results**
- Provide natural language explanations for every mismatch
- Show graph paths explaining why a mismatch occurred
- Enable transparency for compliance & audit purposes

**O5: Multi-Role Platform**
- Support Taxpayers, CAs, Government Officials with role-based views
- Enable CAs to manage 100+ clients in one platform
- Provide Government real-time fraud detection capabilities

**O6: Real-Time Processing**
- Process reconciliation in real-time (< 5 minutes for 10,000 invoices)
- Cache results for instant dashboard load
- Support concurrent users (40,000-50,000)

### 4.2 Secondary Objectives (Phase 2+)

**O7: Predictive Compliance**
- Predict which vendors may become risky next month
- Early warning system for ITC disallowance

**O8: Advanced Fraud Detection**
- Graph ML algorithms for fake invoice loops
- Community detection for fraud rings
- Shell company identification

**O9: Natural Language Queries**
- Convert user queries to graph Cypher queries
- "Show high-risk vendors with ITC mismatch > ₹5 lakh"

---

## 5. SCOPE DEFINITION

### 5.1 In-Scope Features (MVP)

**Data Ingestion:**
- [ ] File upload: CSV/Excel (Books, GSTR-1, GSTR-2B, GSTR-3B, IMS, e-Invoice)
- [ ] Auto-download UI: GSTN OAuth login (backend stub, ready for API)
- [ ] Data validation & cleaning
- [ ] Standardized format conversion

**Reconciliation Engine:**
- [ ] Four-bucket matching (Matched, Mismatch-Value, Missing-in-Books, Missing-in-GSTR)
- [ ] Sales-side reconciliation: GSTR-1 vs GSTR-3B vs Books
- [ ] ITC-side reconciliation: Books vs GSTR-2A/2B
- [ ] Return-level validation: GSTR-3B tax payable vs computed tax
- [ ] Payment-side reconciliation: Tax paid vs cash ledger/bank

**Graph-Based Intelligence (MVP Tier 1):**
- [ ] Graph-based data modeling: Nodes (Taxpayer, Invoice, Supplier, GSTR-1/2B/3B)
- [ ] Relationship mapping: SUPPLIED_TO, CLAIMS_ITC_FROM, FILED_RETURN, MATCHES/MISMATCHES
- [ ] Multi-hop traversal for validation
- [ ] Duplicate invoice detection
- [ ] Circular trading detection (fake ITC loops)
- [ ] Missing trader identification

**Risk & Classification:**
- [ ] Mismatch classification by root cause (timing, supplier error, data entry, rounding, regulatory)
- [ ] Severity assignment (Low/Medium/High Risk)
- [ ] ITC Risk Scoring Engine:
  - [ ] Vendor risk score (filing history, mismatch frequency, network patterns)
  - [ ] Transaction risk score (amount, supplier risk, matching status)
  - [ ] Taxpayer risk score (portfolio-level, aggregate mismatches)
- [ ] Anomaly detection (unusual ITC spikes, vendor volatility)
- [ ] Suggested corrections (DN/CN proposals, period-shift detection)

**Explainability & Audit:**
- [ ] Explainable Audit Trail (XAI):
  - [ ] Show WHY each mismatch occurred
  - [ ] Natural language explanations
  - [ ] Graph path visualization
- [ ] Immutable audit trail (blockchain-style):
  - [ ] Every action logged with timestamp, user, IP, before/after
  - [ ] Digital signatures & cryptographic hashes
  - [ ] Tamper-proof storage
- [ ] Amendment tracking & history

**Dashboards & Reports (MVP):**
- [ ] Real-time reconciliation dashboard:
  - [ ] Reconciliation summary (% matched, exception counts)
  - [ ] Mismatch heatmap (vendor, rate, GSTIN)
  - [ ] ITC reconciliation visual
  - [ ] Sales reconciliation visual
  - [ ] Risk indicators (red/yellow/green)
- [ ] 8 Downloadable reports (PDF/Excel):
  - [ ] Reconciliation Summary
  - [ ] Mismatch Detail (supplier-wise, rate-wise, GSTIN-wise)
  - [ ] ITC Reconciliation
  - [ ] Sales Reconciliation
  - [ ] Payment Reconciliation
  - [ ] Notice-Response Ready Report
  - [ ] Audit Trail Report
  - [ ] Year-end GSTR-9/9C Readiness Checklist
- [ ] Interactive graph visualization (Cytoscape.js)
- [ ] Drill-down capabilities (click → see transaction chain)
- [ ] Filters (vendor, risk level, date range)

**User Management & Access Control:**
- [ ] 6 Role-based access levels:
  - [ ] Taxpayer/Business User
  - [ ] Finance/Tax Manager
  - [ ] CA (Chartered Accountant)
  - [ ] CA Admin
  - [ ] GST Government Official
  - [ ] Super Admin
- [ ] JWT + OAuth 2.0 authentication
- [ ] Multi-tenant architecture (separate data isolation per organization)
- [ ] Multi-client CA support

**Compliance Features:**
- [ ] Deadline alerts (Nov 30 ITC amendment, GSTR-9/9C filing)
- [ ] Amendment tracking
- [ ] GSTR-9/9C readiness checklist
- [ ] Compliance risk scoring

### 5.2 Out-of-Scope (Phase 2+)

**Advanced AI/ML:**
- [ ] Predictive compliance system (needs 6+ months historical data)
- [ ] Graph ML fraud detection (requires advanced algorithms)
- [ ] Natural language query (requires NLP training)

**Integrations:**
- [ ] Direct ERP API integrations (Tally, SAP, Zoho)
- [ ] GSTN auto-download API (pending partnership)
- [ ] Email-scheduled reports (Phase 2)
- [ ] Blockchain immutable ledger (Phase 2)

**Government-Specific Features:**
- [ ] Two-way communication (Government issuing notices via platform)
- [ ] Automated show-cause notice generation
- [ ] Multi-jurisdiction support (other countries)

---

## 6. USER ANALYSIS

### 6.1 Primary User Personas

**Persona 1: Ravi Kumar - SME Business Owner**
- **Role**: Finance Manager, small manufacturing business
- **GST**: ₹50 lakh annual turnover, 1-2 GSTINs
- **Pain**: Manual Excel reconciliation takes 10-15 hours/month
- **Goal**: Automated reconciliation, avoid ITC disallowance
- **Frequency**: Monthly, quarter-end
- **Tech Savvy**: Medium

**Persona 2: Priya Sharma - CA**
- **Role**: Chartered Accountant, managing 150 SME clients
- **GST**: Multi-client reconciliation, 150+ GSTINs
- **Pain**: Manual reconciliation for each client (1-2 hours/client/month)
- **Goal**: Automated bulk reconciliation, fraud detection, client dashboards
- **Frequency**: Daily (multiple clients)
- **Tech Savvy**: High

**Persona 3: Amit Singh - Government GST Officer**
- **Role**: GST Auditor, responsible for 500 taxpayers
- **Pain**: Manual notice issuance, no real-time fraud detection
- **Goal**: Real-time compliance monitoring, fraud pattern identification
- **Frequency**: Continuous monitoring
- **Tech Savvy**: High

### 6.2 User Journeys

**Journey 1: Business User - Monthly Reconciliation**
```
1. Login → 2. Upload books (CSV) → 3. Upload GSTR-1/3B/2B (CSV)
→ 4. System auto-runs reconciliation → 5. View results dashboard
→ 6. Click on mismatch → 7. See explanation & graph
→ 8. Accept suggestion or adjust manually → 9. Download report
→ 10. Share with CA or auditor
```

**Journey 2: CA - Multi-Client Reconciliation**
```
1. Login → 2. See list of 150 clients → 3. Select client
→ 4. System shows last 3 months' reconciliation health
→ 5. Click on "Reconcile Month" → 6. Auto-download from GSTN (future)
→ 7. Upload client books → 8. System reconciles instantly
→ 9. CA reviews high-risk mismatches → 10. Bulk export report for all clients
→ 11. Send to clients via email
```

**Journey 3: Government Official - Fraud Detection**
```
1. Login to Government Portal → 2. See list of assigned taxpayers
→ 3. View real-time risk scores & anomalies → 4. Click on high-risk vendor
→ 5. See graph of fraud pattern → 6. Generate show-cause notice
→ 7. Track taxpayer's response → 8. Dashboard shows compliance status
```

---

## 7. FUNCTIONAL REQUIREMENTS

### 7.1 File Upload & Data Ingestion

**FR-1.1: File Upload Interface**
- **Description**: Users can upload CSV/Excel files containing books and GST data
- **Acceptance Criteria**:
  - Support multiple file formats: CSV, XLSX, XLS
  - Drag-and-drop interface
  - Progress bar & status updates
  - Error messages for invalid formats
  - File size limit: 500 MB

**FR-1.2: File Validation**
- **Description**: System validates uploaded files before processing
- **Acceptance Criteria**:
  - Check mandatory columns: Invoice #, GSTIN, Amount, Date, HSN, Tax Rate
  - Check data types: Dates in YYYY-MM-DD, amounts numeric
  - Check value ranges: Amount > 0, Tax Rate 0-28%
  - Report errors with row/column specificity
  - Allow partial uploads (valid rows only)

**FR-1.3: Format Standardization**
- **Description**: Convert various ERP export formats to standard internal format
- **Acceptance Criteria**:
  - Support Tally, SAP, Zoho, generic ERP exports
  - Map columns automatically (using header hints)
  - Handle different date formats (DD/MM/YYYY, MM/DD/YYYY)
  - Normalize GSTIN (add 0s if needed)
  - Convert amount formats (₹1,00,000 → 100000)

**FR-1.4: GSTN OAuth Login Interface (MVP Stub)**
- **Description**: UI for GSTN login with consent screen
- **Acceptance Criteria**:
  - Display GSTN login form (email/password input)
  - Show consent screen: "GRIP will access GSTR-1, GSTR-2B, GSTR-3B"
  - Store user credentials securely (encrypted)
  - Placeholder: "Auto-download available after API approval"
  - Status indicator: "Connected" or "Waiting for API credentials"
  - UI ready for backend activation once API access granted

### 7.2 Reconciliation Engine (Rule-Based)

**FR-2.1: Four-Bucket Matching**
- **Description**: Match invoices across books, GSTR-1, GSTR-2B using defined rules
- **Acceptance Criteria**:
  - **Bucket 1 - Matched**: Invoice found in books, GSTR-1, and GSTR-2B with exact match (amount ±₹5, date ±5 days)
  - **Bucket 2 - Mismatch-Value**: Same invoice, different amounts (1-10% variance)
  - **Bucket 3 - Missing-in-Books**: Invoice in GSTR but not in books
  - **Bucket 4 - Missing-in-GSTR**: Invoice in books but not in GSTR/GSTR-2B
  - Report count & percentage for each bucket
  - Export bucket lists to Excel

**FR-2.2: Sales-Side Reconciliation**
- **Description**: Match GSTR-1 vs GSTR-3B vs Books
- **Acceptance Criteria**:
  - Compare total taxable value (should match ±₹1000)
  - Compare total tax amount (CGST+SGST/IGST should match)
  - Flag missing invoices (in GSTR-1 but not in books)
  - Flag short/excess tax (wrong rate or classification)
  - Classify issues by GSTIN, rate, date range

**FR-2.3: ITC-Side Reconciliation**
- **Description**: Match books vs GSTR-2A/2B to verify ITC eligibility
- **Acceptance Criteria**:
  - For each purchase invoice in books, check if available in GSTR-2B
  - Flag supplier-not-filed invoices (supplier blocked, no GSTR filing)
  - Flag amount/GSTIN mismatches
  - Calculate allowable ITC vs claimed ITC
  - Report ITC gap per supplier

**FR-2.4: Return-Level Validation**
- **Description**: Validate GSTR-3B consistency
- **Acceptance Criteria**:
  - Compare tax payable in GSTR-3B with computed tax from GSTR-1
  - Compare ITC claimed in GSTR-3B with ITC available from GSTR-2B
  - Flag over-claimed ITC
  - Flag short/excess tax payable

**FR-2.5: Payment-Side Reconciliation**
- **Description**: Match tax paid vs cash ledger/bank records
- **Acceptance Criteria**:
  - Compare total tax paid (per GSTR-3B) with bank deposits
  - Flag timing differences (paid in different month)
  - Flag missing payments
  - Reconcile returns/reversals

### 7.3 Graph-Based Intelligence

**FR-3.1: Graph Data Modeling**
- **Description**: Model GST entities as graph nodes and relationships as edges
- **Acceptance Criteria**:
  - Create nodes: Taxpayer, Invoice, Supplier, GSTR-1, GSTR-2B, GSTR-3B, e-Invoice, e-Way Bill
  - Create edges: SUPPLIED_TO, CLAIMS_ITC_FROM, FILED_RETURN, MATCHES, MISMATCHES, FILED_LATE
  - Store node properties: GSTIN, invoice #, amount, date, HSN, tax rate, filing status
  - Store edge properties: match confidence, value difference, date difference
  - Support time-based relationships (monthly cycles)
  - Version tracking for amendments

**FR-3.2: Missing Invoice Detection**
- **Description**: Identify invoices missing from books or GSTR using graph traversal
- **Acceptance Criteria**:
  - Find invoices in GSTR but not connected to Books node
  - Find invoices in Books but not connected to GSTR-2B node
  - Report reason (supplier not filed, timing, entry error)
  - Suggest probable root cause per invoice

**FR-3.3: Duplicate Invoice Detection**
- **Description**: Identify same invoice filed multiple times
- **Acceptance Criteria**:
  - Find duplicate nodes (same invoice #, supplier GSTIN, amount, date)
  - Flag all duplicates with severity (critical if ITC claimed twice)
  - Suggest which instance to keep

**FR-3.4: Circular Trading Detection**
- **Description**: Detect fake ITC loops (A→B→C→A same invoice amount)
- **Acceptance Criteria**:
  - Use graph cycle detection algorithm
  - Identify circular chains: Supplier → Distributor → Retailer → back to Supplier
  - Flag as high-risk fraud pattern
  - Report all nodes and amounts in loop

**FR-3.5: Multi-Hop Validation**
- **Description**: Validate supplier → distributor → retailer chains
- **Acceptance Criteria**:
  - Traverse multi-level supply chains (up to 5 hops)
  - Verify each hop has valid invoices & matching GSTR filings
  - Detect missing nodes in chain
  - Flag chains with unusual patterns (too many hops, amount increases/decreases unusually)

### 7.4 Risk Scoring & Classification

**FR-4.1: Mismatch Classification**
- **Description**: Categorize each mismatch by root cause
- **Acceptance Criteria**:
  - Categories: Data Entry Error, Filing Delay, Fraud Suspicion, Compliance Issue, Rounding Difference, Regulatory Change Impact
  - Classify based on mismatch type & pattern
  - Assign severity: Low (rounding), Medium (timing), High (fraud suspicion)
  - Auto-suggest probable cause with confidence score

**FR-4.2: ITC Risk Scoring Engine**
- **Description**: Calculate risk score for vendors, transactions, and taxpayers
- **Acceptance Criteria**:

  **Vendor Risk Score (0-100):**
  - Filing history: On-time (0pts), Late (5pts), Never (20pts)
  - Mismatch frequency: <1% (0pts), 1-5% (5pts), >5% (20pts)
  - Network centrality: Unusual high ITC claims (10pts)
  - Suspicious patterns: Sudden spikes (15pts)
  - Formula: Score = (filing_risk × 30%) + (mismatch_risk × 30%) + (network_risk × 20%) + (pattern_risk × 20%)

  **Transaction Risk Score (0-100):**
  - Amount: ≤₹1L (0pts), ₹1-10L (5pts), ₹10-50L (10pts), >₹50L (15pts)
  - Supplier risk: Low supplier score (0pts), Medium (10pts), High (25pts)
  - Matching status: Matched (0pts), Mismatch-Value (10pts), Missing (25pts)
  - Frequency: Rare (0pts), Common (5pts), Suspicious pattern (15pts)

  **Taxpayer Risk Score (0-100):**
  - Aggregate transaction scores (percentile)
  - Vendor portfolio risk (% of high-risk vendors)
  - ITC to Sales ratio (normal: 15-20%, flags: >25% or <5%)
  - Filing compliance (GSTR-3B on-time filing, amendments)

- Visualization: Color-coded (Green <30, Yellow 30-70, Red >70)
- Update: Real-time on every reconciliation run

**FR-4.3: Anomaly Detection**
- **Description**: Detect unusual patterns indicating fraud or error
- **Acceptance Criteria**:
  - ITC spike detection: Sudden increase >50% vs 3-month average
  - Vendor volatility: Large month-to-month variance
  - Amount anomalies: Single vendor with 10,000+ ITC claims
  - Date anomalies: Invoices dated 1-2 months before filing
  - Report anomaly with statistical significance

**FR-4.4: Suggested Corrections**
- **Description**: Auto-suggest corrections for common mismatch patterns
- **Acceptance Criteria**:
  - Period-shift detection: "Invoice dated Oct 15, filed in Nov → shift to Oct"
  - Rounding tolerance: "₹4.50 difference → acceptable rounding"
  - DN/CN proposals: "Suggest debit note for ₹10,000 overcharge"
  - Supplier amendment request: "Suggest contacting supplier for correction"
  - Confidence score for each suggestion

### 7.5 Explainability & Audit Trail

**FR-5.1: Explainable Results (XAI)**
- **Description**: Provide natural language explanations for every mismatch
- **Acceptance Criteria**:
  - For each mismatch, generate explanation:
    - "Invoice INV123 mismatch: Supplier GSTIN '05ABCDE1234F1ZZ' did not file GSTR on time. Invoice appears in GSTR-2B on 10th, but filing deadline was 10th. Recommend contacting supplier."
  - Show graph path:
    - Books (INV123) → [missing edge] → GSTR-2B
    - Explain missing relationship
  - Natural language quality: Understandable by non-technical users

**FR-5.2: Graph Path Visualization**
- **Description**: Visual representation of why mismatch occurred
- **Acceptance Criteria**:
  - Highlight invoice nodes and edges involved in mismatch
  - Show matching vs non-matching edges
  - Color-code: Green (match), Red (mismatch), Gray (missing)
  - Interactive: Click node → show details (amount, date, GSTIN)
  - Export graph as image

**FR-5.3: Immutable Audit Trail**
- **Description**: Tamper-proof log of all system actions (blockchain-style)
- **Acceptance Criteria**:
  - Log every action: Login, Upload, Reconcile, Approve, Amend, Download
  - Store: Timestamp (UTC), User ID, IP Address, Action Type, Record ID, Before/After values
  - Digital signature: Cryptographic hash for each log entry
  - Chain integrity: Hash of previous entry + current entry = next hash
  - Tamper detection: Alert if any entry is modified
  - Immutable storage: Write-once database (cannot delete/modify)
  - Export: Full audit trail as PDF/Excel with signatures

**FR-5.4: Amendment Tracking**
- **Description**: Track all amendments with before/after comparison
- **Acceptance Criteria**:
  - Record original claim (amount, rate, ITC)
  - Record amended claim with reason
  - Show timeline: Original → Amendment 1 → Amendment 2
  - Calculate net impact (ITC increased/decreased by ₹X)
  - Link to audit trail (who approved, when)

### 7.6 Dashboards & Reporting

**FR-6.1: Real-Time Reconciliation Dashboard**
- **Description**: Live dashboard showing reconciliation status and health
- **Acceptance Criteria**:
  - Summary metrics:
    - Total invoices: X
    - Matched: Y (Z%)
    - Mismatch-Value: A (B%)
    - Missing: C (D%)
  - Charts:
    - Mismatch heatmap (vendor × rate)
    - Risk distribution (pie: Low/Medium/High)
    - Trend chart (month-over-month matching %)
    - ITC reconciliation visual (claimed vs available)
  - Filters: Vendor, Risk Level, Date Range, GSTIN, Tax Rate
  - Drill-down: Click any cell → detailed list
  - Real-time: Update within 30 seconds of reconciliation

**FR-6.2: Interactive Graph Visualization**
- **Description**: Cytoscape.js-based graph visualization on dashboard
- **Acceptance Criteria**:
  - Display nodes: Taxpayers, Invoices, Suppliers, GSTR returns
  - Display edges: Relationships with labels (SUPPLIED_TO, CLAIMS_ITC_FROM)
  - Layout: Force-directed or hierarchical
  - Interactions:
    - Drag to rearrange
    - Click node → show properties
    - Hover edge → show relationship details
  - Zoom & pan
  - Search: Find node by GSTIN/invoice #
  - Highlight: Select paths (Supplier → Retailer chain)
  - Performance: Handle up to 1000 nodes smoothly
  - Color-coding: Risk level (Red/Yellow/Green)

**FR-6.3: Downloadable Reports (8 Types)**
- **Description**: Export reconciliation results in PDF/Excel
- **Acceptance Criteria**:
  1. **Reconciliation Summary Report**:
     - Total invoices, matched %, mismatches
     - Tax impact (ITC at risk)
     - High-risk vendors

  2. **Mismatch Detail Report**:
     - All mismatches with: Invoice #, Supplier, Amount, Reason, Risk Score
     - Sortable by: Vendor, Risk, Amount, Date
     - Group by: Root Cause Category

  3. **ITC Reconciliation Report**:
     - ITC claimed vs available per supplier
     - Gap analysis
     - Recommendations

  4. **Sales Reconciliation Report**:
     - Sales in books vs GSTR-1
     - Tax rate analysis
     - Missing invoices

  5. **Payment Reconciliation Report**:
     - Tax paid vs GSTR-3B
     - Timing differences
     - Missing payments

  6. **Notice-Response Ready Report**:
     - Summary of potential show-cause issues
     - Suggested responses
     - Evidence (audit trail)

  7. **Audit Trail Report**:
     - Complete log of actions
     - Digital signatures
     - Before/After comparisons

  8. **Year-end GSTR-9/9C Readiness Checklist**:
     - Are all monthly reconciliations complete?
     - Are ITC amendments filed by Nov 30?
     - Are all high-risk items resolved?
     - Compliance status: Ready/Pending/At Risk

- Format: PDF (professional layout) + Excel (data for further analysis)
- Customizable: Select which sections to include
- Auto-generated: Run on schedule or on-demand
- Confidentiality: Watermarked as "Company Confidential"

### 7.7 User Management & Access Control

**FR-7.1: Authentication**
- **Description**: Secure login with JWT + OAuth 2.0
- **Acceptance Criteria**:
  - Username/email + password login
  - Option: OAuth via Google, LinkedIn (future)
  - Password requirements: Min 12 chars, uppercase, lowercase, numbers, special chars
  - Session timeout: 30 minutes inactivity
  - JWT token: Expires in 1 hour
  - Refresh token: Valid for 7 days
  - Logout: Invalidate all sessions

**FR-7.2: Role-Based Access Control (RBAC)**
- **Description**: 6-tier role hierarchy with granular permissions
- **Acceptance Criteria**:

  | Role | Permissions | View Access |
  |---|---|---|
  | **Business User** | Upload books, view own reconciliation, download reports | Own reconciliation only |
  | **Finance/Tax Manager** | All Business User + approve adjustments, manage amendments | Organization data |
  | **CA (Chartered Accountant)** | View multiple clients, perform reconciliation, suggest corrections, generate reports | All assigned clients |
  | **CA Admin** | Manage CA team, client assignments, audit logs | All clients in firm |
  | **Government Official** | View assigned taxpayers' reconciliation, flag issues, issue notices | Assigned taxpayers only (read-only) |
  | **Super Admin** | User management, system config, data governance, audit logs | All data |

- Implement via: JWT token + role claim + permission middleware
- Enforce: API-level (every endpoint checks role)
- Audit: Log all permission checks

**FR-7.3: Multi-Tenant Architecture**
- **Description**: Separate data isolation per organization
- **Acceptance Criteria**:
  - Each organization (Business, CA Firm, Government Entity) has isolated database
  - Users cannot access other organizations' data
  - Queries filtered by organization_id
  - Shared resources (system config) accessible to all

**FR-7.4: Multi-Client CA Support**
- **Description**: CAs can manage 100+ clients on one platform
- **Acceptance Criteria**:
  - CA dashboard shows list of all assigned clients
  - Quick-switch between clients
  - Bulk operations: Reconcile 50 clients in batch
  - Shared templates: Apply same rules to multiple clients
  - Client health dashboard: Track compliance status for all clients

### 7.8 Compliance & Deadline Management

**FR-8.1: Compliance Deadline Alerts**
- **Description**: Automated alerts for critical GST deadlines
- **Acceptance Criteria**:
  - Alert 1: "GSTR-1 filing deadline is 10th (3 days left)"
  - Alert 2: "GSTR-3B filing deadline is 20th (5 days left)"
  - Alert 3: "ITC amendment deadline is Nov 30 (7 days left)"
  - Alert 4: "GSTR-9/9C filing deadline is Dec 31 (30 days left)"
  - Escalate: Critical alerts appear on dashboard
  - Notify: In-app notification + optional email

**FR-8.2: GSTR-9/9C Readiness Checklist**
- **Description**: Year-end checklist for GSTR-9/9C filing
- **Acceptance Criteria**:
  - Automated checklist:
    - ✅ Monthly reconciliations complete for all 12 months?
    - ✅ All ITC amendments filed by Nov 30?
    - ✅ All high-risk items resolved?
    - ✅ All show-cause notices responded?
    - ✅ Payment reconciliation complete?
  - Status: Ready (all ✅), Pending (some pending), At Risk (failures)
  - Detailed report: What's blocking completion

---

## 8. NON-FUNCTIONAL REQUIREMENTS

### 8.1 Performance

| Requirement | Target | Notes |
|---|---|---|
| **Data Upload** | < 30 seconds for 10,000 invoices | Parallel processing |
| **Reconciliation Processing** | < 5 minutes for 10,000 invoices | Async Celery job |
| **Dashboard Load** | < 2 seconds | Redis caching |
| **Report Generation** | < 1 minute for complex report | Background job |
| **Concurrent Users** | 40,000-50,000 | Load balancer + horizontal scaling |
| **Query Response** | < 500ms (95th percentile) | Indexed Neo4j queries |
| **API Response** | < 200ms for simple queries | Caching + optimization |

### 8.2 Scalability

**Horizontal Scaling:**
- FastAPI instances behind load balancer
- PostgreSQL + read replicas for reporting
- Neo4j clustering (if needed for large graphs)
- Redis cluster for distributed caching

**Data Scaling:**
- Support 50 billion invoice records (sharding strategy)
- Partition by GSTIN or date range
- Archive historical data after 3 years

### 8.3 Reliability & Availability

| Metric | Target |
|---|---|
| **Uptime** | 99.9% (43 minutes downtime/month) |
| **Recovery Time (RTO)** | < 1 hour |
| **Recovery Point (RPO)** | < 15 minutes (hourly backups) |
| **Data Loss** | Zero |

**Backup Strategy:**
- Daily full backups (PostgreSQL + Neo4j)
- Hourly incremental (PostgreSQL)
- Geo-redundant storage (AWS S3, secondary region)
- Test restores monthly

### 8.4 Security

**Data Security:**
- AES-256 encryption for sensitive data (GSTIN, PAN, amounts)
- TLS 1.3 for all API communications
- HTTPS enforced on frontend
- No plaintext passwords in logs

**Access Security:**
- JWT + OAuth 2.0 authentication
- Role-based access control (RBAC)
- IP whitelisting (optional, for Government)
- Rate limiting: 100 requests/minute per user

**Audit & Compliance:**
- Immutable audit trail (all actions logged)
- Digital signatures (blockchain-style)
- Compliance with India-specific regulations:
  - Income Tax Act (data retention 6 years)
  - GST Act (Section 29(8) compliance)
  - MCA rules (corporate governance)

### 8.5 Usability

| Aspect | Standard |
|---|---|
| **Learning Curve** | New user productive in < 1 hour |
| **Navigation** | Max 3 clicks to any feature |
| **Mobile-Friendly** | Responsive design (works on tablets) |
| **Accessibility** | WCAG 2.1 Level A compliance |
| **Localization** | English + Hindi (future) |

### 8.6 Maintainability

**Code Quality:**
- 80%+ test coverage (unit + integration)
- Automated linting (Black, Flake8)
- Type checking (mypy)
- Code review: 2 approvals before merge

**Documentation:**
- API documentation (auto-generated Swagger)
- Architecture decision records (ADRs)
- Deployment runbooks
- Troubleshooting guides

---

## 9. DATA ARCHITECTURE

### 9.1 Hybrid Database Design

**Neo4j (Graph Database):**
- **Purpose**: Store entities, relationships, and graph patterns
- **Primary Use Cases**:
  - Entity relationships: Taxpayer → Invoice → Supplier
  - Pattern detection: Circular trading, multi-hop chains
  - Risk scoring: Network-based analysis
  - Query: Graph traversal (Cypher)

**PostgreSQL (Relational Database):**
- **Purpose**: Store user accounts, audit logs, compliance data
- **Primary Use Cases**:
  - Immutable audit trail
  - User management
  - Regulatory compliance
  - Financial reports (ACID guarantees)

**Redis (Cache Layer):**
- **Purpose**: High-speed caching and session management
- **Primary Use Cases**:
  - Session tokens (JWT)
  - Risk scores (1-hour TTL)
  - Dashboard data (30-second TTL)
  - Rate limiting counters

### 9.2 Data Flow Architecture

```
User Upload (CSV/Excel)
    ↓
Validation & Cleaning (FastAPI)
    ↓
Transform to Nodes/Edges
    ↓
Neo4j (Store graph)  +  PostgreSQL (Store metadata)
    ↓
Graph Traversal (Reconciliation Engine)
    ↓
Risk Scoring (NetworkX)
    ↓
Result Classification & Explanation
    ↓
Cache in Redis (for dashboard)
    ↓
Serve via FastAPI
    ↓
Render in React Dashboard
```

### 9.3 Schema Overview

**Neo4j Nodes:**
```cypher
(:Taxpayer {gstin, pan, name, organization_id})
(:Invoice {invoice_id, invoice_number, amount, date, hsn_code, tax_rate, status})
(:Supplier {gstin, name})
(:Buyer {gstin, name})
(:GSTR1 {period, filed_date, status})
(:GSTR2B {period, filed_date, status})
(:GSTR3B {period, filed_date, status, tax_payable, itc_claimed})
(:eInvoice {irn, date, amount})
(:eWayBill {eway_bill_id, date})
```

**Neo4j Edges:**
```cypher
(Invoice)-[:ISSUED_BY]->(Supplier)
(Invoice)-[:ISSUED_TO]->(Buyer)
(Invoice)-[:REPORTED_IN]->(GSTR1)
(Invoice)-[:AVAILABLE_IN]->(GSTR2B)
(Taxpayer)-[:FILED]->(GSTR3B)
(Invoice)-[:CLAIMS_ITC_FROM]->(Invoice)
(Invoice)-[:MATCHES]->(Invoice)
(Invoice)-[:MISMATCHES]->(Invoice)
(Invoice)-[:DUPLICATES]->(Invoice)
```

**PostgreSQL Key Tables:**
```sql
-- Users & Auth
Users (id, email, password_hash, role, organization_id, created_at)
Organizations (id, name, type, subscription_plan)

-- Reconciliations
Reconciliations (id, organization_id, gstin, period, status, created_at)
AuditTrail (id, user_id, action_type, record_id, before_value, after_value, hash, timestamp)

-- Results
Mismatches (id, reconciliation_id, type, severity, root_cause, resolved_at)
RiskScores (id, vendor_gstin, score, factors_json, calculated_at)

-- Compliance
ComplianceAlerts (id, organization_id, alert_type, deadline, status)
Amendments (id, reconciliation_id, original_claim, amended_claim, filed_date)
```

---

## 10. TECHNOLOGY STACK

### 10.1 Frontend Stack

```
Framework:        React 18 + TypeScript
State Mgmt:       Zustand
UI Library:       TailwindCSS + shadcn/ui
Graph Viz:        Cytoscape.js + D3.js
Charts:           Recharts + Plotly
Form Handling:    React Hook Form + Zod
File Upload:      React Dropzone
Export:           jsPDF + SheetJS (Excel)
HTTP Client:      Axios + React Query
Authentication:   JWT (stored in secure cookie)
Icons:            Lucide React
Notifications:    React Toastify
Modals:           Radix UI Dialog
```

### 10.2 Backend Stack

```
Framework:        FastAPI (Python 3.11+)
Async Runtime:    AsyncIO + Uvicorn
Background Jobs:  Celery + RabbitMQ
Graph DB Driver:  Neo4j Python driver
Graph Analysis:   NetworkX (for algorithms)
Auth:             JWT + OAuth 2.0 (python-jose)
Validation:       Pydantic v2
ORM (SQL):        SQLAlchemy 2.0
Migrations:       Alembic
File Processing:  Pandas, openpyxl
API Docs:         Swagger/OpenAPI (auto-generated)
Rate Limiting:    Slowapi
Logging:          Structlog + JSON logging
Testing:          pytest + pytest-asyncio
Code Quality:     Black, Flake8, mypy, pylint
```

### 10.3 Database Stack

```
Primary Graph DB:    Neo4j 5+ (graph queries, pattern detection)
Relational DB:       PostgreSQL 15+ (audit, users, compliance)
Cache Layer:         Redis 7+ (sessions, caching)
Message Queue:       RabbitMQ 3.12 or AWS SQS
File Storage:        AWS S3 or MinIO
Search (Optional):   Elasticsearch 8+ (for audit log search, Phase 2)
```

### 10.4 Infrastructure

```
Containerization:   Docker + Docker Compose (dev)
Orchestration:      Kubernetes (production, optional)
CI/CD:              GitHub Actions or GitLab CI
Deployment:         AWS EC2 / ECS / EKS (or Azure, GCP)
Monitoring:         Prometheus + Grafana
Logging:            ELK Stack (Elasticsearch, Logstash, Kibana)
API Gateway:        Kong or AWS API Gateway (optional)
CDN:                CloudFlare (static assets)
Secrets Mgmt:       AWS Secrets Manager or HashiCorp Vault
```

---

## 11. INTEGRATION POINTS

### 11.1 GSTN Portal Integration (Future - Phase 1.1)

**Current State (MVP):**
- UI ready for OAuth login
- Backend stub (placeholder)
- Credentials storage (encrypted)

**Future State (Phase 1.1):**
- Once GSTN API access approved:
  - Implement GSTN OAuth flow
  - Auto-download GSTR-1, GSTR-2A, GSTR-2B, GSTR-3B, IMS data
  - Real-time sync (daily)
  - Error handling & retry logic

**API Endpoints to Implement:**
```
GET /gstr/1/{gstin}/{period}
GET /gstr/2b/{gstin}/{period}
GET /gstr/3b/{gstin}/{period}
GET /ims/{gstin}/{period}
```

### 11.2 ERP Integration (Future - Phase 2)

**Supported ERPs (Planned):**
- Tally (via audit file export)
- SAP (GL + AR ledger)
- Oracle ERP (invoice API)
- Zoho Books (API)
- Generic REST API (custom ERPs)

**Integration Points:**
- Automatic books download at scheduled times
- Real-time webhook for new invoices
- Format transformation (ERP → GRIP standard)

### 11.3 Payment Gateway (Optional - Phase 2+)

**Use Case:** CA firms paying for platform subscription
- Razorpay or PayPal integration
- Recurring billing
- GST invoice generation

---

## 12. SECURITY & COMPLIANCE

### 12.1 Data Security

**Encryption:**
- AES-256 for sensitive fields: GSTIN, PAN, invoice amounts, credit card info
- TLS 1.3 for all data in transit
- HTTPS enforced (HSTS headers)

**Database Security:**
- PostgreSQL: SSL/TLS connections
- Neo4j: Enterprise Edition with LDAP/AD integration
- Redis: Password-protected, encrypted connections

**Application Security:**
- No secrets in code (use environment variables)
- No sensitive data in logs
- SQL injection prevention (ORM-based queries)
- XSS prevention (React built-in)
- CSRF tokens (FastAPI middleware)

### 12.2 Access Control

**Authentication:**
- Username/password with bcrypt (12-round salt)
- Multi-factor authentication (optional, Phase 2)
- Session timeout: 30 minutes
- JWT expiry: 1 hour

**Authorization:**
- Role-based access control (RBAC)
- Row-level security (users see only their data)
- Principle of least privilege

### 12.3 Regulatory Compliance

**India-Specific:**
- **GST Act, 2017**: Compliance with GSTR filing rules, Section 29(8)
- **Income Tax Act**: 6-year data retention
- **MCA Rules**: Corporate governance
- **Data Protection**: No explicit data protection law (future compliance with draft Digital Data Protection Bill)

**International (Future):**
- **GDPR** (if EU expansion)
- **CCPA** (if US expansion)

### 12.4 Audit & Logging

**Audit Trail:**
- Every action logged: Login, Upload, Reconcile, Approve, Amend, Download
- Immutable storage (write-once)
- Digital signatures (blockchain-style)
- Tamper detection

**Compliance Reporting:**
- Audit log export (PDF/Excel)
- Digital signatures for legal validity
- Evidence for tax notices

---

## 13. RISK ANALYSIS

### 13.1 Technical Risks

| Risk | Probability | Impact | Mitigation |
|---|---|---|---|
| Neo4j query timeout (large graphs) | Medium | High | Query optimization, caching, sharding |
| Data inconsistency (Neo4j ↔ PostgreSQL) | Low | Critical | Transaction logs, eventual consistency |
| Scalability bottleneck (40-50k users) | Medium | High | Load testing, horizontal scaling, CDN |
| API rate limiting (GSTN) | Medium | Medium | Caching, queue-based requests |

### 13.2 Business Risks

| Risk | Probability | Impact | Mitigation |
|---|---|---|---|
| Market competition (ClearGST, Optotax) | High | Medium | Differentiate on AI/fraud detection |
| Regulatory changes (new GST rules) | High | High | Modular design, quick updates |
| Customer acquisition | Medium | High | Strong go-to-market strategy |
| Data privacy concerns | Medium | High | Transparent privacy policy, compliance |

### 13.3 Operational Risks

| Risk | Probability | Impact | Mitigation |
|---|---|---|---|
| Database failure | Low | Critical | Automated backups, geo-redundancy |
| Security breach | Low | Critical | Penetration testing, bug bounty |
| Service outage | Low | High | 99.9% uptime SLA, failover |

---

## 14. FUTURE ROADMAP

### Phase 2: Advanced AI & ML (3-4 months)

**Features:**
- Predictive compliance system (vendor risk prediction)
- Graph ML fraud detection (cycle detection, community detection)
- Natural language query interface
- Email-scheduled reports
- Blockchain immutable ledger (optional)

### Phase 3: Integrations (2-3 months)

**Features:**
- Direct GSTN API auto-download (after partnership)
- ERP API integrations (Tally, SAP, Zoho)
- Payment gateway (Razorpay, PayPal)
- Multi-language support (Hindi, Marathi, etc.)

### Phase 4: Advanced Features (4+ months)

**Features:**
- Government official features (notice issuance, response tracking)
- Multi-jurisdiction support (other countries)
- Blockchain audit trail (distributed ledger)
- Advanced analytics & ML predictions

---

## APPENDIX: ASSUMPTIONS & CONSTRAINTS

### Assumptions
1. GSTN API access will be arranged by Q4 2026
2. NEo4j Community Edition sufficient for MVP (can upgrade to paid if needed)
3. 40,000-50,000 concurrent users is realistic for India market
4. Rule-based matching achieves 95%+ accuracy (validated via PoC)

### Constraints
1. India-only for MVP (regulatory)
2. GSTN OAuth integration delayed (dependent on third-party API)
3. No blockchain immutable ledger in MVP (Phase 2)
4. Multi-language support deferred to Phase 3

### Key Success Metrics
- User adoption: 5,000 active users by month 6
- Reconciliation accuracy: 95%+ (rule-based matching)
- Time savings: 10+ hours/month per business user
- Customer satisfaction: NPS > 50
- Revenue: ₹10 crore+ ARR by year 2

---

**End of SDD Document**

**Document Status**: ✅ Ready for Development  
**Next Step**: Generate MVP Definition, PRD, and System Architecture

