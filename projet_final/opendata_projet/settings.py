from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'django-opendata-maroc-2024-secret'

DEBUG = True

ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    'django.contrib.staticfiles',
    'opendata_maroc',
]

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
            ],
        },
    },
]

ROOT_URLCONF = 'opendata_projet.urls'

STATIC_URL = '/static/'

# ============================================
# ⚙️  METS TES INFOS SNOWFLAKE ICI
# ============================================
SNOWFLAKE_CONFIG = {
    'user':      'nahidtabit',        # ton username Snowflake
    'password':  'Nahidtabitismagi2019',  # ← change ceci
    'account':   'yertdno-rk83153',   # ton account ID
    'warehouse': 'COMPUTE_WH',
    'database':  'OPENDATA_MAROC',
    'schema':    'PUBLIC',
}
