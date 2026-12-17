"""LAB-01 - Test de connexion Python -> SQL Server (pyodbc + ODBC Driver 18).

Les parametres sont lus dans le fichier .env (aucun secret dans le code).
En cas d'echec, le message d'erreur exact du pilote est affiche.
Usage : python Scripts/test_sqlserver.py
"""
import os
import sys

import pyodbc
from dotenv import load_dotenv

load_dotenv()

# Certificat auto-signe en lab : "yes" ; en production : "no".
trust = os.getenv("SQL_SERVER_TRUST_CERT", "yes").lower()

conn_str = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    f"SERVER={os.getenv('SQL_SERVER_HOST')},{os.getenv('SQL_SERVER_PORT', '1433')};"
    f"DATABASE={os.getenv('SQL_SERVER_DATABASE')};"
    f"UID={os.getenv('SQL_SERVER_USERNAME')};"
    f"PWD={os.getenv('SQL_SERVER_PASSWORD')};"
    "Encrypt=yes;"
    f"TrustServerCertificate={'yes' if trust == 'yes' else 'no'};"
    "Connection Timeout=30;"
)

try:
    with pyodbc.connect(conn_str) as conn:
        cur = conn.cursor()
        cur.execute("SELECT SUSER_SNAME(), DB_NAME(), @@VERSION")
        user, db, version = cur.fetchone()
        print("[SUCCESS] Connexion SQL Server réussie")
        print(f"Utilisateur : {user}")
        print(f"Base        : {db}")
        print(f"Version     : {version.splitlines()[0]}")
except pyodbc.Error as exc:
    print(f"[ERREUR] Connexion échouée : {exc}")
    sys.exit(1)
