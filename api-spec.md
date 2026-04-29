# GRIP API Specification

Base:
/api/v1

---

## AUTH

POST /auth/login
POST /auth/refresh
POST /auth/logout
GET /auth/me

---

## ORGANIZATIONS
GET /organizations
POST /organizations
GET /organizations/{id}

---

## FILE INGESTION
POST /uploads/books
POST /uploads/gstr1
POST /uploads/gstr2b
POST /uploads/gstr3b

Response:
{
 job_id,
 status,
 records_ingested
}

---

## RECONCILIATION
POST /reconciliation/run
GET /reconciliation/{id}
GET /reconciliation/{id}/summary
GET /reconciliation/{id}/mismatches
POST /reconciliation/{id}/resolve

---

## FOUR-BUCKET RESULTS
GET /matching/matched
GET /matching/value-mismatch
GET /matching/missing-books
GET /matching/missing-gstr

---

## RISK ENGINE
GET /risk/vendors
GET /risk/invoices
GET /risk/alerts
GET /risk/graph/{entityId}

---

## DASHBOARD
GET /dashboard/summary
GET /dashboard/trends
GET /dashboard/compliance-health

---

## REPORTS
POST /reports/generate
GET /reports/{id}
GET /reports/download/{id}

Formats:
pdf
xlsx
csv

---

## AUDIT
GET /audit/events
GET /audit/trace/{recordId}

---

## Role Permissions Matrix
Business User:
- own data only

CA:
- assigned client portfolio

Government:
- supervised entities only

Admin:
- platform level

---

## Error Standard
{
 code,
 message,
 details,
 correlation_id
}

---

## Async Jobs
Long operations return:
- job id
- poll endpoint
- status
- result link
```

---
