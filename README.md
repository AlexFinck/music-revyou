# Music RevYou

Music RevYou is a Flask web app for sharing and discovering album reviews. It stores accounts, reviews, and comments in SQLite.

## Features

- Create an account and log in.
- Post album reviews with the album title, artist, release year, a rating from 1 to 10, and optional review text.
- Edit or delete your own reviews.
- Select one or more genres and languages for a review. The available choices are stored in the database.
- Browse reviews and search by album title or artist. Filter results by genre and language.
- Review cards show the rating, selected genres, and a short excerpt when there is a written review.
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

1. Create an account and log in. Post an album review with a rating, some review text, two genres, and one language. Check that the review card shows its genres and an excerpt.
2. Open **My profile** and check the review count and average rating. Edit the review's rating and confirm that the profile reflects the change.
3. Log out, create a second account, and log in. In **Search reviews**, find the first account's review by album title or artist. Try searching again using one of its genres and its language.
4. Open the review and use **Back to search results**. Check that the selected filters are still applied, then use **Clear search** to reset the form.
5. Open the first account's review again and post a comment. Edit and remove your comment. The review's **Edit** and **Remove** links should be absent while using the second account.
6. Log back in as the first account and remove the test review.
