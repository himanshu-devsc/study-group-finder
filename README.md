cat > README.md << 'EOF'
# Study Group Finder

A small web API to create and list study groups.

**Built with:** Python, FastAPI, SQLModel, SQLite, pytest

## Run it (Windows, Git Bash)

    python -m venv .venv
    source .venv/Scripts/activate
    pip install -r requirements.txt
    python -m uvicorn main:app

Then open http://127.0.0.1:8000/docs

## Tests

    python -m pytest

## Planned

- Join groups and login
- React frontend
- Docker and GitHub Actions
EOF
