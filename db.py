import sqlite3


def get_connection():
    connection = sqlite3.connect("database.db")
    connection.execute("PRAGMA foreign_keys = ON")
    connection.row_factory = sqlite3.Row
    return connection


def execute(sql, params=()):
    connection = get_connection()
    try:
        connection.execute(sql, params)
        connection.commit()
    finally:
        connection.close()


def query(sql, params=()):
    connection = get_connection()
    try:
        return connection.execute(sql, params).fetchall()
    finally:
        connection.close()
