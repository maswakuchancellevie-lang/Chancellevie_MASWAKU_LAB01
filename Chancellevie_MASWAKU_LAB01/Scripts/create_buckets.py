"""LAB-01 - Creation des buckets du Data Lake (alternative au client mc).

Utilise boto3 car le telechargement du client mc a echoue (HTTP 410).
Idempotent : un bucket deja present n'est pas recree.
Usage : python Scripts/create_buckets.py
"""
import os

import boto3
from botocore.client import Config
from botocore.exceptions import ClientError
from dotenv import load_dotenv

BUCKETS = ["upl-bronze", "upl-silver", "upl-gold"]

load_dotenv()

s3 = boto3.client(
    "s3",
    endpoint_url=os.getenv("MINIO_ENDPOINT", "http://localhost:9000"),
    aws_access_key_id=os.getenv("MINIO_ACCESS_KEY"),
    aws_secret_access_key=os.getenv("MINIO_SECRET_KEY"),
    config=Config(signature_version="s3v4"),
    region_name="us-east-1",
)

existing = {b["Name"] for b in s3.list_buckets()["Buckets"]}
for name in BUCKETS:
    if name in existing:
        print(f"[EXISTE] {name}")
        continue
    try:
        s3.create_bucket(Bucket=name)
        print(f"[CREE]   {name}")
    except ClientError as exc:
        print(f"[ECHEC]  {name} : {exc}")
