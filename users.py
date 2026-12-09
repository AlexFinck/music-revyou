from werkzeug.security import check_password_hash, generate_password_hash

import db


def create_user(username, password):
    password_hash = generate_password_hash(password)
    sql = "INSERT INTO users (username, password_hash) VALUES (?, ?)"
    db.execute(sql, [username, password_hash])


def check_login(username, password):
    sql = "SELECT id, password_hash FROM users WHERE username = ?"
    result = db.query(sql, [username])
    if not result:
        return None
    user = result[0]
    if check_password_hash(user["password_hash"], password):
        return user["id"]

    return None


def get_user_by_id(user_id):
    sql = """SELECT u.id, u.username,
                    COUNT(r.id) AS review_count,
                    AVG(r.rating) AS average_rating
             FROM users u
             LEFT JOIN reviews r ON r.user_id = u.id
             WHERE u.id = ?
             GROUP BY u.id, u.username"""
    result = db.query(sql, [user_id])
    return result[0] if result else None
