# Add a New Assessment Feature to an Online Course App

This Django project implements courses, lessons, exam questions and choices,
submissions, Django admin configuration, and exam result pages.

## Run locally

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open `http://127.0.0.1:8000/course/1/` for a course and
`http://127.0.0.1:8000/admin/` for the Django admin site.
