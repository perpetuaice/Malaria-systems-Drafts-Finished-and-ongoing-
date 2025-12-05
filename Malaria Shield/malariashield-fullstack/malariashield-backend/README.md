MalariaShield Backend (Flask + SQLite)
=====================================
Requirements:
  - Python 3.8+
  - pip install -r requirements.txt

Quick start:
  cd malariashield-backend
  python -m venv venv
  # Activate venv:
  # Windows: venv\Scripts\activate
  # mac/linux: source venv/bin/activate
  pip install -r requirements.txt
  python init_db.py
  flask run

The API runs at http://127.0.0.1:5000 (default). Use 127.0.0.1 consistently in frontend config.
