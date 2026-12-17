"""LAB-01 - Test de disponibilite des buckets MinIO (Data Lake UPL).

Lit les parametres dans le fichier .env (jamais de secret dans le code)
et verifie que les trois buckets requis existent et sont accessibles.
Usage : python Scripts/test_minio.py
"""
import os
import sys

import boto3
from botocore.client import Config
from botocore.exceptions import BotoCoreError, ClientError
from dotenv import load_dotenv

REQUIRED_BUCKETS = ["upl-bronze", "upl-silver", "upl-gold"]

load_dotenv()

endpoint = os.getenv("MINIO_ENDPOINT", "http://localhost:9000")
print(f"Endpoint MinIO : {endpoint}")

try:
    s3 = boto3.client(
        "s3",
        endpoint_url=endpoint,
        aws_access_key_id=os.getenv("MINIO_ACCESS_KEY"),
        aws_secret_access_key=os.getenv("MINIO_SECRET_KEY"),
        config=Config(signature_version="s3v4"),
        region_name="us-east-1",
    )
    existing = sorted(b["Name"] for b in s3.list_buckets()["Buckets"])
except (BotoCoreError, ClientError) as exc:
    print(f"[ECHEC] Connexion a MinIO impossible : {exc}")
    sys.exit(1)

print(f"Buckets presents : {existing}")
missing = []
for name in REQUIRED_BUCKETS:
    try:
        s3.head_bucket(Bucket=name)
        print(f"[OK]      {name} disponible")
    except ClientError as exc:
        missing.append(name)
        print(f"[ABSENT]  {name} ({exc.response['Error'].get('Code')})")

if missing:
    print(f"\nResultat : ECHEC - buckets manquants : {missing}")
    sys.exit(1)
print("\nResultat : SUCCES - les 3 buckets requis sont disponibles")
