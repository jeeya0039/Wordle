# Wordle Web Game
 
A client-server implementation of Wordle. A Flask backend manages game state and scores guesses; a dependency-free HTML, CSS and JavaScript frontend renders the board and keyboard.
 
## Screenshots
 


<div align="center">
<table>
  <tr>
    <th>Gameplay</th>
    <th>Win state</th>
  </tr>
  <tr>
    <td><img src="https://github.com/user-attachments/assets/037b3dbf-67e8-46d8-bb14-f8d8da7b50be" alt="Gameplay" width="300"></td>
    <td><img src="https://github.com/user-attachments/assets/ee99b8ec-9cf3-464a-95ea-357c6a11c047" alt="Win state" width="300"></td>
  </tr>
</table>
</div>
 
## Architecture
 
```text
Browser (static/index.html)  <-- JSON over HTTP -->  Flask (app.py)
```
 
- The server stores each game's answer and attempt count in an in-memory dictionary keyed by a UUID.
- The client receives the answer only when the game ends.
- Guesses are validated against the five-letter words in the NLTK `words` corpus. Answers come from a curated list in `app.py`.
 
## API
 
| Method | Route | Request | Response |
|---|---|---|---|
| GET | `/` | none | Game page |
| POST | `/new` | none | `{ "id": "..." }` |
| POST | `/guess` | `{ "id": "...", "guess": "crane" }` | `{ "result": [...], "won": false, "over": false, "answer": null }` |
 
Each `result` entry is `correct`, `present` or `absent`. Invalid words and unknown game IDs return HTTP 400 with an `error` message, and do not consume an attempt.
 
## Scoring Algorithm
 
1. Mark exact position matches as `correct`.
2. Count the unmatched letters of the answer using `collections.Counter`.
3. Scan the guess left to right, marking a letter `present` while its count is above zero.
 
This handles repeated letters correctly in O(n) time.
 
## Setup
 
```bash
git clone https://github.com/jeeya0039/wordle-web.git
cd wordle-web
pip install -r requirements.txt
python app.py
```
 
Open http://127.0.0.1:5000. The first run needs internet access to download the NLTK corpus.
 


 
