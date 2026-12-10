# RoomBook (CSC 550, Spring 2027)

Your copy of the course project: a small system for reserving library study rooms. You build it on your own, over Sprint 0 and four sprints. The full specification is on Canvas (Project module › Project Spec), released one sprint at a time.

## What's here

| Path | What it is | Do you change it? |
|---|---|---|
| `roombook/service.py` | The rules of the system. Every function you build lives here | **Yes, this is your work** |
| `roombook/store.py` | The SQLite database and its tables | Rarely |
| `roombook/errors.py` | The four errors the service raises | No |
| `roombook/app.py` | A small web front end (Flask) | Sprint 3 (security) |
| `tests/` | Your tests. Three starter tests pass already | **Yes, every sprint** |
| `docs/` | Your work log, estimates, reasoning notes, design notes and AI disclosures | **Yes, every sprint** |
| `Dockerfile` | How to build a container for the app | Read in Sprint 0; write your own in Session 24 |
| `.github/workflows/ci.yml` | Runs your tests on every push | Read in Sprint 0; write your own in Session 24 |

## Getting started (Sprint 0)

The Getting Set Up page on Canvas walks through installing Git, Python and Docker. Then:

1. **Make your own private copy.** On this page, click **Use this template › Create a new repository**. Owner: you. Name: `roombook`. Choose **Private**.
2. **Give the instructor access.** In your new repository: **Settings › Collaborators › Add people** › `jsmith0475`.
3. Clone your copy and run the tests:

```bash
git clone <your repository URL>
cd roombook
python -m venv .venv
source .venv/bin/activate          # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m pytest
```

You should see `3 passed`.

**No laptop, or can't install Docker?** Open your copy in a Codespace (**Code › Codespaces › Create codespace on main**). It uses the course container in `.devcontainer/`, with Python, Git and Docker ready. On a laptop with Docker and VS Code, **Reopen in Container** gives you the same setup. If you don't, read the failure message first, then check the troubleshooting section on the Getting Set Up page.

## Running the app

```bash
export ROOMBOOK_SECRET_KEY=dev-secret      # Windows PowerShell: $env:ROOMBOOK_SECRET_KEY="dev-secret"
flask --app roombook.app run --port 8000
```

Open http://localhost:8000/health. In Docker:

```bash
docker build -t roombook .
docker run -p 8000:8000 -e ROOMBOOK_SECRET_KEY=dev-secret roombook
```

We use port 8000, not 5000, because macOS uses 5000 for AirPlay.

## How each sprint is turned in

1. Work on a branch, and merge to `main` through pull requests.
2. Make sure CI is green on `main`. A red build can't earn full marks.
3. Tag the commit you're turning in, and push the tag:
   ```bash
   git tag sprint-1
   git push origin sprint-1
   ```
4. Submit the repository link on Canvas.

At the live review, the instructor's hidden tests run against your tag. They check the contract in the spec exactly: function names, rules and errors.

## Using AI in this project

AI is allowed and must be disclosed: add a line to `docs/ai-disclosure.md` for each sprint. Before the midterm: do it first, then use AI, then compare. After the midterm: predict, delegate, compare. Be ready to explain any change you submit.
