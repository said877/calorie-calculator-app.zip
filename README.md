# Calorie Calculator Web App (Flask + Railway)

A simple web app that estimates daily calorie needs using the Mifflin–St Jeor formula.
Built with Python (Flask) and ready to deploy on Railway.

## Features
- Calculate BMR (Mifflin–St Jeor) and TDEE using activity multipliers
- Supports metric and imperial inputs
- Goal targeting (Maintain / Lose / Gain) with adjustable rate
- Clean, responsive UI
- Ready for Railway: `Procfile`, `requirements.txt`, and gunicorn entrypoint

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
# visit http://127.0.0.1:5000
```

## Deploy to Railway
1. Push this folder to a **new GitHub repository**.
2. Go to Railway → **New Project** → **Deploy from GitHub** → select your repo.
3. Railway will auto-detect `Procfile` and install `requirements.txt`.
4. Once deployed, open your app URL from the Railway dashboard.

> If Railway asks for a start command, set it to:  
> `gunicorn app:app --bind 0.0.0.0:$PORT`

## Environment
- Python 3.11+ recommended.

## Formulas
**Mifflin–St Jeor BMR**  
- Male: `BMR = 10*kg + 6.25*cm - 5*age + 5`  
- Female: `BMR = 10*kg + 6.25*cm - 5*age - 161`

**Activity multipliers (TDEE)**  
- Sedentary: 1.2  
- Light: 1.375  
- Moderate: 1.55  
- Very Active: 1.725  
- Athlete: 1.9

**Goal adjustment**  
- Lose: subtract 250–750 kcal/day (defaults to 500)  
- Gain: add 250–500 kcal/day (defaults to 300)

## License
MIT
