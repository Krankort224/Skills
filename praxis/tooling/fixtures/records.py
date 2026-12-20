"""Small local API and CLI. Only the launching operator supplies the database and write policy."""
import argparse
import json
import sqlite3
import sys
from contextlib import closing
from pathlib import Path


class Rejected(Exception):
    """A stable domain error code, safe to show to the caller."""


def initialize(path: Path) -> None:
    # Exclusively create a new fixture. Never migrate a pre-existing database.
    with path.open("xb"):
        pass
    with closing(sqlite3.connect(path)) as db:
        db.execute("CREATE TABLE items (id INTEGER PRIMARY KEY, name TEXT UNIQUE, quantity INTEGER)")


def integer(value, low, high):
    if type(value) is not int or not low <= value <= high:
        raise Rejected("invalid_integer")


class Records:
    def __init__(self, path: Path, *, writable=False):
        self.writable = writable
        self.uri = path.resolve().as_uri() + ("?mode=rw" if writable else "?mode=ro")

    def _connect(self):
        db = sqlite3.connect(self.uri, uri=True, timeout=2)
        db.row_factory = sqlite3.Row
        return db

    def scan(self, after: int = 0, limit: int = 10) -> dict:
        integer(after, 0, 2**63 - 1)
        integer(limit, 1, 50)
        with closing(self._connect()) as db:
            rows = db.execute(
                "SELECT id, name, quantity FROM items WHERE id > ? ORDER BY id LIMIT ?",
                (after, limit + 1),
            ).fetchall()
        return {"items": [dict(r) for r in rows[:limit]],
                "next": rows[limit - 1]["id"] if len(rows) > limit else None}

    def put(self, name: str, quantity: int) -> dict:
        if not self.writable:
            raise Rejected("write_denied")
        if not isinstance(name, str) or not 1 <= len(name.strip()) <= 80:
            raise Rejected("invalid_name")
        integer(quantity, 0, 1_000_000)
        name = name.strip()
        with closing(self._connect()) as db, db:
            db.execute(
                "INSERT INTO items(name, quantity) VALUES (?, ?) "
                "ON CONFLICT(name) DO UPDATE SET quantity=excluded.quantity "
                "WHERE quantity <> excluded.quantity", (name, quantity),
            )
            return dict(db.execute("SELECT * FROM items WHERE name=?", (name,)).fetchone())


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("database", type=Path)
    parser.add_argument("--write", action="store_true", help="operator enables fixture writes")
    commands = parser.add_subparsers(required=True, dest="op")
    commands.add_parser("init")
    scan = commands.add_parser("scan", allow_abbrev=False)
    scan.add_argument("--after", type=int, default=0)
    scan.add_argument("--limit", type=int, default=10)
    put = commands.add_parser("put")
    put.add_argument("name")
    put.add_argument("quantity", type=int)
    args = parser.parse_args()
    api = Records(args.database, writable=args.write)
    try:
        if args.op == "init":
            if not args.write:
                raise Rejected("write_denied")
            initialize(args.database)
            result = {"created": True}
        elif args.op == "put":
            result = api.put(args.name, args.quantity)
        else:
            result = api.scan(args.after, args.limit)
    except (Rejected, OSError, sqlite3.Error) as exc:
        print(json.dumps({"error": str(exc) if isinstance(exc, Rejected) else "storage_error"}))
        return 1
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
