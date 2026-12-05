import sqlite3

from flask import g


def get_connection():
    connection = sqlite3.connect("database.db")
    connection.execute("PRAGMA foreign_keys = ON")
    connection.row_factory = sqlite3.Row
    return connection


def execute(sql, params=()):
    connection = get_connection()
    try:
        cursor = connection.execute(sql, params)
        connection.commit()
        g.last_insert_id = cursor.lastrowid
    finally:
        connection.close()


def last_insert_id():
    return g.last_insert_id


def query(sql, params=()):
    connection = get_connection()
    try:
        return connection.execute(sql, params).fetchall()
    finally:
        connection.close()