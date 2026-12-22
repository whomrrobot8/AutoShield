import sqlite3
from pathlib import Path
from collections import Counter
from datetime import datetime, timedelta

DB_PATH = Path(__file__).resolve().parents[2] / "data" / "autoshield.db"

ALLOWED_CAN_IDS = {0x100, 0x200, 0x300, 0x400}

WINDOW_SECONDS = 5
MAX_MESSAGES_PER_ID = 8


def analyze_traffic():
    cutoff = (
        datetime.now() - timedelta(seconds=WINDOW_SECONDS)
    ).isoformat(timespec="milliseconds")

    with sqlite3.connect(DB_PATH) as connection:
        rows = connection.execute(
            """
            SELECT can_id, timestamp
            FROM can_messages
            WHERE timestamp >= ?
            """,
            (cutoff,)
        ).fetchall()

    if not rows:
        print("No recent CAN traffic available.")
        return

    alerts = []

    for can_id, timestamp in rows:
        if can_id not in ALLOWED_CAN_IDS:
            alerts.append(f"UNKNOWN CAN ID: 0x{can_id:03X}")

    frequencies = Counter(can_id for can_id, _ in rows)

    for can_id, count in frequencies.items():
        if count > MAX_MESSAGES_PER_ID:
            alerts.append(
                f"HIGH MESSAGE FREQUENCY: "
                f"CAN ID 0x{can_id:03X} "
                f"sent {count} times in {WINDOW_SECONDS} seconds"
            )

    print("\n========== AUTOSHIELD IDS ==========")
    print(f"Messages analyzed: {len(rows)}")

    if alerts:
        print("\nSECURITY ALERTS:")
        for alert in alerts:
            print(f"[ALERT] {alert}")
    else:
        print("\n[SAFE] No suspicious activity detected.")

    print("====================================")


if __name__ == "__main__":
    analyze_traffic()
