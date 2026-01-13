uvicorn app.main:app --reload

python -m uvicorn app.main:app --reload

source backend/.venv/bin/activate



cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt