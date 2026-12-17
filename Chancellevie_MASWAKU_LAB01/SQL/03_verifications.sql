-- LAB-01 - Requetes de verification (captures 11 et 12)

-- Capture 11 : base UPL_DWH creee et en ligne
SELECT name, state_desc, recovery_model_desc, create_date
FROM sys.databases
WHERE name = N'UPL_DWH';

-- Capture 12 : login upl_etl configure (aucun mot de passe affiche)
SELECT name, type_desc, is_disabled, default_database_name, create_date
FROM sys.server_principals
WHERE name = N'upl_etl';

USE UPL_DWH;
SELECT u.name AS utilisateur, r.name AS role_base
FROM sys.database_role_members AS m
JOIN sys.database_principals AS r ON r.principal_id = m.role_principal_id
JOIN sys.database_principals AS u ON u.principal_id = m.member_principal_id
WHERE u.name = N'upl_etl';

-- Capture 10 (complement) : port TCP utilise par l'instance
SELECT DISTINCT local_tcp_port
FROM sys.dm_exec_connections
WHERE local_tcp_port IS NOT NULL;
