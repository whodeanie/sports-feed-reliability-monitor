# Sports Feed Reliability Monitor

A deterministic data-quality release gate for sports feeds. It checks
completeness, freshness, required schema, duplicates, and anomaly rates before
downstream models or content systems consume a batch.

```bash
PYTHONPATH=src python3 -m sports_feed_reliability_monitor
python3 -m pytest
```

See [docs/PRD.md](docs/PRD.md).
