# Music RevYou

Music RevYou is a Flask web app for sharing and discovering album reviews. It stores accounts, reviews, and comments in SQLite.

## Features

- Create an account and log in.
- Post album reviews containing album and artist names, release year, a rating from 1 to 10, and optional written opinions.
- Edit or delete your own reviews.
- Classify albums using multiple genres and languages provided by the database.
- Browse reviews, search by album title or artist, and filter by genre and language.
- Review cards display ratings, selected genres and languages, and a short excerpt of the written review when available.
- View user profiles with their reviews, total review count, and average rating.
- Post comments on reviews and edit or delete your own comments.
- Use the application on both desktop and mobile devices.

## Run locally

Python 3.12 is recommended. Git and the `sqlite3` command-line tool are also required.

Run the following commands in a Linux or WSL terminal to install the application:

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

Open `http://127.0.0.1:5000` in your browser.

The two SQLite commands are only needed when initializing a fresh database. `schema.sql` creates the database tables, while `init.sql` populates the available genre and language options.

To start the application again, activate the virtual environment and run:

```bash
source venv/bin/activate
flask run
```

## Try it out

1. Register an account and log in. Create a review with a rating, written text, two genres, and one language. Verify that the review card displays the selected classifications and a text excerpt.
2. Open **My profile** and examine the review count and average rating. Change the review's rating and verify that the profile statistics update.
3. Create a second account after logging out. Use **Search reviews** to find the original review by album title or artist. Try filtering by its genre and language.
4. Open a search result and return using **Back to search results**. Verify that the filters are preserved. Reset them using **Clear search**.
5. Post a comment on the first user's review. Edit and delete your comment. Verify that you cannot edit or remove the other user's review through the interface.
6. Return to the first account and remove the test review.
7. Try submitting a review with an invalid release year or rating. Check that the application rejects invalid input and provides feedback.
8. Resize the browser window to a mobile width and verify that navigation, review cards and forms remain usable.
