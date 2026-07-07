call venv\Scripts\activate.bat
python fix_registration.py > fix_log.txt 2>&1
type fix_log.txt
