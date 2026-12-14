"""Coordinate exclusive Home Console device tests in the shared checkout."""

import argparse
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path
import sqlite3
from uuid import uuid4


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("status")
    acquire = commands.add_parser("acquire")
    acquire.add_argument("owner")
    release = commands.add_parser("release")
    release.add_argument("token")
    args = parser.parse_args()
    if args.action == "acquire" and not args.owner.strip():
        parser.error("Enter a test owner, such as Home history or Wear OS.")

    state_dir = Path(__file__).resolve().parents[1] / ".cache" / "phone-test"
    state_dir.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(state_dir / "lease.sqlite3")) as database, database:
        # Serialize reading and updating the single lease across processes.
        database.execute("BEGIN IMMEDIATE")
        database.execute("""
            CREATE TABLE IF NOT EXISTS lease (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                owner TEXT NOT NULL, started_at TEXT NOT NULL, token TEXT NOT NULL
            )
        """)
        lease = database.execute("SELECT owner, started_at, token FROM lease WHERE id = 1").fetchone()

        if args.action == "status":
            message = (f"Held by {lease[0]} since {lease[1]}." if lease else
                       "No recorded lease. Check the deployment record for an in-progress handoff.")
        elif args.action == "acquire":
            if lease:
                parser.exit(1, f"Phone test held by {lease[0]} since {lease[1]}.\n")
            token = uuid4().hex
            started_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
            database.execute("INSERT INTO lease VALUES (1, ?, ?, ?)", (args.owner, started_at, token))
            message = token
        else:
            if not lease or args.token != lease[2]:
                parser.exit(1, "There is no active lease with that token.\n")
            database.execute("DELETE FROM lease WHERE id = 1")
            message = f"Phone test released by {lease[0]}."

    print(message)


if __name__ == "__main__":
    main()
