# Calculator CI/CD Demo

A tiny Python project used to practice a CI/CD pipeline with GitHub Actions.

## Project structure

```
.
├── src/
│   └── calculator.py       # add, subtract, multiply, divide, is_prime, factorial
├── tests/
│   └── test_calculator.py  # pytest test suite
├── .github/workflows/
│   └── ci.yml               # GitHub Actions pipeline
└── requirements.txt
```

## Run it locally

```bash
pip install -r requirements.txt
pytest --cov=src --cov-report=term-missing
```

## How the CI/CD pipeline works

`.github/workflows/ci.yml` defines a GitHub Actions workflow that:

1. Triggers on every `push` or `pull_request` to `main`.
2. Checks out the code and sets up Python (tested on 3.9 and 3.11).
3. Installs dependencies from `requirements.txt`.
4. Runs the pytest suite with coverage.

If any test fails, the pipeline fails and GitHub shows a red ❌ on the commit/PR —
this is the "CI" (Continuous Integration) part: every change is automatically verified.

## Try it yourself

1. Create a new empty repo on GitHub.
2. From this folder, run:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin <your-repo-url>
   git push -u origin main
   ```
3. Go to the "Actions" tab on GitHub and watch the pipeline run.
4. Try breaking a test (e.g. change `add` to return the wrong value), push again,
   and see the pipeline fail — then fix it and push again to see it pass.
