import os

def safe_create_dir(path: str):
   
    os.makedirs(path, exist_ok=True)