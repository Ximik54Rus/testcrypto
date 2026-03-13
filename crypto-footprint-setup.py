import os
from pathlib import Path

def create_project():
    project_dir = Path("crypto-footprint")
    project_dir.mkdir(exist_ok=True)
    
    files = {
        "requirements.txt": """fastapi==0.115.0\nuvicorn[standard]==0.31.0\n...""",
        "main.py": """from fastapi import FastAPI...""",
        # Все остальные файлы
    }
    
    for filename, content in files.items():
        (project_dir / filename).write_text(content)
    
    print("✅ Все файлы созданы! pip install -r requirements.txt")

if __name__ == "__main__":
    create_project()
