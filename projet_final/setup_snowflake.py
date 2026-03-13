"""
Lance ce fichier UNE SEULE FOIS pour charger les donnees dans Snowflake.
Commande : python setup_snowflake.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'opendata_projet.settings')

import django
django.setup()

from opendata_maroc.snowflake_utils import setup_database

print("Connexion a Snowflake...")
setup_database()
print("Tout est pret ! Lance maintenant : python manage.py runserver")
