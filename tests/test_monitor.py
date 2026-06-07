from sports_feed_reliability_monitor import FeedBatch, monitor_feed


def test_healthy_feed_passes():
    batch = FeedBatch("mlb-games", 100, 100, 0, 2, 0.01, {"game_id", "player_id", "timestamp"})
    assert monitor_feed(batch, {"game_id", "player_id", "timestamp"}).decision == "healthy"


def test_blocks_stale_or_missing_schema_feed():
    batch = FeedBatch("mlb-games", 90, 100, 0, 30, 0.01, {"game_id"})
    report = monitor_feed(batch, {"game_id", "player_id", "timestamp"})
    assert report.decision == "block"
    assert "stale_feed" in report.findings
    assert "missing_fields:player_id,timestamp" in report.findings


def test_routes_duplicates_and_anomalies_to_review():
    batch = FeedBatch("mlb-games", 100, 100, 5, 2, 0.15, {"game_id", "player_id", "timestamp"})
    report = monitor_feed(batch, {"game_id", "player_id", "timestamp"})
    assert report.decision == "review"
    assert "duplicate_records" in report.findings
    assert "anomaly_rate_high" in report.findings
