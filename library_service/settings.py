from pathlib import Path
import os 
from dotenv import load_dotenv
from datetime import timedelta

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / '.env') #diabase to .env dipla sto manage.py


SECRET_KEY = os.getenv('SECRET_KEY')
DEBUG = os.getenv('DEBUG', 'False') == 'True'

ALLOWED_HOSTS = []


# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework' , #drf
    'library', #our app
    'drf_spectacular' , # swagger app
    'django_filters'
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'library_service.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'library_service.wsgi.application'


# Database
# https://docs.djangoproject.com/en/6.1/ref/settings/#databases

DATABASES = {
    'default': {  # the main database
        'ENGINE': 'django.db.backends.postgresql',  # use PostgreSQL instead of sqlite3
        'NAME': os.getenv('POSTGRES_DB'),  # database name, from .env
        'USER': os.getenv('POSTGRES_USER'),  # database user, from .env
        'PASSWORD': os.getenv('POSTGRES_PASSWORD'),  # database password, from .env
        'HOST': os.getenv('DB_HOST'),  # where it runs: localhost
        'PORT': os.getenv('DB_PORT'),  # 5434 = the Docker port on our PC
    }
}


# Password validation
# https://docs.djangoproject.com/en/6.1/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
# https://docs.djangoproject.com/en/6.1/topics/i18n/

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/6.1/howto/static-files/

STATIC_URL = 'static/' # the web address of css and images 
STATIC_ROOT = BASE_DIR / 'staticfiles' # the one foler where we collect them all 


# Email
# https://docs.djangoproject.com/en/6.1/topics/email/#topic-email-configuration

MAILERS = {
    'default': {
        'BACKEND': 'django.core.mail.backends.console.EmailBackend',
    },
}

REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES' : (
        'rest_framework_simplejwt.authentication.JWTAuthentication' ,
    ),
    'DEFAULT_PERMISSION_CLASSES': (
        'rest_framework.permissions.IsAuthenticated',
    ) ,
    'DEFAULT_SCHEMA_CLASS' : 'drf_spectacular.openapi.AutoSchema',
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE' : 5 ,
}

SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(days =1),
    'REFRESH_TOKEN_LIFETIME':timedelta(days=3),
}

SPECTACULAR_SETTINGS = {
    'TITLE': 'Library API',
    'DESCRIPTION' : ' API for library System' ,
    'VERSION' : '1.0.0' ,
    'SWAGGER_UI_SETTINGS': {  # extra options for the Swagger page
    'persistAuthorization': True,  # keep the token after a page refresh
},
}
# ------------------------------- Logging -------------------------------
# Writes log lines to the terminal AND to logs/app.log

LOGS_DIR = BASE_DIR / 'logs' #the logs folder inside the project
LOGS_DIR.mkdir(exist_ok=True) # create the folder if id does not exist( ignore if it does exist)

LOGGING = {
    'version' :1 ,# format version of this dict ; always 1
    'disable_existing_loggers': False , #keep django's own loggers working

    'formatters' : { #HOW a log line looks
        'simple' : { #a formatter we name simple
            'format': '[{asctime}] {levelname} {name} : {message}', #[time] LEVEL who : message
            'style': '{', #placeholders user {}  {like f-strings}
        },
    },

    'handlers': { #WHERE a log line goes ("deliver adresses")
        'console': { #handler 1 , name 'console}
            'class': 'logging.StreamHandler', #print to the terminal (the runserver window)
            'formatter': 'simple', #use the "simple look"
        },
        'file': { #handler 2, named file
            'class':'logging.FileHandler', # write into a file
            'filename': LOGS_DIR / 'app.log', #the file : logs/app/log(in .gitignore)
            'formatter': 'simple', #use the simple look
            'encoding': 'utf-8', #so greek text is saved correctly
        },
    },
    'loggers': { #who writes and from which level up (debug <info < warning < error < critical)}
        'library' : { # our app; also covers "library.views,"library.models"}
            'handlers' : ['console','file'], #send its lines to both the terminal and the file
            'level' : 'INFO' ,#keep info and above , ignore debug   
            },
        'django.request' : { #django own logger for request errors}
            'handlers': ['console','file'],  #also to the terminal and the file 
            'level': 'ERROR', # only errors (e.g. 500)
            },
        },
    }

        



