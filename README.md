# Music RevYou

Music RevYou is a Flask web app for sharing and discovering album reviews. It stores accounts, reviews, and comments in SQLite.

## Features

- Create an account and sign in.
- Post album reviews with the album title, artist, release year, a rating from 1 to 10, and optional review text.
- Edit or delete your own reviews.
- Select one or more genres and languages for a review. The available choices are stored in the database.
- Browse reviews and search by album title or artist.
- View user profiles with their reviews, total review count, and average rating.
- Comment on your own reviews and other users’ reviews. Edit or delete your own comments.

## Run locally

Python 3.12 is recommended. You’ll also need Git and the `sqlite3` command-line tool.

From a terminal on Linux or WSL, run these commands to set up a fresh copy:

```bash
git clone https://github.com/AlexFinck/music-revyou.git
cd music-revyou
python3 -m venv venv
source venv/bin/activate
python -m pip install Flask
sqlite3 database.db < schema.sql
sqlite3 database.db < init.sql
flask run
```

Open `http://127.0.0.1:5000` in your browser. Run the two SQLite commands once when setting up a fresh database. `schema.sql` creates the tables, and `init.sql` adds the genre and language options. On later runs, activate the virtual environment and run `flask run`.

## Try it out

1. Create an account and sign in. Post an album review with a rating and select multiple genres or languages.
2. Open **My profile** to see your review, total review count, and average rating.
3. Sign out, create a second account, and sign in. Use **Search reviews** to find the first account’s review by album title or artist.
4. Open that review and post a comment. Check that the comment appears with the second account’s username. Try editing and deleting the comment.
5. Check that the second account can read and comment on the review, while the review’s **Edit** and **Remove** links are available only to its author.
