#!/usr/bin/env python3
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / 'database' / 'school.db'
SCHEMA_PATH = BASE_DIR / 'database' / 'schema.sql'
SEED_PATH = BASE_DIR / 'database' / 'seed.sql'


def run_sql_file(connection: sqlite3.Connection, path: Path) -> None:
    with path.open('r', encoding='utf-8') as file:
        sql = file.read()
    connection.executescript(sql)


def initialize_database() -> None:
    print(f'Initializing database at {DB_PATH}')
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    if DB_PATH.exists():
        DB_PATH.unlink()

    with sqlite3.connect(DB_PATH) as conn:
        conn.execute('PRAGMA foreign_keys = ON;')
        run_sql_file(conn, SCHEMA_PATH)
        run_sql_file(conn, SEED_PATH)

    print('Database successfully created.')
    print('Path:', DB_PATH)


if __name__ == '__main__':
    initialize_database()
