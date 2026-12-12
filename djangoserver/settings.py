import os

# ...

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': os.path.join(BASE_DIR, 'db.sqlite3'),
    }
}

# Configuración para conectar con el microservicio de Songs
SONGS_SERVICE_URL = os.getenv('SONGS_SERVICE_URL', 'http://localhost:5000')
PICTURES_SERVICE_URL = os.getenv('PICTURES_SERVICE_URL', 'http://localhost:5001')