-- LAB-01 - Login SQL upl_etl (compte de service des pipelines ETL)
-- Prerequis : authentification mixte activee (SQL Server et Windows) et
-- redemarrage du service MSSQLSERVER.
-- Le mot de passe n'est JAMAIS ecrit dans ce fichier : remplacer
-- <MOT_DE_PASSE_FORT> au moment de l'execution, sans enregistrer le fichier.
USE master;
GO

IF SUSER_ID(N'upl_etl') IS NULL
BEGIN
    CREATE LOGIN upl_etl
        WITH PASSWORD = N'<MOT_DE_PASSE_FORT>',
             DEFAULT_DATABASE = UPL_DWH,
             CHECK_POLICY = ON,
             CHECK_EXPIRATION = OFF;
END
GO

USE UPL_DWH;
GO

IF USER_ID(N'upl_etl') IS NULL
    CREATE USER upl_etl FOR LOGIN upl_etl WITH DEFAULT_SCHEMA = dbo;
GO

-- Permissions prevues pour l'ETL : lire, charger les donnees et creer
-- les tables de l'entrepot. Aucun droit d'administration du serveur.
ALTER ROLE db_datareader ADD MEMBER upl_etl;
ALTER ROLE db_datawriter ADD MEMBER upl_etl;
ALTER ROLE db_ddladmin   ADD MEMBER upl_etl;
GO
