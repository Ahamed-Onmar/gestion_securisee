import os

# Nom du projet
project_name = "secure_web_app"

# Structure des dossiers
directories = [
    f"{project_name}/config",
    f"{project_name}/apps/accounts/migrations",
    f"{project_name}/apps/tasks/migrations",
    f"{project_name}/middleware",
    f"{project_name}/templates",
    f"{project_name}/static/css",
    f"{project_name}/static/js",
    f"{project_name}/static/images",
    f"{project_name}/logs",
    f"{project_name}/certs",
    f"{project_name}/database"
]

# Fichiers à créer
files = [
    f"{project_name}/manage.py",
    f"{project_name}/requirements.txt",
    f"{project_name}/.env",
    f"{project_name}/.gitignore",

    f"{project_name}/config/__init__.py",
    f"{project_name}/config/settings.py",
    f"{project_name}/config/urls.py",
    f"{project_name}/config/asgi.py",
    f"{project_name}/config/wsgi.py",
    f"{project_name}/config/security.py",

    f"{project_name}/apps/accounts/__init__.py",
    f"{project_name}/apps/accounts/admin.py",
    f"{project_name}/apps/accounts/apps.py",
    f"{project_name}/apps/accounts/models.py",
    f"{project_name}/apps/accounts/views.py",
    f"{project_name}/apps/accounts/forms.py",
    f"{project_name}/apps/accounts/urls.py",
    f"{project_name}/apps/accounts/serializers.py",
    f"{project_name}/apps/accounts/permissions.py",
    f"{project_name}/apps/accounts/tests.py",
    f"{project_name}/apps/accounts/migrations/__init__.py",

    f"{project_name}/apps/tasks/__init__.py",
    f"{project_name}/apps/tasks/admin.py",
    f"{project_name}/apps/tasks/apps.py",
    f"{project_name}/apps/tasks/models.py",
    f"{project_name}/apps/tasks/views.py",
    f"{project_name}/apps/tasks/urls.py",
    f"{project_name}/apps/tasks/services.py",
    f"{project_name}/apps/tasks/tests.py",
    f"{project_name}/apps/tasks/migrations/__init__.py",

    f"{project_name}/middleware/__init__.py",
    f"{project_name}/middleware/security_middleware.py",

    f"{project_name}/templates/base.html",
    f"{project_name}/templates/login.html",
    f"{project_name}/templates/register.html",
    f"{project_name}/templates/dashboard.html",

    f"{project_name}/static/css/style.css",
    f"{project_name}/static/js/script.js",

    f"{project_name}/logs/security.log",

    f"{project_name}/certs/cert.pem",
    f"{project_name}/certs/key.pem",

    f"{project_name}/database/db.sqlite3"
]

# Création des dossiers
for directory in directories:
    os.makedirs(directory, exist_ok=True)

# Création des fichiers
for file in files:
    with open(file, "w") as f:
        pass

print("Structure du projet créée avec succès !")