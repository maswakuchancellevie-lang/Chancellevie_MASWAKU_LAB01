-- LAB-01 - Creation de la base de donnees UPL_DWH (entrepot de donnees)
-- A executer dans SSMS, connecte en administrateur (authentification Windows).
USE master;
GO

IF DB_ID(N'UPL_DWH') IS NULL
BEGIN
    CREATE DATABASE UPL_DWH;
END
GO

-- Verification : la base doit etre ONLINE
SELECT name, state_desc, recovery_model_desc, create_date
FROM sys.databases
WHERE name = N'UPL_DWH';
GO
