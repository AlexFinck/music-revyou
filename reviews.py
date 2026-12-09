import db

REVIEW_CARD_SQL = """
    SELECT r.id, r.album_title, r.artist, r.rating, r.review,
           r.user_id, u.username,
           GROUP_CONCAT(DISTINCT CASE
               WHEN c.title = 'Genre' THEN c.value
           END) AS genres,
           GROUP_CONCAT(DISTINCT CASE
               WHEN c.title = 'Language' THEN c.value
           END) AS languages
    FROM reviews r
    JOIN users u ON u.id = r.user_id
    LEFT JOIN review_classes c ON c.review_id = r.id
        AND c.title IN ('Genre', 'Language')
"""


def _query_review_cards(sql, params=()):
    sql += " GROUP BY r.id ORDER BY r.id DESC"
    cards = []

    for row in db.query(sql, params):
        card = dict(row)
        excerpt = " ".join((card.pop("review") or "").split())

        if len(excerpt) > 120:
            words = excerpt[:120].rpartition(" ")[0]
            excerpt = (words or excerpt[:119]) + "…"

        card["excerpt"] = excerpt

        for category in ("genres", "languages"):
            values = card[category]
            card[category] = sorted(values.split(",")) if values else []

        cards.append(card)

    return cards


def get_all_classes():
    sql = "SELECT title, value FROM classes ORDER BY id"
    classes = {}

    for title, value in db.query(sql):
        classes.setdefault(title, []).append(value)

    return classes


def add_review(album_title, artist, release_year, rating, review,
               user_id, classes):
    connection = db.get_connection()

    try:
        with connection:
            sql = """INSERT INTO reviews
                     (album_title, artist, release_year, rating, review,
                      user_id)
                     VALUES (?, ?, ?, ?, ?, ?)"""
            cursor = connection.execute(
                sql, [album_title, artist, release_year, rating, review, user_id]
            )
            review_id = cursor.lastrowid

            sql = """INSERT INTO review_classes (review_id, title, value)
                     VALUES (?, ?, ?)"""
            connection.executemany(
                sql, [(review_id, title, value) for title, value in classes]
            )
    finally:
        connection.close()


def get_classes(review_id):
    sql = """SELECT title, value
             FROM review_classes
             WHERE review_id = ?
             ORDER BY title, value"""
    return db.query(sql, [review_id])


def get_reviews():
    return _query_review_cards(REVIEW_CARD_SQL)


def get_reviews_by_user(user_id):
    sql = REVIEW_CARD_SQL + " WHERE r.user_id = ?"
    return _query_review_cards(sql, [user_id])


def get_review(review_id):
    sql = """SELECT r.user_id, u.username, r.id, r.album_title,
                    r.artist, r.release_year, r.rating, r.review
             FROM reviews r
             JOIN users u ON u.id = r.user_id
             WHERE r.id = ?"""
    result = db.query(sql, [review_id])
    return result[0] if result else None


def update_review(review_id, album_title, artist, release_year, rating,
                  review, classes):
    connection = db.get_connection()

    try:
        with connection:
            sql = """UPDATE reviews
                     SET album_title = ?, artist = ?, release_year = ?,
                         rating = ?, review = ?
                     WHERE id = ?"""
            connection.execute(
                sql, [album_title, artist, release_year, rating, review,
                      review_id]
            )

            sql = "DELETE FROM review_classes WHERE review_id = ?"
            connection.execute(sql, [review_id])

            sql = """INSERT INTO review_classes (review_id, title, value)
                     VALUES (?, ?, ?)"""
            connection.executemany(
                sql, [(review_id, title, value) for title, value in classes]
            )
    finally:
        connection.close()


def remove_review(review_id, user_id):
    sql = "DELETE FROM reviews WHERE id = ? AND user_id = ?"
    db.execute(sql, [review_id, user_id])


def search_reviews(query, genres=(), languages=()):
    sql = REVIEW_CARD_SQL + " WHERE (r.album_title LIKE ? OR r.artist LIKE ?)"
    like = "%" + query + "%"
    params = [like, like]

    for title, values in (("Genre", genres), ("Language", languages)):
        if values:
            placeholders = ", ".join("?" for _ in values)
            sql += f"""
                AND EXISTS (
                    SELECT 1 FROM review_classes c
                    WHERE c.review_id = r.id AND c.title = ?
                      AND c.value IN ({placeholders})
                )"""
            params.append(title)
            params.extend(values)

    return _query_review_cards(sql, params)


def add_comment(review_id, user_id, body):
    sql = "INSERT INTO comments (review_id, user_id, body) VALUES (?, ?, ?)"
    db.execute(sql, [review_id, user_id, body])


def get_comments(review_id):
    sql = """SELECT comments.id, comments.body,
                    users.id AS user_id, users.username
             FROM comments
             JOIN users ON comments.user_id = users.id
             WHERE comments.review_id = ?
             ORDER BY comments.id DESC"""
    return db.query(sql, [review_id])


def get_comment(comment_id):
    sql = "SELECT id, review_id, user_id, body FROM comments WHERE id = ?"
    result = db.query(sql, [comment_id])
    return result[0] if result else None


def update_comment(comment_id, user_id, body):
    sql = "UPDATE comments SET body = ? WHERE id = ? AND user_id = ?"
    db.execute(sql, [body, comment_id, user_id])


def remove_comment(comment_id, user_id):
    sql = "DELETE FROM comments WHERE id = ? AND user_id = ?"
    db.execute(sql, [comment_id, user_id])
