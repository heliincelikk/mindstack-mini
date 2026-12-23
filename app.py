# MindStack Mini - a simple flashcard web app
# Flask shows the pages, SQLite keeps the cards.

import sqlite3
from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "mindstack-mini-dev-key"  # needed for session (study round state)

DATABASE = "cards.db"


def get_db():
    """Open a connection to the SQLite database."""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row  # lets us use card["question"]
    return conn


def init_db():
    """Create the cards table from schema.sql if it does not exist yet."""
    conn = get_db()
    with open("schema.sql") as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()


def get_all_cards():
    """Return all cards from the database."""
    conn = get_db()
    cards = conn.execute("SELECT * FROM cards ORDER BY id").fetchall()
    conn.close()
    return cards


@app.route("/", methods=["GET", "POST"])
def add_card():
    """Feature 1: add a card (question + answer)."""
    warning = None
    if request.method == "POST":
        question = request.form["question"].strip()
        answer = request.form["answer"].strip()

        # Empty field check: the card is not saved
        if question == "" or answer == "":
            warning = "Please fill in both the question and the answer."
        else:
            conn = get_db()
            conn.execute("INSERT INTO cards (question, answer) VALUES (?, ?)",
                         (question, answer))
            conn.commit()
            conn.close()
            return redirect(url_for("add_card"))

    cards = get_all_cards()
    return render_template("add.html", cards=cards, warning=warning)


@app.route("/start")
def start_round():
    """Start a new study round from the first card."""
    session["index"] = 0
    session["known"] = 0
    return redirect(url_for("study"))


@app.route("/study")
def study():
    """Feature 2: show the question first, then the answer."""
    cards = get_all_cards()
    if len(cards) == 0:
        return redirect(url_for("add_card"))

    index = session.get("index", 0)
    if index >= len(cards):
        return redirect(url_for("result"))

    show_answer = request.args.get("show") == "1"
    return render_template("study.html", card=cards[index],
                           number=index + 1, total=len(cards),
                           show_answer=show_answer)


@app.route("/rate", methods=["POST"])
def rate():
    """Feature 3: the student chooses 'I knew it' or 'I didn't know'."""
    # Round is already over: do not count new answers
    if session.get("index", 0) >= len(get_all_cards()):
        return redirect(url_for("result"))

    if request.form["choice"] == "knew":
        session["known"] = session.get("known", 0) + 1
    session["index"] = session.get("index", 0) + 1
    return redirect(url_for("study"))


@app.route("/result")
def result():
    """Feature 4: show the number of known cards and the percentage."""
    total = len(get_all_cards())
    known = session.get("known", 0)
    percent = round(known * 100 / total) if total > 0 else 0
    return render_template("result.html", known=known, total=total, percent=percent)


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
