# Brewlog

Brewlog is Kopi Labs' internal microblog. Everyone at Kopi Labs uses it to post short updates, follow teammates, and tag posts so they're easy to find later.

Brewlog started as a fork of [Microblog](https://github.com/miguelgrinberg/microblog) by Miguel Grinberg (MIT licence), the example app from the Flask Mega-Tutorial. The original history is kept in this repository, so `git log` goes all the way back to the first chapter of the tutorial. Everything after that is Kopi Labs.

## Tech stack

- Python and Flask
- SQLite through SQLAlchemy, with Alembic migrations (`migrations/`)
- Jinja templates and Bootstrap (`app/templates/`)
- Optional: Redis for background jobs, Elasticsearch for search. Brewlog runs without them.

## Who to ask

Questions about the codebase go to the Platform team lead, Priya Nair.

## Getting started

### In GitHub Codespaces (recommended)

1. On the repository page, click **Code**, then **Codespaces**, then **Create codespace on main**.
2. Wait for setup to finish. It installs the requirements and creates the database for you.
3. In the terminal, run `flask run` and open the forwarded port 5000.

### On your own machine

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
flask db upgrade
flask run
```

Then open http://localhost:5000 and register an account.

## Running the tests

```bash
python -m unittest tests
```
