import os
import shutil

base_dir = r"d:\personal\agency-agents\backend"

# Define new directories
new_dirs = [
    "api",
    "api/endpoints",
    "api/routes",
    "application",
    "application/services",
    "application/tasks",
    "domain",
    "domain/models",
    "infrastructure",
    "infrastructure/db",
    "infrastructure/repositories",
    "infrastructure/celery",
    "schema",
    "common",
    "utils"
]

# Create new directories
for d in new_dirs:
    os.makedirs(os.path.join(base_dir, d), exist_ok=True)
    # create __init__.py in each to make them packages
    init_file = os.path.join(base_dir, d, "__init__.py")
    if not os.path.exists(init_file):
        with open(init_file, "w") as f:
            pass

# Mapping of old path -> new path (relative to base_dir)
# Using dict for moves
moves = {
    "app/main.py": "api/main.py",
    "app/api/endpoints": "api/endpoints",
    "app/api/routes": "api/routes",
    "app/api/dependencies.py": "api/dependencies.py",
    "app/services": "application/services",
    "app/tasks": "application/tasks",
    "app/models": "domain/models",
    "app/schemas": "schema",
    "app/db": "infrastructure/db",
    "app/crud": "infrastructure/repositories",
    "app/core/celery_app.py": "infrastructure/celery/app.py",
    "app/core/config.py": "common/config.py",
}

for old, new in moves.items():
    old_path = os.path.join(base_dir, old)
    new_path = os.path.join(base_dir, new)
    if os.path.exists(old_path):
        if os.path.isdir(old_path) and os.path.exists(new_path):
            # Move contents if directory
            for item in os.listdir(old_path):
                src = os.path.join(old_path, item)
                dst = os.path.join(new_path, item)
                if os.path.exists(dst):
                    os.remove(dst)
                shutil.move(src, new_path)
        else:
            if os.path.exists(new_path):
                if os.path.isdir(new_path):
                    shutil.rmtree(new_path)
                else:
                    os.remove(new_path)
            shutil.move(old_path, new_path)

# Delete leftover app directories
app_dir = os.path.join(base_dir, "app")
if os.path.exists(app_dir):
    shutil.rmtree(app_dir)

# Now rewrite imports
import_replacements = {
    "from app.api.routes": "from api.routes",
    "from app.api.endpoints": "from api.endpoints",
    "from app.api.dependencies": "from api.dependencies",
    "from app.api": "from api",
    
    "from app.services": "from application.services",
    "from app.tasks": "from application.tasks",
    
    "from app.models": "from domain.models",
    
    "from app.schemas": "from schema",
    
    "from app.db": "from infrastructure.db",
    "from app.crud": "from infrastructure.repositories",
    "import app.crud": "import infrastructure.repositories as crud",
    
    "from app.core.celery_app": "from infrastructure.celery.app",
    "from app.core.config": "from common.config",
    "from app.core": "from common",
    
    "app.main": "api.main",
}

def replace_in_file(filepath):
    if not filepath.endswith(".py"):
        return
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
        
    original = content
    for old_imp, new_imp in import_replacements.items():
        content = content.replace(old_imp, new_imp)
        
    if original != content:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)

# Traverse all files in the new directories and update
for d in new_dirs:
    dir_path = os.path.join(base_dir, d)
    for root, _, files in os.walk(dir_path):
        for file in files:
            replace_in_file(os.path.join(root, file))
            
# Update init_db.py and tests/test_rag.py
for f in ["init_db.py", "tests/test_rag.py"]:
    f_path = os.path.join(base_dir, f)
    if os.path.exists(f_path):
        replace_in_file(f_path)

print("Refactoring completed.")
