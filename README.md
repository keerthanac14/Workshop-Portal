# Campus Event & Workshop Portal

A Django practical project for the Workshop Portal question.

## Features
- Workshop create, list/detail, update and delete (owner or staff permission)
- Validated workshop date and positive seat capacity
- Signup, login, logout and profile photo upload/update (JPG/JPEG/PNG/WEBP, max 2 MB)
- Workshop proposal submission
- Five-record pagination with safe invalid-page handling
- Django admin and responsive HTML/CSS templates

## Run on Windows (PowerShell)
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/

## Git
```bash
git init
git add .
git commit -m "Initial workshop portal"
```
Make further commits after models, CRUD, authentication and styling. Create a GitHub repository, then add its URL as `origin` and push.

## Deployment notes
Set `DEBUG=False`, a strong `DJANGO_SECRET_KEY`, and `ALLOWED_HOSTS` in the host environment. Configure a persistent production database and persistent media storage; local SQLite/media are intended for local practice. Collect static files with `python manage.py collectstatic`. Use a production WSGI server such as Gunicorn.

## Practical notes
- Create a normal account using Sign up.
- Normal users can edit/delete only workshops they created; staff users can manage all.
- A user can submit a workshop proposal after login.
