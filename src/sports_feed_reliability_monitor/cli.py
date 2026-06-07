from .monitor import FeedBatch, monitor_feed


def main() -> int:
    batch = FeedBatch("mlb-games", 100, 100, 0, 2, 0.01, {"game_id", "player_id", "timestamp"})
    print(monitor_feed(batch, {"game_id", "player_id", "timestamp"}))
    return 0
