# Queue Lens

Queue Lens is a small Python service that reads support tickets from JSON Lines, classifies urgency with deterministic rules, and writes a prioritized CSV for an operations team.

Run:

```bash
python -m queue_lens.cli tickets.jsonl --output prioritized.csv
```

Current status: the classifier and CLI work locally. Deployment automation and production telemetry are not implemented.
