
# SQL Analysis Documentation

## Project
Mono Data Retrieval Reliability Monitoring Pipeline

## 1. Database
Database: mono_retrieval.db

Main table: retrieval_attempts

Dimension table: institutions

Total retrieval records: 9,235
Total institutions: 5

## 2. SQL Analysis Completed

- Retrieval status counts
- Institution-level retrieval performance
- Problem attempt volumes and rates
- Failed, partial and unavailable retrievals
- Monthly institution reliability trends
- Institution status breakdown
- Institution details using an INNER JOIN

## 3. Exported SQL Reports

1. sql_institution_reliability_summary.csv
2. sql_monthly_institution_trends.csv
3. sql_institution_status_breakdown.csv

## 4. Reliability Definitions

Problem attempts:
FAILED + UNAVAILABLE + PARTIAL

High severity:
FAILED + UNAVAILABLE

Medium severity:
PARTIAL

Problem rate:
Problem attempts / Total attempts × 100

Affected accounts:
Distinct accounts with at least one problem
attempt during the dataset period.

## 5. Verification

The three SQL reports were compared with their
corresponding Python-generated reports.

Results:
- Institution reliability summary: PASS
- Monthly institution trends: PASS
- Institution status breakdown: PASS

All three SQL outputs matched Python results.

## 6. Limitations

- Dataset is synthetic.
- Institution names are illustrative.
- November data covers only part of the month.
- Reliability thresholds are prototype rules.
- No live Mono API integration is implemented.

## 7. Next Stage

Use the verified SQL outputs and existing
reliability analysis to build a Power BI dashboard.
