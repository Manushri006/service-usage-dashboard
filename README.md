# Service Pulse

A small operations dashboard for the supplied 30-day service usage data. Python 3 standard library only; run `python server.py` and open http://localhost:8000.

## Data handling

The source file is `data/service-usage.json`. The loader lowercases service names, which combines the `payments-api` / `Payments-API` case mismatch. It removes exact duplicate records (the repeated 2026-10-12 payments row). It leaves gaps visible as per-service day counts; it does not invent missing days. Missing p95 readings are excluded from latency averages. Negative costs are excluded from spend totals. The 2026-10-09 search cost is negative and treated as invalid. The daily chart uses request-weighted rates.

The supplied data has 241 rows across 30 dates: one exact duplicate, two differently cased service labels, two missing p95 values, one negative cost, and one absent web-gateway day. No errors greater than requests or negative request counts were found.

## Checks

`python -m unittest discover -s tests` runs small data handling tests. The dashboard includes date, service, and text filters; summary metrics; a daily rate chart; and a highest-error-rate callout.

## One thing to improve

I would add an explicit ingestion-quality panel that lists each rejected or normalized record with a link to its source row, so an operator can decide whether a negative cost is a credit or a data error.
