# Loan Default Risk Assessment API

> 🚧 Work in progress. A full README with architecture, API docs and screenshots is added as the project is built.

A backend service that stores loan applicants and applications, cleans and analyses historical loan data with Pandas, and uses a scikit-learn model to estimate each application's probability of default. It returns a risk level and a recommendation through a documented FastAPI REST API.

**Tech:** Python, FastAPI, Pydantic, Pandas, NumPy, scikit-learn, SQLAlchemy, SQLite, pytest, Docker

> This is a learning project. It is trained on the public [Credit Risk Dataset](https://www.kaggle.com/datasets/laotse/credit-risk-dataset) (CC0: Public Domain), which simulates credit bureau data. It is not a real lending system.

## Setup (so far)

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
python scripts/check_env.py
```
