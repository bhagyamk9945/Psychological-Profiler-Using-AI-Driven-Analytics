@echo off
echo Installing critical analysis libraries for Python 3.7...
call venv\Scripts\activate.bat

echo 1. Text Analysis libraries...
python -m pip install "spacy<=3.4.4" "nltk<=3.7" "transformers<=4.25.1" textblob "pydantic<2.0.0"
if %ERRORLEVEL% NEQ 0 echo Warning: some text libraries failed

echo 2. Downloading NLP models...
python -m textblob.download_corpora
python -m spacy download en_core_web_sm

echo 3. Audio/Image/Behavior...
python -m pip install "mediapipe<=0.9.0" "reportlab<=3.6.12" "onnxruntime<=1.14.1"
if %ERRORLEVEL% NEQ 0 echo Warning: some multimodal libraries failed

echo Done.
pause
