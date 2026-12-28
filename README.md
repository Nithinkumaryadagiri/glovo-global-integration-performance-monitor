# Global Integration Performance Monitor

Synthetic-data learning project for Glovo Account Management Integrations JR0088937. Not production data.

## Architecture
```mermaid
flowchart LR
 A[Partner and market inputs] --> B[Validation rules]
 B --> C[SLA and exception analytics]
 C --> D[Tracker and alerts]
 D --> E[Owner review]
```

## Run
`python3 main.py` and `python3 -m pytest -q` (or run test functions directly).

## Monitoring
Track data freshness, exception rate, SLA breaches, resolution time and alert precision. Metrics in demo are synthetic.
