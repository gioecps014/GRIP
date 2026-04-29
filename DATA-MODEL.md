# GRIP Data Model Specification

## PostgreSQL Core Schema

## users
- id UUID PK
- email
- password_hash
- full_name
- role_id
- organization_id
- status
- created_at
- updated_at

Indexes:
- email unique
- organization_id

---

## organizations
- id
- name
- org_type
- gstin
- pan
- tenant_key
- created_at

---

## invoices
- id
- invoice_number
- gstin_supplier
- gstin_buyer
- invoice_date
- taxable_value
- cgst
- sgst
- igst
- source
- reconciliation_status
- risk_score

Indexes:
(invoice_number)
(gstin_supplier,invoice_date)
(reconciliation_status)

---

## reconciliations
- id
- org_id
- tax_period
- status
- matched_count
- mismatch_count
- run_started
- run_completed

---

## mismatches
- id
- reconciliation_id
- mismatch_type
- root_cause
- severity
- resolution_status
- explanation

---

## risk_scores
- id
- entity_type
- entity_id
- risk_score
- score_factors_json
- calculated_at

---

## audit_events
- id
- user_id
- action
- target_table
- target_record
- old_payload
- new_payload
- previous_hash
- current_hash
- created_at

Hash-chain immutable audit log.

---

# Neo4j Graph Model

## Nodes
Taxpayer
Supplier
Buyer
Invoice
Return
eInvoice
eWayBill
Mismatch
RiskAlert

---

## Relationships
(:Supplier)-[:ISSUED]->(:Invoice)
(:Invoice)-[:CLAIMED_BY]->(:Buyer)
(:Invoice)-[:MATCHES]->(:Invoice)
(:Invoice)-[:MISMATCHES]->(:Invoice)
(:Taxpayer)-[:FILED]->(:Return)
(:Supplier)-[:RISK_LINKED_TO]->(:Supplier)
(:Invoice)-[:TRIGGERS]->(:RiskAlert)

---

## Risk Scoring Inputs
Factors:
- mismatch frequency
- vendor filing quality
- graph anomaly signals
- duplicate suspicion
- circularity indicators
- historical compliance score

Risk bands:
0-30 low
31-60 medium
61-80 high
81-100 critical

---

## Redis Use
- session cache
- reconciliation result cache
- queue coordination
- dashboard hot data
- risk score caching

TTL:
- dashboard cache 1h
- session 24h

---

## Core Constraints
- tenant isolation mandatory
- invoice uniqueness controls
- immutable audit events
- referential integrity enforced
- no hard deletes for regulated records
```

---
