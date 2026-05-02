 (Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned) ; (& d:\project\EduShild\.venv\Scripts\Activate.ps1)
python train_models.py 
 python -m streamlit run app.py