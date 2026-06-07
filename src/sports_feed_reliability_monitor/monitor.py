from dataclasses import dataclass
from typing import Set, List


@dataclass(frozen=True)
class FeedBatch:
    feed_name: str
    records_received: int
    records_expected: int
    duplicate_records: int
    max_age_minutes: int
    anomaly_rate: float
    fields: Set[str]


@dataclass(frozen=True)
class FeedReport:
    feed_name: str
    decision: str
    completeness: float
    findings: List[str]


def monitor_feed(
    batch: FeedBatch,
    required_fields: Set[str],
    stale_after_minutes: int = 15,
    min_completeness: float = 0.95,
    anomaly_review_threshold: float = 0.10,
) -> FeedReport:
    findings = []
    completeness = batch.records_received / batch.records_expected if batch.records_expected else 0
    if completeness < min_completeness:
        findings.append("low_completeness")
    if batch.max_age_minutes > stale_after_minutes:
        findings.append("stale_feed")
    missing = sorted(required_fields - batch.fields)
    if missing:
        findings.append("missing_fields:" + ",".join(missing))
    if batch.duplicate_records:
        findings.append("duplicate_records")
    if batch.anomaly_rate >= anomaly_review_threshold:
        findings.append("anomaly_rate_high")

    blockers = {"low_completeness", "stale_feed"}
    if any(item.startswith("missing_fields:") for item in findings) or blockers & set(findings):
        decision = "block"
    elif findings:
        decision = "review"
    else:
        decision = "healthy"
    return FeedReport(batch.feed_name, decision, round(completeness, 4), findings or ["feed_within_policy"])
