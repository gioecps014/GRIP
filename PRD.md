# PRD: GST Reconciliation Intelligence Platform (GRIP)
## Product Requirements Document (MVP)

**Version**: 1.0  
**Date**: April 29, 2026  
**Author**: Product Management Team  
**Status**: Final - Ready for Development  

---

## TABLE OF CONTENTS

1. [Product Overview](#product-overview)
2. [User Personas & Jobs-to-be-Done](#user-personas--jobs-to-be-done)
3. [User Stories & Acceptance Criteria](#user-stories--acceptance-criteria)
4. [Feature Specifications](#feature-specifications)
5. [User Interface Mockups (Text)](#user-interface-mockups-text)
6. [Data Models](#data-models)
7. [API Specifications](#api-specifications)
8. [Success Metrics & KPIs](#success-metrics--kpis)
9. [Glossary](#glossary)

---

## 1. PRODUCT OVERVIEW

### 1.1 Product Statement

**GRIP (GST Reconciliation Intelligence Platform)** is an enterprise-grade SaaS platform that automates and intelligently manages GST reconciliation across India's tax ecosystem.

Using **graph-based analysis** and **explainable AI**, GRIP enables:
- **Businesses** to automate monthly GST reconciliation and prevent ITC disallowance
- **CAs** to serve 100+ clients with minimal manual effort
- **Government** to detect fraud in real-time

### 1.2 Core Value Propositions

**For Taxpayers:**
- **Save 10+ hours/month** on GST reconciliation (auto-match, rule-based)
- **Prevent ITC disallowance** (identify at-risk items before notice)
- **Reduce compliance burden** (deadline alerts, checklist)
- **Gain transparency** (know exactly WHY mismatches occurred)

**For CAs:**
- **Serve 4x more clients** (automation reduces per-client time from 2 hours to 15 min)
- **Differentiate services** (fraud detection + risk scoring as value-add)
- **Reduce manual errors** (rule-based matching vs. Excel)
- **Enable scale** (bulk operations for 100+ clients)

**For Government:**
- **Detect fraud in real-time** (not just reactive via notices)
- **Reduce audit workload** (AI prioritizes high-risk cases)
- **Improve compliance rates** (early warning system)

### 1.3 Key Differentiators vs. Competitors

| Aspect | ClearGST / Optotax | GRIP |
|---|---|---|
| **Reconciliation** | 4-bucket matching only | 4-bucket + graph intelligence |
| **Fraud Detection** | None | Graph patterns (circular trading, fake ITC chains) |
| **Risk Scoring** | Simple % match | Network-based vendor/transaction/taxpayer scores |
| **Explainability** | "Amount mismatch" | "Supplier GSTIN not filed → ITC unavailable → cannot claim" |
| **Government Support** | None | Real-time monitoring + notice tracking |
| **Scalability** | Single user → limited | Multi-tenant, 40,000-50,000 concurrent users |

---

## 2. USER PERSONAS & JOBS-TO-BE-DONE

### 2.1 Primary Personas

#### **Persona 1: Ravi Kumar - SME Finance Manager**

**Profile:**
- Age: 35-45
- Education: B.Com + accounting training
- Company: Manufacturing SME (₹50L-₹2Cr turnover)
- IT Skills: Medium (Excel, Tally, basic GST knowledge)
- Pain Points:
  - Spends 20-30 hours/month on manual reconciliation
  - Fears ITC disallowance (₹5-10L potential loss)
  - Show-cause notices stress (received 2 in last 3 years)
  - CA fees high (₹2-5L/year) but doesn't cover all issues

**Jobs to be Done:**
1. "I need to reconcile my monthly GST in < 3 hours (vs. 20-30 today)"
2. "I need to know which ITC claims are at risk BEFORE the notice arrives"
3. "I need clear explanations (not just numbers) for mismatches"
4. "I need to prove compliance to auditors / GST officers"

**Success Metrics:**
- Time spent: 3 hours/month (vs. 20-30 today)
- ITC at-risk items identified: 100% (before notice)
- Confidence in compliance: High
- Cost: ₹500-1000/month (willing to pay)

#### **Persona 2: Priya Sharma - Chartered Accountant**

**Profile:**
- Age: 30-50
- Education: B.Com + CA + 10+ years experience
- Clients: 100-200 SMEs (diverse industries)
- IT Skills: High (Excel, specialized tax software, some programming)
- Pain Points:
  - Spends 100+ hours/month on client reconciliations
  - Highly manual (each client 45-60 min, Excel-based)
  - Inconsistent process across clients (error-prone)
  - Cannot offer "fraud detection" as value-add (no tools)
  - Wants to scale but reconciliation is bottleneck

**Jobs to be Done:**
1. "I need to reconcile 100 clients in the same time as 20 clients today (5x productivity)"
2. "I need a standardized, repeatable process (not Excel)
3. "I need to detect fraud patterns to add value to my clients"
4. "I need reports I can send directly to clients (professional, not email)"

**Success Metrics:**
- Clients served/month: 200 (vs. 50 today)
- Time per client: 15 min (vs. 45-60 min today)
- Error rate: < 1% (automated matching)
- Revenue per reconciliation: ₹500-2000 (markup)

#### **Persona 3: Amit Singh - Government GST Officer**

**Profile:**
- Age: 35-55
- Education: B.Com / B.A. + GST certification
- Role: Auditor / Scrutiny officer (500+ assigned taxpayers)
- IT Skills: Medium (Government portal, basic analytics)
- Pain Points:
  - Manual notice issuance (no data insights)
  - No real-time fraud detection (reactive only)
  - Cannot cross-check GSTR-1 vs GSTR-2B at scale
  - High manual workload (100+ pending notices)

**Jobs to be Done:**
1. "I need to identify high-risk taxpayers WITHOUT issuing notices first (real-time monitoring)"
2. "I need to detect fraud patterns (circular trading, fake ITC chains)"
3. "I need to prioritize cases (not issue notices to everyone)"
4. "I need to track response compliance (deadlines, evidence)"

**Success Metrics:**
- High-risk taxpayers identified: 90% before notice (vs. 0% today)
- Fraud detection rate: 85%+ (genuine patterns)
- Notice response rate: 95%+ (clear, evidence-backed)
- Time per notice: 15 min (vs. 30-45 min today)

---

## 3. USER STORIES & ACCEPTANCE CRITERIA

### 3.1 User Story Format

**[USER TYPE] - [JOB] - [BENEFIT]**

```
As a [user type],
I want to [action/capability],
So that [business value/outcome].

Acceptance Criteria:
- AC1: [specific testable criterion]
- AC2: [specific testable criterion]
- ...
```

### 3.2 Core User Stories (MVP - 20 stories)

#### **Story 1: Business User - Upload Books**

```
As a Finance Manager,
I want to upload my books (sales & purchase registers) in CSV or Excel format,
So that the system can reconcile them against GST portal data.

Acceptance Criteria:
AC1: I can upload CSV/Excel files via drag-and-drop interface
AC2: System validates mandatory columns (Invoice #, GSTIN, Amount, Date)
AC3: System reports errors with row/column specificity (e.g., "Row 15: Amount is text, not number")
AC4: System accepts files up to 500 MB
AC5: Upload completes in < 30 seconds for 10,000 invoices
AC6: System stores file in S3 with encryption
AC7: I receive confirmation message with file summary (X invoices uploaded)

Definition of Done:
- Code written & reviewed
- Unit tests pass (80%+ coverage)
- Integration tested with real data
- UI responsive on desktop & tablet
- Error messages are user-friendly
```

#### **Story 2: Business User - Reconcile Monthly GST**

```
As a Finance Manager,
I want to run a reconciliation after uploading books and GST data,
So that I can identify mismatches and their root causes in < 5 minutes.

Acceptance Criteria:
AC1: System auto-matches invoices across books, GSTR-1, GSTR-2B, GSTR-3B
AC2: System classifies matches into 4 buckets (Matched, Mismatch-Value, Missing-in-Books, Missing-in-GSTR)
AC3: Processing completes in < 5 minutes for 10,000 invoices (async, user sees "Processing..." message)
AC4: System stores reconciliation result (can be retrieved later)
AC5: Dashboard updates in real-time showing progress & final results
AC6: I can cancel reconciliation if needed (via cancel button)

Definition of Done:
- Reconciliation engine tested with 10k, 100k, 1M invoice datasets
- Performance benchmarks met (< 5 min for 10k)
- Error handling (graceful failures, retry logic)
- Database indexed for fast queries
- Monitoring alerts configured (slow reconciliations)
```

#### **Story 3: Business User - View Reconciliation Results**

```
As a Finance Manager,
I want to see reconciliation results in a clear dashboard,
So that I understand the health of my GST compliance at a glance.

Acceptance Criteria:
AC1: Dashboard displays 4 key metrics:
     - Total invoices: X
     - Matched: Y (Z%)
     - Mismatch: A (B%)
     - Missing: C (D%)
AC2: Visual charts (pie, bar, heatmap) show data distribution
AC3: I can filter by date range, GSTIN, supplier, tax rate
AC4: Drill-down: Click on any metric → see detailed list of invoices
AC5: Dashboard loads in < 2 seconds (cached data)
AC6: Real-time updates (refreshes every 30 seconds when reconciliation running)

Definition of Done:
- React component built & tested
- Charts render correctly (Recharts)
- Filters work accurately
- Performance optimized (< 2 sec load)
- Mobile-responsive design
```

#### **Story 4: Business User - View Mismatch Explanation**

```
As a Finance Manager,
I want to understand WHY each mismatch occurred (not just that it occurred),
So that I can take informed action (contact supplier, adjust books, etc.).

Acceptance Criteria:
AC1: For each mismatch, system shows natural language explanation:
     - "Invoice INV123 (Supplier: ABC Corp, GSTIN: 05ABC...) amount in books is ₹10,000, but GSTR-2B shows ₹10,500 (5% difference). Root cause: Possible rounding or data entry error."
AC2: Explanation includes root cause category: Data Entry Error / Filing Delay / Fraud Suspicion / Compliance Issue / Rounding / Regulatory Change
AC3: Explanation includes suggested next step: "Contact supplier for correction" / "Adjust books" / "Raise debit note"
AC4: Confidence score displayed (e.g., "High confidence: 95%")
AC5: Graph visualization shows the mismatch path (Supplier → Invoice → GSTR-2B)
AC6: Click "View Details" → see full transaction data

Definition of Done:
- Explanation generation logic implemented
- Natural language quality tested with users
- Graph visualization (Cytoscape.js) renders correctly
- Confidence scoring algorithm validated
```

#### **Story 5: Business User - Risk Score Dashboard**

```
As a Finance Manager,
I want to see risk scores for my vendors and transactions,
So that I can prioritize actions and identify high-risk ITC claims.

Acceptance Criteria:
AC1: Dashboard shows vendor risk scores (0-100):
     - Green (0-30): Low risk
     - Yellow (30-70): Medium risk
     - Red (70-100): High risk
AC2: For each high-risk vendor, system shows:
     - Risk score & factors (filing history, mismatch frequency, network patterns)
     - Recommended action (contact, follow-up, escalate)
AC3: Transaction risk score breakdown:
     - Amount-based risk (higher amounts = higher risk)
     - Supplier risk (inherited from vendor score)
     - Matching status (unmatched = higher risk)
AC4: Taxpayer portfolio risk: Aggregate score based on vendor mix & transaction health
AC5: Risk visualization: Heatmap showing vendor risk grid
AC6: Filter by risk level & see actionable list

Definition of Done:
- Risk scoring algorithm implemented (rule-based)
- Scores validated against real GST data
- Visualization renders correctly (heatmap)
- Performance acceptable (< 1 sec load)
```

#### **Story 6: CA - View Multiple Clients**

```
As a Chartered Accountant,
I want to see a list of all my assigned clients and their reconciliation status,
So that I can prioritize work and track progress across my portfolio.

Acceptance Criteria:
AC1: Dashboard shows table of all assigned clients:
     - Client Name | GSTIN | Last Reconciliation | Matching % | Risk Score | Status
AC2: Status indicators:
     - ✅ Complete (reconciliation done)
     - ⚠️ Needs Attention (high-risk items)
     - ❌ Failed (error during reconciliation)
     - ⏳ Pending (scheduled for reconciliation)
AC3: Click on client → view detailed reconciliation dashboard for that client
AC4: Quick-filter by status, risk level, last reconciliation date
AC5: Sort by matching %, risk, or name
AC6: Bulk actions: "Reconcile All Pending" / "Export All Reports"
AC7: Dashboard loads in < 2 seconds (paginated, 50 clients/page)

Definition of Done:
- React component for client list
- Table sorting/filtering implemented
- Bulk actions working
- Performance optimized
- Mobile-responsive
```

#### **Story 7: CA - Bulk Reconciliation**

```
As a Chartered Accountant,
I want to reconcile 50+ clients in parallel (not sequentially),
So that I can serve more clients in the same time.

Acceptance Criteria:
AC1: Click "Reconcile All Pending" → system queues jobs for all pending clients
AC2: System processes up to 10 reconciliations in parallel (Celery workers)
AC3: Dashboard shows progress: "15/50 completed, 10 in progress, 25 pending"
AC4: Each client reconciliation takes < 5 minutes (same as single client)
AC5: Estimated total time: 25 minutes for 50 clients (vs. 250 min sequential)
AC6: Notifications sent as each client completes
AC7: Option to cancel reconciliations in-progress
AC8: Audit trail logs all batch actions

Definition of Done:
- Celery job queue configured
- Parallel processing tested (load tested)
- Progress tracking UI implemented
- Database locks handled (no data conflicts)
- Error handling (partial failures)
```

#### **Story 8: CA - Generate Client Reports**

```
As a Chartered Accountant,
I want to generate professional PDF/Excel reports for all my clients,
So that I can send them directly without additional formatting.

Acceptance Criteria:
AC1: Report includes:
     - Reconciliation summary (matched %, mismatches, risk score)
     - ITC reconciliation (claimed vs available)
     - Sales reconciliation (GSTR-1 vs books)
     - High-risk items (details + recommendations)
     - Audit trail (summary of actions taken)
AC2: Report is professional quality (branded with CA firm logo, if provided)
AC3: Export formats: PDF (for sharing) + Excel (for further analysis)
AC4: Bulk export: "Export All Reports" → creates ZIP file with PDFs for all 50 clients
AC5: Reports generated in background (takes 30 sec - 1 min per report)
AC6: Email notification when all reports ready, with ZIP download link
AC7: Confidentiality: "Company Confidential" watermark on PDFs

Definition of Done:
- Report template created (HTML/CSS)
- PDF generation tested (jsPDF + html2pdf)
- Excel export tested (SheetJS)
- Bulk generation tested (background job)
- Email notification working
```

#### **Story 9: Business User - Download Report**

```
As a Finance Manager,
I want to download a professional report of my reconciliation,
So that I can share with my CA, auditor, or GST officer.

Acceptance Criteria:
AC1: Report available in 2 formats: PDF (professional) + Excel (data for analysis)
AC2: PDF includes:
     - Executive summary (1 page): Key metrics, risk highlights
     - Detailed reconciliation (tables): All mismatches with explanations
     - Graphs: Matching %, risk distribution
     - Year-end checklist: GSTR-9/9C readiness
     - Audit trail: Summary of actions/approvals
AC3: Excel includes:
     - Matched invoices (with confirmation)
     - Mismatch invoices (with root cause, suggestion)
     - Audit trail (timestamps, users)
AC4: Report generated in < 1 minute
AC5: File size reasonable (< 20 MB for 10k invoices)
AC6: Report has confidentiality marking
AC7: Option to email report directly (optional)

Definition of Done:
- Report template designed & tested
- PDF generation optimized
- Excel export tested
- Performance acceptable
- User testing passed
```

#### **Story 10: Business User - Explainable Audit Trail**

```
As a Finance Manager,
I want to see an audit trail showing what happened to every mismatch,
So that I have evidence for tax officers if questioned.

Acceptance Criteria:
AC1: Audit trail shows:
     - Timestamp (UTC) & user who took action
     - Action type (identified mismatch, approved, amended, resolved)
     - Before/after values (original amount → amended amount)
     - Digital signature (cryptographic hash)
AC2: Tamper detection: If anyone modifies the trail, system alerts
AC3: Trail is immutable (write-once, cannot delete/modify)
AC4: Export as PDF/Excel for tax officers (with digital signatures)
AC5: Search capability: Find entries by date, user, action type
AC6: Dashboard shows "Recent Actions" (last 10 actions)

Definition of Done:
- Immutable storage implemented (PostgreSQL with constraints)
- Digital signatures (cryptographic hashing)
- Tamper detection working
- UI for viewing trail built
- Export functionality working
```

#### **Story 11: Government Official - View High-Risk Vendors**

```
As a GST Officer,
I want to see a real-time list of high-risk vendors in my jurisdiction,
So that I can prioritize show-cause notices and fraud investigation.

Acceptance Criteria:
AC1: Dashboard shows list of vendors with risk scores > 70 (high-risk)
AC2: For each vendor:
     - GSTIN, Name, Risk Score (color-coded)
     - Risk factors (filing delays, mismatch frequency, network patterns)
     - Anomalies detected (ITC spike, circular trading, etc.)
     - Recommended action (issue notice, investigation, etc.)
AC3: Click on vendor → see transaction graph & detailed analysis
AC4: Filter by:
     - Risk score range
     - Anomaly type (ITC spike, circular trading, etc.)
     - Period (month/quarter)
AC5: Dashboard data updated daily (batch job)
AC6: Notifications sent for new high-risk vendors

Definition of Done:
- Government portal UI built
- Risk scoring algorithm validated
- Graph visualization working
- Data privacy: Ensure only assigned taxpayers visible
```

#### **Story 12: Government Official - Generate Show-Cause Notice**

```
As a GST Officer,
I want to generate a show-cause notice to a high-risk vendor,
So that I can request explanation for suspicious transactions.

Acceptance Criteria:
AC1: Click "Generate Notice" on vendor → Notice template auto-fills with facts:
     - Vendor GSTIN, Name, Address
     - Specific transactions flagged (dates, amounts, GSTR-1 amounts)
     - Risk factors (circular trading, ITC spike, etc.)
     - Evidence (audit trail, graph paths)
AC2: Officer can review & customize notice text
AC3: Notice includes deadline (30 days from issue date)
AC4: Auto-generates reference number & issue date
AC5: System stores notice (audit trail) with timestamp
AC6: Taxpayer gets notification (email / portal alert)
AC7: Officer can track response status (issued, responded, expired, etc.)

Definition of Done:
- Notice template created (HTML/CSS)
- Form fields auto-populated from system data
- PDF generation working
- Email notification to taxpayer
- Response tracking implemented
```

#### **Story 13: Business User - Fraud Detection Alert**

```
As a Finance Manager,
I want to be alerted if the system detects unusual patterns (fraud indicators),
So that I can investigate immediately.

Acceptance Criteria:
AC1: System detects & alerts on:
     - ITC spike (> 50% increase vs. 3-month average)
     - Circular trading (A→B→C→A same amount)
     - Duplicate invoices (same invoice # filed twice)
     - Sudden new vendor (new GSTIN claiming large ITC)
AC2: Alert appears on dashboard (red badge)
AC3: Alert includes:
     - Description of anomaly
     - Affected vendors/invoices
     - Risk level (critical/high/medium)
     - Recommended action
AC4: Click alert → see detailed analysis & graph
AC5: Option to resolve/dismiss alert
AC6: Email notification for critical alerts

Definition of Done:
- Anomaly detection algorithms implemented (rule-based)
- Alerts displayed on dashboard
- Email notification working
- User testing passed
```

#### **Story 14: Business User - Suggested Corrections**

```
As a Finance Manager,
I want the system to suggest corrections for common mismatch patterns,
So that I can resolve issues quickly.

Acceptance Criteria:
AC1: System suggests corrections for:
     - Period-shift: "Invoice dated Oct 15, filed in Nov → move to Oct books"
     - Rounding tolerance: "₹4.50 difference → acceptable, mark as resolved"
     - Debit note: "Overcharge by ₹10,000 → suggest debit note"
     - Supplier amendment: "Contact supplier for correction"
AC2: For each suggestion:
     - Description of issue & suggestion
     - Confidence score (85%+)
     - Action button: "Apply Suggestion" / "Dismiss" / "Manual Review"
AC3: If approved, system auto-adjusts books / creates DN / sends supplier request
AC4: System logs all suggestions & approvals (audit trail)
AC5: User can override suggestion (with reason)

Definition of Done:
- Suggestion algorithms implemented
- Confidence scoring validated
- Action buttons working
- Audit trail complete
```

#### **Story 15: Business User - Compliance Deadline Alerts**

```
As a Finance Manager,
I want to be reminded of critical GST deadlines,
So that I don't miss filing dates or amendment deadlines.

Acceptance Criteria:
AC1: System tracks & alerts on:
     - GSTR-1 filing deadline (10th of next month)
     - GSTR-3B filing deadline (20th of next month)
     - ITC amendment deadline (Nov 30, FY-end)
     - GSTR-9/9C filing deadline (Dec 31, FY-end)
AC2: Alerts shown on dashboard:
     - X days remaining
     - Red/yellow/green indicator (urgent/warning/ok)
AC3: Alert details:
     - Deadline date
     - What needs to be done (reconciliation status, amendments needed)
     - Reference links (GSTN, instructions)
AC4: Email reminder 7 days & 1 day before deadline
AC5: Escalate to "Action Required" if deadline < 3 days away

Definition of Done:
- Alert logic implemented
- Dashboard alerts working
- Email reminders sent
- User testing passed
```

#### **Story 16: CA - Send Reports to Clients**

```
As a Chartered Accountant,
I want to send reconciliation reports to my clients directly,
So that I can maintain professional communication.

Acceptance Criteria:
AC1: Select clients → Click "Email Reports"
AC2: System opens email template with:
     - Pre-filled recipient (client email)
     - Subject: "GST Reconciliation Report - [Month/FY]"
     - Body: Professional message
     - Attachment: PDF report
AC3: CA can customize message before sending
AC4: System sends email & logs delivery (audit trail)
AC5: Client receives email with download link (or PDF attachment)
AC6: Tracking: CA can see "Sent", "Opened", "Downloaded" status
AC7: System respects client's email preference (if any)

Definition of Done:
- Email template created
- Email sending service integrated (SMTP or SES)
- Delivery tracking implemented
- User testing passed
```

#### **Story 17: Business User - View Year-End Checklist**

```
As a Finance Manager,
I want a checklist showing my GSTR-9/9C readiness,
So that I know what's left to do before year-end filing.

Acceptance Criteria:
AC1: Checklist includes:
     - ✅ All 12 monthly reconciliations complete?
     - ✅ All ITC amendments filed by Nov 30?
     - ✅ All high-risk items resolved?
     - ✅ All show-cause notices responded?
     - ✅ Payment reconciliation complete?
     - ✅ No pending mismatches from prior months?
AC2: Status indicator: Ready / Pending / At Risk
AC3: For each incomplete item:
     - What's missing
     - Why it's blocking GSTR-9/9C
     - Recommended action
AC4: Link to detailed view (see which months/items are pending)
AC5: Report-ready: Can export as PDF

Definition of Done:
- Checklist logic implemented
- Dashboard display working
- Status tracking accurate
```

#### **Story 18: Government Official - Track Response to Notice**

```
As a GST Officer,
I want to track whether taxpayers respond to show-cause notices,
So that I can follow up on non-responders.

Acceptance Criteria:
AC1: Notice tracking dashboard shows:
     - Notice # | Issued Date | Response Due | Status | Taxpayer Response
AC2: Status values:
     - Issued (notice sent, response awaited)
     - Response Received (taxpayer submitted response)
     - Accepted (response addresses concerns, case closed)
     - Rejected (response inadequate, further action needed)
AC3: Alert: If response not received 5 days before deadline
AC4: Click on notice → see full notice + taxpayer response (if any)
AC5: Officer can:
     - Mark as "Accepted" / "Rejected"
     - Request additional info
     - Close case
AC6: Audit trail: All actions logged

Definition of Done:
- Notice tracking database schema
- Dashboard UI built
- Status tracking working
- Email reminders implemented
```

#### **Story 19: Graph Visualization - Interactive Exploration**

```
As a CA or Government Official,
I want to explore transaction relationships in a graph visualization,
So that I can identify fraud patterns & understand supply chains.

Acceptance Criteria:
AC1: Dashboard shows interactive graph (Cytoscape.js):
     - Nodes: Taxpayers, Invoices, Suppliers, GSTR returns
     - Edges: SUPPLIED_TO, CLAIMS_ITC_FROM, MATCHES, MISMATCHES
AC2: Visual encoding:
     - Node color: Risk level (red/yellow/green)
     - Node size: Transaction volume
     - Edge width: Match confidence
AC3: Interactions:
     - Drag nodes to rearrange
     - Click node → show properties (GSTIN, amount, date, etc.)
     - Hover edge → show relationship details
     - Zoom & pan
     - Search: Find node by GSTIN / Invoice #
AC4: Highlighting:
     - Select path (Supplier → Retailer chain)
     - Highlight all related nodes
AC5: Performance: Handle up to 1000 nodes smoothly
AC6: Export: Save graph as image (PNG/SVG)

Definition of Done:
- Cytoscape.js integrated
- Graph rendering optimized
- Interactions smooth
- Performance tested (1000+ nodes)
```

#### **Story 20: Immutable Audit Trail with Digital Signatures**

```
As a Government Official or Auditor,
I want to verify that audit logs have not been tampered with,
So that I can trust the evidence for legal proceedings.

Acceptance Criteria:
AC1: Audit trail stores for every action:
     - Timestamp (UTC)
     - User ID, User Name, User Email
     - IP Address
     - Action Type (login, upload, reconcile, approve, amend)
     - Record ID, Before Value, After Value
     - Digital Signature (SHA-256 hash)
AC2: Hash chain: Current entry includes hash of previous entry
AC3: Tamper detection:
     - If any entry modified, hash breaks
     - System detects & alerts
     - Maintains original entry + change log
AC4: Export:
     - PDF with digital signatures (legally valid)
     - Excel with all details
AC5: Verification:
     - Third party can verify signatures using public key
     - Integrity proof for court submission
AC6: Immutability: Enforced at database level (constraints)

Definition of Done:
- Cryptographic hashing implemented (SHA-256)
- Hash chain logic implemented
- Tamper detection working
- Digital signature generation working
- Export functionality complete
```

---

## 4. FEATURE SPECIFICATIONS

### 4.1 Core Reconciliation Engine Spec

**Feature: Four-Bucket Matching**

```
Purpose: Classify invoices into 4 distinct buckets based on matching status

Input:
- Books invoices (from uploaded CSV/Excel)
- GSTR-1 invoices (from uploaded CSV/Excel)
- GSTR-2B invoices (from uploaded CSV/Excel)
- GSTR-3B data (optional, for validation)

Matching Rules:
Bucket 1 - MATCHED:
  Criteria: Invoice found in Books AND GSTR-1 AND GSTR-2B with:
    - Same invoice number (exact match)
    - Same supplier GSTIN (exact match)
    - Amount matches within ±₹5 (or configurable tolerance)
    - Date within ±5 days (or configurable tolerance)
  Action: Mark as "Matched"
  Trust Score: 95%+

Bucket 2 - MISMATCH-VALUE:
  Criteria: Invoice found in Books AND GSTR but amounts differ:
    - Amount difference > ₹5 (exceeds tolerance)
    - Difference < 10% of invoice value (not a fraud-level difference)
  Action: Flag as "Mismatch-Value"
  Root Cause: Possible rounding, tax calculation difference, data entry
  Trust Score: 60-80%

Bucket 3 - MISSING-IN-BOOKS:
  Criteria: Invoice found in GSTR but NOT in Books
  Action: Flag as "Missing-in-Books"
  Root Cause: Not recorded by business (oversight, pending entry)
  Risk: Cannot claim ITC (tax liability issue)
  Trust Score: 80%+

Bucket 4 - MISSING-IN-GSTR:
  Criteria: Invoice found in Books but NOT in GSTR or GSTR-2B
  Action: Flag as "Missing-in-GSTR"
  Root Cause: Supplier not filed GSTR (filed late, blocked account, etc.)
  Risk: Cannot claim ITC yet (may become available later)
  Trust Score: 85%+

Output:
{
  "reconciliation_id": "RECON-20260430-001",
  "period": "2026-04",
  "summary": {
    "total_invoices_books": 10000,
    "total_invoices_gstr": 9800,
    "matched": {"count": 8500, "percentage": 85.0},
    "mismatch_value": {"count": 1200, "percentage": 12.0},
    "missing_in_books": {"count": 50, "percentage": 0.5},
    "missing_in_gstr": {"count": 250, "percentage": 2.5}
  },
  "buckets": [
    {
      "bucket": "MATCHED",
      "invoices": [
        {
          "invoice_id": "INV-001",
          "invoice_number": "INV123",
          "supplier_gstin": "05ABCDE1234F1ZZ",
          "amount_books": 10000,
          "amount_gstr": 10000,
          "tax_rate": 18.0,
          "date": "2026-04-15",
          "status": "MATCHED",
          "confidence": 0.95
        }
      ]
    },
    ...
  ]
}

Performance:
- Processing: < 5 minutes for 10,000 invoices
- Query time: < 500ms for result retrieval
- Storage: All results cached in Redis (30-second TTL)

Configuration:
- Amount tolerance: ±₹5 (user-configurable)
- Date tolerance: ±5 days (user-configurable)
- Match confidence threshold: 90% (for system recommendations)
```

### 4.2 Risk Scoring Engine Spec

**Feature: Vendor Risk Scoring**

```
Purpose: Calculate a risk score (0-100) for each vendor based on multiple factors

Inputs:
- Vendor GSTIN
- Filing history (on-time vs. late)
- Mismatch frequency (% of invoices with mismatches)
- Network patterns (graph centrality, unusual connections)
- Anomalies (ITC spikes, sudden registration, etc.)

Calculation:
Risk Score = (Filing Risk × 0.30) + (Mismatch Risk × 0.30) + (Network Risk × 0.20) + (Pattern Risk × 0.20)

Component 1: Filing Risk (0-100)
  On-time filing: 0 points
  Late filing (1-30 days): 5 points
  Late filing (>30 days): 15 points
  No filing (blocked account): 25 points
  New registration (<3 months): 10 points
  Max: 25 points → normalize to 0-100 scale

Component 2: Mismatch Risk (0-100)
  Mismatch rate < 1%: 0 points
  Mismatch rate 1-5%: 5 points
  Mismatch rate 5-10%: 10 points
  Mismatch rate > 10%: 20 points
  Duplicates detected: +5 points
  Max: 25 points → normalize to 0-100 scale

Component 3: Network Risk (0-100)
  Centrality score (0-1): Convert to 0-25 points
  - Vendor is hub of circular trading: +15 points
  - Vendor connects unrelated entities: +10 points
  - Vendor supply chain is unusual (many hops): +5 points
  Max: 25 points

Component 4: Pattern Risk (0-100)
  ITC spike (>50% increase vs. 3-month avg): 15 points
  Sudden transaction volume increase: 10 points
  Frequent amount changes: 5 points
  Connection to flagged vendors: 10 points
  Max: 25 points

Output:
{
  "vendor_gstin": "05ABCDE1234F1ZZ",
  "vendor_name": "ABC Distributors",
  "risk_score": 72,
  "risk_level": "HIGH",
  "components": {
    "filing_risk": 80,
    "mismatch_risk": 60,
    "network_risk": 70,
    "pattern_risk": 75
  },
  "factors": [
    {"factor": "Late filing history", "impact": "high", "recommendation": "Monitor closely"},
    {"factor": "ITC spike in March", "impact": "high", "recommendation": "Request explanation"}
  ],
  "calculation_timestamp": "2026-04-30T10:30:00Z"
}

Interpretation:
Risk Score 0-30: Green (Low Risk) - Routine monitoring
Risk Score 30-70: Yellow (Medium Risk) - Regular review
Risk Score 70-100: Red (High Risk) - Immediate investigation / notice

Update Frequency:
- Real-time: On every new invoice/reconciliation
- Cached: 1 hour TTL in Redis
- Batch refresh: Daily job (recalculate all vendor scores)

Audit Trail:
- Every score calculation logged
- Score history tracked (score over time)
- Factors that changed documented
```

---

## 5. USER INTERFACE MOCKUPS (Text)

### 5.1 Main Dashboard - Business User

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    GRIP - GST Reconciliation Dashboard                      │
├─────────────────────────────────────────────────────────────────────────────┤
│  Welcome back, Ravi Kumar! | Settings | Logout                              │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  PERIOD: April 2026  [Change Period ▼]   [Upload Files]  [Reconcile Now]   │
│                                                                              │
│  ┌──────────────────────────────────────────────────────────────────────┐   │
│  │ RECONCILIATION SUMMARY                                               │   │
│  ├──────────────────────────────────────────────────────────────────────┤   │
│  │                                                                      │   │
│  │  Total Invoices: 10,000  │  Matched: 8,500 (85%)  │  Mismatches    │   │
│  │                          │                        │  1,200 (12%)    │   │
│  │  Missing in Books: 200 (2%)  │  Missing in GSTR: 100 (1%)           │   │
│  │                                                                      │   │
│  └──────────────────────────────────────────────────────────────────────┘   │
│                                                                              │
│  ┌────────────────────────────┐  ┌────────────────────────────────────────┐ │
│  │ MATCHING DISTRIBUTION      │  │ RISK ANALYSIS                          │ │
│  │ [Pie Chart]                │  │ ┌──────────────────────────────────┐  │ │
│  │ Matched: 85% (Green)       │  │ │ High-Risk Vendors: 15            │  │ │
│  │ Mismatch: 12% (Yellow)     │  │ │ Medium-Risk: 45                  │  │ │
│  │ Missing: 3% (Red)          │  │ │ Low-Risk: 40                     │  │ │
│  │                            │  │ └──────────────────────────────────┘  │ │
│  └────────────────────────────┘  └────────────────────────────────────────┘ │
│                                                                              │
│  ┌──────────────────────────────────────────────────────────────────────┐   │
│  │ HIGH-RISK ITEMS (15 items - ACTION NEEDED)                           │   │
│  ├──────────────────────────────────────────────────────────────────────┤   │
│  │ Invoice # | Supplier | Amount | Risk | Reason          | Action     │   │
│  ├──────────────────────────────────────────────────────────────────────┤   │
│  │ INV-456   | ABC Corp | ₹50K   | ⚠️ High | ITC not in GSTR-2B | [View] │   │
│  │ INV-789   | XYZ Ltd  | ₹75K   | ⚠️ High | Circular trading  | [View] │   │
│  │ INV-012   | QRS Inc  | ₹30K   | ⚠️ Med  | Amount mismatch   | [View] │   │
│  │ ...                                                                  │   │
│  └──────────────────────────────────────────────────────────────────────┘   │
│                                                                              │
│  ┌──────────────────────────────────────────────────────────────────────┐   │
│  │ COMPLIANCE DEADLINE ALERTS                                           │   │
│  ├──────────────────────────────────────────────────────────────────────┤   │
│  │ 🔴 ITC Amendment Deadline: 7 days left (Nov 30)                      │   │
│  │ 🟡 GSTR-9/9C Filing: 45 days left (Dec 31)                           │   │
│  │ ✅ Monthly reconciliation: Complete                                   │   │
│  └──────────────────────────────────────────────────────────────────────┘   │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 5.2 Mismatch Detail View

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                          MISMATCH DETAIL VIEW                               │
├─────────────────────────────────────────────────────────────────────────────┤
│  < Back to Dashboard                                                         │
│                                                                              │
│  Invoice: INV-456 | Supplier: ABC Corp | GSTIN: 05ABCDE1234F1ZZ            │
│  ──────────────────────────────────────────────────────────────────────────  │
│                                                                              │
│  ┌─ MISMATCH EXPLANATION ────────────────────────────────────────────────┐  │
│  │                                                                      │  │
│  │  ⚠️  HIGH RISK ITEM                                                 │  │
│  │                                                                      │  │
│  │  What Happened:                                                     │  │
│  │  Invoice INV-456 (₹50,000) is recorded in your books, but it's     │  │
│  │  NOT appearing in GSTR-2B (supplier's GSTR-1 filing).             │  │
│  │                                                                      │  │
│  │  Why This Matters:                                                  │  │
│  │  You cannot claim Input Tax Credit (ITC ₹9,000) on this invoice    │  │
│  │  until it appears in GSTR-2B. This puts your ITC at risk of       │  │
│  │  disallowance.                                                      │  │
│  │                                                                      │  │
│  │  Root Cause (Likely):                                               │  │
│  │  1. Supplier has NOT filed GSTR-1 yet (filed late)                │  │
│  │  2. Supplier's GSTR was filed but invoice not included             │  │
│  │  3. Invoice number/GSTIN mismatch (supplier filed differently)     │  │
│  │                                                                      │  │
│  │  Recommended Actions:                                               │  │
│  │  ☐ Contact supplier: Request confirmation of GSTR filing          │  │
│  │  ☐ Verify invoice details: Check supplier GSTIN, invoice #        │  │
│  │  ☐ Check GSTR portal: Wait for supplier to file (refresh in 2 hrs)│  │
│  │  ☐ Request debit note: If supplier issued amended invoice          │  │
│  │                                                                      │  │
│  │  Confidence: 95% (System detected missing in GSTR-2B)             │  │
│  └──────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  ┌─ TRANSACTION GRAPH ───────────────────────────────────────────────────┐  │
│  │                                                                      │  │
│  │   Your Books          GSTR-1 (Supplier)      GSTR-2B               │  │
│  │  ┌──────────┐         ┌──────────┐         ┌──────────┐            │  │
│  │  │ INV-456  │────────X│          │    ??   │  (empty) │            │  │
│  │  │ ₹50,000  │         │Not Filed │         │          │            │  │
│  │  └──────────┘         └──────────┘         └──────────┘            │  │
│  │                                                                      │  │
│  │  Missing edge: Supplier hasn't filed GSTR-1                       │  │
│  │                                                                      │  │
│  └──────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  [Mark as Resolved]  [Contact Supplier]  [Edit]  [Close]                   │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 5.3 Graph Visualization

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                     TRANSACTION RELATIONSHIP GRAPH                          │
├─────────────────────────────────────────────────────────────────────────────┤
│  [Search: ______] [Zoom +/-] [Reset View] [Export as Image]                │
│                                                                              │
│  ┌───────────────────────────────────────────────────────────────────────┐  │
│  │                                                                       │  │
│  │         ┌─────────────────┐                                          │  │
│  │         │  ABC Corp       │                                          │  │
│  │         │  (Supplier)     │                                          │  │
│  │         │  Risk: 72/100   │                                          │  │
│  │         └────────┬────────┘                                          │  │
│  │                  │                                                   │  │
│  │     ┌────────────│────────────┐                                     │  │
│  │     │       SUPPLIED_TO        │                                     │  │
│  │     │     (INV-456, ₹50K)      │                                     │  │
│  │     │                          │                                     │  │
│  │     ↓                          ↓                                     │  │
│  │  ┌─────────────┐         ┌──────────────┐                           │  │
│  │  │ Your Books  │         │ XYZ Distrib. │                           │  │
│  │  │ (Buyer)     │────────→│ (Seller)     │                           │  │
│  │  │ Risk: 28/100│ MATCHES │ Risk: 45/100 │                           │  │
│  │  └─────────────┘         └──────────────┘                           │  │
│  │                                  │                                   │  │
│  │                                  │ SUPPLIED_TO                       │  │
│  │                                  │ (INV-100, ₹50K)                   │  │
│  │                                  ↓                                   │  │
│  │                          ┌──────────────┐                           │  │
│  │                          │ Retail Store │                           │  │
│  │                          │ (Buyer)      │                           │  │
│  │                          │ Risk: 82/100 │                           │  │
│  │                          └──────┬───────┘                           │  │
│  │                                  │                                   │  │
│  │                                  │ (Suspicious: Circular?)           │  │
│  │                                  ↓                                   │  │
│  │                          ┌──────────────┐                           │  │
│  │                          │ ABC Corp     │                           │  │
│  │                          │ (Back to A)  │  🔴 FRAUD ALERT           │  │
│  │                          │ Risk: 92/100 │  Circular Trading!        │  │
│  │                          └──────────────┘                           │  │
│  │                                                                      │  │
│  │  [Click on node for details] [Highlight path] [Export graph]       │  │
│  │                                                                       │  │
│  └───────────────────────────────────────────────────────────────────────┘  │
│                                                                              │
│  Legend: ● High Risk  ○ Medium Risk  ◯ Low Risk                             │
│          ━━━ Matches  ┈┈┈ Mismatches  ✗ Missing                             │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 6. DATA MODELS

### 6.1 Neo4j Graph Nodes & Edges

**Nodes:**
```cypher
(:Taxpayer {gstin, pan, name, organization_id, registration_date})
(:Invoice {invoice_id, invoice_number, amount, date, hsn_code, tax_rate, status, source})
(:Supplier {gstin, name, filing_status})
(:Buyer {gstin, name})
(:GSTR1 {period, filed_date, status, total_amount})
(:GSTR2B {period, filed_date, status, total_itc})
(:GSTR3B {period, filed_date, status, tax_payable, itc_claimed})
(:eInvoice {irn, date, amount})
(:eWayBill {eway_bill_id, date, amount})
```

**Edges (Relationships):**
```cypher
(Invoice)-[:ISSUED_BY {confidence: 0-1}]->(Supplier)
(Invoice)-[:ISSUED_TO {confidence: 0-1}]->(Buyer)
(Invoice)-[:REPORTED_IN {status: "matched/mismatched"}]->(GSTR1)
(Invoice)-[:AVAILABLE_IN {status: "found/not_found"}]->(GSTR2B)
(Taxpayer)-[:FILED {filing_date, status}]->(GSTR1)
(Taxpayer)-[:FILED {filing_date, status}]->(GSTR2B)
(Taxpayer)-[:FILED {filing_date, status}]->(GSTR3B)
(Invoice)-[:CLAIMS_ITC_FROM {amount, confidence}]->(Invoice)
(Invoice)-[:MATCHES {similarity_score: 0-1}]->(Invoice)
(Invoice)-[:MISMATCHES {reason: "value/gstin/date"}]->(Invoice)
(Invoice)-[:DUPLICATES]->(Invoice)
(Supplier)-[:FILED_LATE {days_late}]->(GSTR1)
```

### 6.2 PostgreSQL Tables (Key Tables)

```sql
-- Users & Organizations
CREATE TABLE users (
  id UUID PRIMARY KEY,
  email VARCHAR(255) UNIQUE NOT NULL,
  password_hash VARCHAR(255) NOT NULL,
  role VARCHAR(50) NOT NULL,
  organization_id UUID NOT NULL,
  created_at TIMESTAMP,
  updated_at TIMESTAMP,
  last_login TIMESTAMP
);

CREATE TABLE organizations (
  id UUID PRIMARY KEY,
  name VARCHAR(255) NOT NULL,
  type VARCHAR(50),  -- 'Business', 'CA-Firm', 'Government'
  gstin_array TEXT[],  -- Array of GSTINs
  subscription_plan VARCHAR(50),
  created_at TIMESTAMP
);

-- Reconciliations & Results
CREATE TABLE reconciliations (
  id UUID PRIMARY KEY,
  organization_id UUID NOT NULL,
  gstin VARCHAR(50) NOT NULL,
  period VARCHAR(10),  -- 'YYYY-MM'
  status VARCHAR(50),  -- 'in-progress', 'completed', 'failed'
  matched_count INTEGER,
  mismatch_count INTEGER,
  missing_count INTEGER,
  created_at TIMESTAMP,
  completed_at TIMESTAMP
);

-- Immutable Audit Trail
CREATE TABLE audit_trail (
  id UUID PRIMARY KEY,
  user_id UUID NOT NULL,
  action_type VARCHAR(50),  -- 'login', 'upload', 'reconcile', 'approve'
  table_name VARCHAR(100),
  record_id VARCHAR(255),
  old_value TEXT,
  new_value TEXT,
  timestamp TIMESTAMP NOT NULL DEFAULT NOW(),
  ip_address VARCHAR(50),
  digital_signature VARCHAR(256),
  hash_chain VARCHAR(256),  -- Hash of previous entry for blockchain-style
  is_tampered BOOLEAN DEFAULT FALSE,
  CONSTRAINT audit_immutable PRIMARY KEY (id)
);

-- Reports
CREATE TABLE reports (
  id UUID PRIMARY KEY,
  reconciliation_id UUID NOT NULL,
  report_type VARCHAR(100),  -- 'summary', 'mismatch_detail', 'itc', etc.
  generated_by UUID NOT NULL,
  file_path VARCHAR(500),  -- S3 path
  download_count INTEGER DEFAULT 0,
  created_at TIMESTAMP,
  expires_at TIMESTAMP
);
```

---

## 7. API SPECIFICATIONS

### 7.1 Core API Endpoints (REST)

```
AUTH ENDPOINTS:
POST   /api/v1/auth/register
POST   /api/v1/auth/login
POST   /api/v1/auth/refresh
POST   /api/v1/auth/logout
GET    /api/v1/auth/me

FILE UPLOAD ENDPOINTS:
POST   /api/v1/files/upload        (CSV/Excel upload)
GET    /api/v1/files/{file_id}     (Download file)
DELETE /api/v1/files/{file_id}     (Delete file)

RECONCILIATION ENDPOINTS:
POST   /api/v1/reconciliations/start        (Trigger reconciliation)
GET    /api/v1/reconciliations/{id}         (Get results)
GET    /api/v1/reconciliations              (List all)
DELETE /api/v1/reconciliations/{id}         (Archive)

MISMATCH ENDPOINTS:
GET    /api/v1/mismatches                   (List all mismatches)
GET    /api/v1/mismatches/{id}              (Get details + explanation)
PUT    /api/v1/mismatches/{id}/resolve      (Mark resolved)
GET    /api/v1/mismatches/graph/{id}        (Get graph path)

RISK SCORING ENDPOINTS:
GET    /api/v1/vendors/{gstin}/risk-score   (Get vendor risk score)
GET    /api/v1/vendors/high-risk             (List high-risk vendors)
GET    /api/v1/transactions/{id}/risk        (Get transaction risk)

GRAPH ENDPOINTS:
GET    /api/v1/graph/nodes                  (Get all nodes)
GET    /api/v1/graph/edges                  (Get all edges)
POST   /api/v1/graph/query                  (Neo4j Cypher query)
GET    /api/v1/graph/paths/{from}/{to}     (Find paths)

REPORT ENDPOINTS:
POST   /api/v1/reports/generate             (Generate report)
GET    /api/v1/reports/{id}                 (Download report)
GET    /api/v1/reports                      (List all)

AUDIT TRAIL ENDPOINTS:
GET    /api/v1/audit-trail                  (Get audit logs)
GET    /api/v1/audit-trail/verify/{id}     (Verify signature)
```

### 7.2 Sample API Response (Reconciliation)

```json
{
  "id": "RECON-20260430-001",
  "organization_id": "ORG-123",
  "gstin": "05ABCDE1234F1ZZ",
  "period": "2026-04",
  "status": "completed",
  "started_at": "2026-04-30T10:00:00Z",
  "completed_at": "2026-04-30T10:04:30Z",
  "processing_time_seconds": 270,
  "summary": {
    "total_invoices": 10000,
    "matched": {
      "count": 8500,
      "percentage": 85.0
    },
    "mismatch_value": {
      "count": 1200,
      "percentage": 12.0
    },
    "missing_in_books": {
      "count": 50,
      "percentage": 0.5
    },
    "missing_in_gstr": {
      "count": 250,
      "percentage": 2.5
    }
  },
  "risk_analysis": {
    "high_risk_count": 15,
    "medium_risk_count": 45,
    "low_risk_count": 40,
    "fraud_patterns_detected": ["circular_trading", "itc_spike"]
  },
  "links": {
    "dashboard": "/reconciliations/RECON-20260430-001/dashboard",
    "mismatches": "/mismatches?reconciliation_id=RECON-20260430-001",
    "report": "/reports/generate?reconciliation_id=RECON-20260430-001"
  }
}
```

---

## 8. SUCCESS METRICS & KPIs

### 8.1 Product Metrics (Launch + 6 Months)

| Metric | Target | Why It Matters |
|---|---|---|
| **User Adoption** | 5,000 active users by month 6 | Validates market fit |
| **Reconciliation Accuracy** | 95%+ (rule-based matching) | Core product quality |
| **Time Savings** | 10+ hours/month per user | Primary value prop |
| **ITC Risk Detection** | Detect 100% of at-risk items | Prevents disallowance |
| **Customer Satisfaction (NPS)** | > 50 | User love for product |
| **System Uptime** | 99.9% | Enterprise reliability |
| **Fraud Detection Rate** | 90%+ (on verified patterns) | Government trust |

### 8.2 Business Metrics

| Metric | Target | Timeline |
|---|---|---|
| **Monthly Recurring Revenue (MRR)** | ₹10 lakh | Month 6 |
| **Annual Recurring Revenue (ARR)** | ₹1 crore | Year 1 |
| **Customer Acquisition Cost (CAC)** | ₹5,000-10,000 | Month 3 onwards |
| **Lifetime Value (LTV)** | ₹2 lakh+ (avg) | Year 2 |
| **Churn Rate** | < 5% monthly | Ongoing |
| **Expansion Revenue** | 20% of new revenue | Year 1 |

---

## 9. GLOSSARY

| Term | Definition |
|---|---|
| **GSTIN** | Goods and Services Tax Identification Number (15-digit unique ID) |
| **GSTR-1** | GST Return - Outward Supplies (sales by business) |
| **GSTR-2A** | Auto-populated inward supply data from supplier GSTR-1 filings |
| **GSTR-2B** | Supplier-side inward supplies (basis for ITC) |
| **GSTR-3B** | Monthly GST return (shows tax payable & ITC claimed) |
| **GSTR-9** | Annual return (summary of year-end GST data) |
| **GSTR-9C** | Finalization certificate (by CA) |
| **ITC** | Input Tax Credit (tax paid on purchases, claimed against sales tax) |
| **Reconciliation** | Matching books against GSTR filings to ensure consistency |
| **Mismatch** | Invoice/data discrepancy across books vs. GSTR |
| **Circular Trading** | Fake supply chain (A→B→C→A) to claim undue ITC |
| **Show-Cause Notice** | Regulatory demand for explanation (issued for compliance issues) |
| **e-Invoice** | Electronically signed invoice (via GSTN) |
| **e-Way Bill** | Digital travel document for goods in transit |
| **IMS** | Invoice Management System (mandatory from Oct 1, 2024) |

---

**End of PRD Document**

**Status**: ✅ Ready for Development & Testing

