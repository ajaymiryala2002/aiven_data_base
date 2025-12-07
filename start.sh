python manage.py collectstatic --noinput
python manage.py migrate --noinput
gunicorn jango_aiven_database.wsgi:application --bind 0.0.0.0:$PORT
