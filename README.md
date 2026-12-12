# B2B Lead Cleaning & Deduplication Pipeline

Automated Python ETL script that sanitizes, normalizes, and deduplicates B2B prospect CSV exports prior to cold outreach ingestion.

## Pipeline Flow
`Raw CSV Export` ➔ `Industry Filter` ➔ `Company Name Normalization` ➔ `Cross-Run Deduplication` ➔ `Outreach-Ready CSV`

## What It Does
- **Industry Hygiene:** Filters out non-target verticals before leads enter outbound campaigns.
- **Entity Normalization:** Strips legal suffixes (`Ltd`, `LLC`, `Inc`, `PLC`) and cleans malformed multi-brand company names for natural email personalization.
- **Stateful Deduplication:** Logs processed email addresses across batches so multi-city runs never produce duplicate sends.

## Usage
```bash
python3 clean_leads.py path/to/raw_export.csv