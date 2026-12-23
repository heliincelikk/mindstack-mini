# MindStack Mini - Project Report

Team: Alp Savaşan Şahin, Helin Çelik

## 1. Introduction

Many students study by reading their notes again and again. When the answer is next to the question, it is easy to feel "I know this". In an exam, however, the answer is not there, and the student has to remember it alone.

MindStack Mini is a simple web app for short reviews. Students write their own question and answer cards. During a study round, the app shows only the question first, so the student has to think before seeing the answer. After the answer is shown, the student rates themselves with "I knew it" or "I didn't know". At the end of the round, the app shows the number of known cards and the percentage.

Target users are students who study words and definitions and have only a few minutes between classes.

## 2. Related work

| | Anki | Quizlet | Paper cards |
|---|---|---|---|
| Strong point | Plans the next review day from the student's answer. Free on computers. | Has ready-made card sets and different study modes. | Need no setup. Everyone knows how to use them. |
| Problem for a short round | Decks, note types and four answer buttons can be too much for a beginner. | An account is needed to make a set. Learn and Test are limited on free accounts. | The student must sort and count the cards to see the result. |

Sources: docs.ankiweb.net, apps.ankiweb.net, help.quizlet.com (checked in December 2026).

These tools are good, but they are made for different needs. MindStack Mini does not try to replace them. Its focus is one short round with very few steps: two fields to add a card, two choices to rate yourself, and no account.

## 3. Requirements and scope

### Must have (first version)

1. **Add cards:** the student writes a question and an answer and saves them. If a field is empty, the card is not saved and a warning is shown.
2. **Show the answer:** during the round, the answer is hidden until the student presses "Show answer".
3. **Rate yourself:** the student chooses "I knew it" or "I didn't know".
4. **See the result:** at the end of the round, the app shows the number of known cards and the percentage.

### If we have time

- A new round with only the cards the student did not know.

### Not in this version

- User accounts
- Review schedule
- Ready-made card sets

The first version is for one user. Everyone who opens the same site sees the same cards.

## 4. Design

### Technologies

- **HTML / CSS:** pages and forms in the browser.
- **Python / Flask:** receives the form, checks it and controls the study round.
- **SQLite:** stores the cards in one file (`cards.db`). No separate database server is needed.

No JavaScript is used. Flask sends a new page at each step.

### What happens when we press "Save"?

User writes the question and answer → HTML form sends the data to the server → Flask checks that both fields are filled in → SQLite saves the card as a new row.

### Database

One table: `cards`

| Column | Type | Description |
|---|---|---|
| id | INTEGER (primary key) | Card number |
| question | TEXT | The question or word |
| answer | TEXT | The answer or definition |

Example row: `1 | borrow | take and return`

### Pages

| Page | URL | Purpose |
|---|---|---|
| Add card | `/` | Form with two fields and a "Save" button, plus the list of cards |
| Start round | `/start` | Resets the round and goes to the first card |
| Study | `/study` | Shows the question; with "Show answer" also shows the answer and the two choices |
| Rate | `/rate` | Saves the choice and moves to the next card |
| Result | `/result` | Shows known cards and the percentage |

The current card number and the number of known cards are kept in the Flask session during a round.
