import pandas as pd
from sqlalchemy import create_engine


# 1. Leer el archivo CSV limpio
df = pd.read_csv("data/processed/alarms_clean.csv")


# 2. Eliminar filas sin timestamp
df = df.dropna(subset=["timestamp"])


# 3. Convertir timestamp a string (por seguridad)
df["timestamp"] = df["timestamp"].astype(str)


# 4. Forzar todas las columnas a texto
df["tag"] = df["tag"].astype(str)
df["severity"] = df["severity"].astype(str)
df["value"] = df["value"].astype(str)
df["status"] = df["status"].astype(str)


# 5. Definir la cadena de conexión a SQL Server
connection_string = (
    "mssql+pyodbc://@localhost\\SQLEXPRESS/alarms_db"
    "?driver=ODBC+Driver+17+for+SQL+Server"
)


# 6. Crear el motor de conexión
engine = create_engine(connection_string)


# 7. Insertar los datos en la tabla 'alarms'
df.to_sql("alarms", con=engine, if_exists="append", index=False)


print(f"✅ Datos cargados en SQL Server en la tabla 'alarms'. Filas insertadas: {len(df)}")
