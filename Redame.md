# Alarm Management Project

Proyecto de modernización de alarmas industriales desarrollado en **Python 3.14.4**.  
El sistema implementa un pipeline ETL que genera datos crudos con inconsistencias, los limpia y normaliza, los carga en **SQL Server**, y expone una **API en FastAPI** para consulta y análisis. Además, puede integrarse un frontend en **React** para visualización.

## Requisitos
- Python 3.14.4
- SQL Server (ODBC Driver 17)
- Node.js + npm (para frontend)
- Librerías: pandas, sqlalchemy, pyodbc, fastapi, uvicorn, pytest

## Instalación
cd alarm-project
python -m venv venv
venv\Scripts\activate   # Windows
pip install -r requirements.txt
Configuración de base de datos
sql
CREATE DATABASE alarms_db;
USE alarms_db;

DROP TABLE IF EXISTS alarms;
CREATE TABLE alarms (
    id INT PRIMARY KEY IDENTITY(1,1),
    timestamp NVARCHAR(50) NOT NULL,
    tag NVARCHAR(100),
    severity NVARCHAR(10),
    value NVARCHAR(20),
    status NVARCHAR(50)
);
Ejecución del pipeline
bash
python data/generate_data.py
python etl/clean_data.py
python etl/load_data.py
API con FastAPI
Levantar servidor:

bash
uvicorn api.main:app --reload
Endpoints principales:

GET /alarms → consulta con filtros (tag, severity, from_time)

GET /alarms/top-tags → tags más frecuentes

Ejemplo:

bash
curl -X 'GET' \
  'http://localhost:8000/alarms?tag=PUMP_2_PRESS&severity=1&from_time=2026-04-18%2004%3A57%3A00' \
  -H 'accept: application/json'
Documentación:

Swagger: http://localhost:8000/docs

ReDoc: http://localhost:8000/redoc