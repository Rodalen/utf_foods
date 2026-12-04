init:
	pip install -r requirements.txt
	python manage.py makemigrations
	python manage.py migrate
	python manage.py populate

superuser:
	python manage.py createsuperuser

run:
	python manage.py runserver

populate:
	python manage.py populate

tests:
	python manage.py test