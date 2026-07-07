call venv\Scripts\activate.bat
python create_admin.py > admin_setup.log 2>&1
type admin_setup.log
