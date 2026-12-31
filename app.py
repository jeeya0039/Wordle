import random
import uuid
from collections import Counter

import nltk
from flask import Flask, jsonify, request

nltk.download("words", quiet=True)
from nltk.corpus import words

app = Flask(__name__)

VALID = {w.lower() for w in words.words() if len(w) == 5 and w.isalpha()}
ANSWERS = """apple beach brain bread chair chest cloud dance dream earth
flame fruit glass grape green heart horse house light lemon money month
music night ocean paper party piano plant river smile snake space stone
sugar table tiger toast train water whale world""".split()
VALID.update(ANSWERS)

games = {}  # game id -> answer and attempts, kept on the server


def score(guess, answer):
    result = ["absent"] * 5
    left = Counter(a for g, a in zip(guess, answer) if g != a)
    for i, (g, a) in enumerate(zip(guess, answer)):
        if g == a:
            result[i] = "correct"
        elif left[g] > 0:
            result[i] = "present"
            left[g] -= 1
    return result


@app.get("/")
def home():
    return app.send_static_file("index.html")


@app.post("/new")
def new_game():
    game_id = uuid.uuid4().hex
    games[game_id] = {"answer": random.choice(ANSWERS), "attempts": 0}
    return jsonify(id=game_id)


@app.post("/guess")
def make_guess():
    data = request.get_json()
    game = games.get(data.get("id"))
    guess = str(data.get("guess", "")).lower()
    if game is None:
        return jsonify(error="Game over. Press New game."), 400
    if guess not in VALID:
        return jsonify(error="Not a valid 5-letter word"), 400

    game["attempts"] += 1
    answer = game["answer"]
    won = guess == answer
    over = won or game["attempts"] == 6
    if over:
        del games[data["id"]]
    return jsonify(result=score(guess, answer), won=won, over=over,
                   answer=answer if over else None)


if __name__ == "__main__":
    app.run(debug=True)
