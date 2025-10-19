@echo off
if not exist .venv (
  py -m venv .venv
)
call .venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
if not exist artifacts mkdir artifacts
if not exist dwh mkdir dwh
if not exist logs mkdir logs
python -m bet_ai.scripts.init_db
python -m bet_ai.scripts.init_channels
python -m bet_ai.scripts.load_sample_data
start cmd /c "python -m bet_ai.jobs.scheduler"
start cmd /c "streamlit run bet_ai/web/app.py --server.port %WEB_PORT% --server.headless true"
