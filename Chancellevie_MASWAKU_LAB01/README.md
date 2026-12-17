# UPL Mining Data Platform – LAB-01 : Infrastructure Setup

Mise en place et validation de l'infrastructure de base de la plateforme de données
UPL Mining : Ubuntu Server 24.04, Python 3.12, Kedro, MinIO (Data Lake) et
SQL Server (base `UPL_DWH`) installé sur l'hôte Windows.

Le rapport complet est dans `Rapport_LAB01.pdf` et les preuves dans `Screenshots/`.

## Architecture

| Machine | Adresse | Rôle |
|---|---|---|
| VM Ubuntu Server 24.04 (`dwh-lab`) | 192.168.56.101 | Python, Kedro, MinIO (Docker) |
| Hôte Windows | 192.168.56.1 | SQL Server 2025, base `UPL_DWH` |

Les deux machines communiquent par le réseau privé hôte de VirtualBox
(192.168.56.0/24), qui remplit le rôle de VMnet8 dans une installation VMware.

## Prérequis

- Ubuntu Server 24.04 LTS, accès `sudo`
- Python 3.12 (fourni par Ubuntu 24.04 ; l'énoncé recommande 3.11, compatible aussi)
- Docker et Docker Compose v2
- Microsoft ODBC Driver 18 for SQL Server (`msodbcsql18`) et `unixodbc-dev`
- SQL Server avec authentification mixte, TCP/IP activé sur le port 1433 et
  une règle de pare-feu Windows entrante pour ce port

## Contenu du dépôt

```
.
├── Rapport_LAB01.pdf
├── Screenshots/            17 captures (01_ubuntu.png ... 14_test_python_sqlserver.png)
├── Scripts/
│   ├── test_minio.py       test de disponibilité des 3 buckets
│   ├── create_buckets.py   création des buckets (alternative au client mc)
│   └── test_sqlserver.py   test de connexion pyodbc vers UPL_DWH
├── SQL/
│   ├── 01_create_database_UPL_DWH.sql
│   ├── 02_create_login_upl_etl.sql
│   └── 03_verifications.sql
├── requirements.txt
├── .env.example            noms de variables, sans aucune valeur secrète
├── docker-compose.yml      MinIO
└── README.md
```

## Étapes d'exécution

### 1. Répertoire et environnement Python (Ubuntu)

```bash
mkdir -p ~/mining-data-platform && cd ~/mining-data-platform
python3 -m venv .venv_lab
source .venv_lab/bin/activate
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
python --version && kedro --version
```

### 2. Configuration

```bash
cp .env.example .env
nano .env        # compléter les identifiants, puis ENREGISTRER (Ctrl+O)
chmod 600 .env   # ne jamais publier ce fichier
```

### 3. MinIO

```bash
docker compose up -d
docker ps --filter name=upl-minio
python Scripts/create_buckets.py   # une seule fois
python Scripts/test_minio.py
```

Console : http://192.168.56.101:9001

### 4. SQL Server (Windows, dans SSMS)

Exécuter dans l'ordre `SQL/01_create_database_UPL_DWH.sql` puis
`SQL/02_create_login_upl_etl.sql` (saisir le mot de passe au moment de
l'exécution, sans l'enregistrer), et vérifier avec `SQL/03_verifications.sql`.

### 5. Connectivité et test Python (Ubuntu)

```bash
nc -zv 192.168.56.1 1433
python Scripts/test_sqlserver.py
```

Résultat obtenu : `[SUCCESS] Connexion SQL Server réussie`, utilisateur `upl_etl`, base `UPL_DWH`.

Si le test renvoie `HYT00 Login timeout expired` alors que `nc` réussit, vérifier que `.env` existe bien sur le disque (`ls -l .env`).

## Sécurité

- Le fichier `.env` réel est exclu par `.gitignore` ; seul `.env.example` est remis.
- Aucun mot de passe n'apparaît dans les scripts, le rapport ou les captures.
- `SQL_SERVER_TRUST_CERT=yes` n'est utilisé qu'en lab (certificat auto-signé).
  En production : `TrustServerCertificate=no` et certificat d'une autorité de confiance.
- Les ports 9000, 9001 et 1433 ne sont ouverts que sur le réseau privé du lab.
