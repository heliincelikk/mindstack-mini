# MindStack Mini

MindStack Mini is a simple web app where students write their own question and answer cards and test themselves in a few minutes.
The student first sees only the question, then opens the answer and chooses "I knew it" or "I didn't know".
At the end of the round, the app shows how many cards the student knew and the percentage.

![Screenshot](screenshot.png)

## How to install and run

1. Install Python 3 (https://www.python.org).
2. Download the project:
   ```
   git clone https://github.com/heliincelikk/mindstack-mini.git
   cd mindstack-mini
   ```
3. (Optional) Create a virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate        (Windows)
   source venv/bin/activate     (macOS / Linux)
   ```
4. Install Flask:
   ```
   pip install -r requirements.txt
   ```
5. Run the app:
   ```
   python app.py
   ```
6. Open http://127.0.0.1:5000 in your browser.

The database file `cards.db` is created automatically the first time the app runs.

## Team

- Helin Çelik: HTML, CSS, user interface and mobile design
- Alp Savaşan Şahin: Python, Flask, SQLite and app logic