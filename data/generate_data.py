# Importamos librerías necesarias
import pandas as pd              # Para manejar datos en forma de tabla (DataFrame)
import random                    # Para generar valores aleatorios
import os                        # Para crear carpetas y manejar rutas
from datetime import datetime, timedelta  # Para trabajar con fechas y tiempos

# Crear carpetas si no existen
os.makedirs("data/raw", exist_ok=True)       # Crea carpeta 'data/raw' para guardar datos crudos
os.makedirs("data/processed", exist_ok=True) # Crea carpeta 'data/processed' para guardar datos procesados

# Definimos listas con valores posibles para simular inconsistencias
tags = ["MOTOR_1_TEMP", "PUMP_2_PRESS", "VALVE_3_FLOW", "", None]   # Nombres de variables, algunos vacíos o nulos
severities = ["low", "LOW", "MEDIUM", "High", "critical", 2, None]  # Severidades mezcladas (texto, número, nulos)
formats = ["%Y-%m-%d %H:%M:%S", "%d/%m/%Y %H:%M", "%m-%d-%Y %H:%M:%S"] # Distintos formatos de fecha

# Lista donde se guardarán los registros generados
data = []

# Generamos 20 registros de alarmas simuladas
for i in range(20):
    # Creamos un timestamp aleatorio en los últimos 500 minutos
    ts = datetime.now() - timedelta(minutes=random.randint(0, 500))
    # Lo convertimos a string usando un formato aleatorio de la lista 'formats'
    timestamp = ts.strftime(random.choice(formats))
    
    # Generamos un valor aleatorio, incluyendo valores anómalos (-5, 9999)
    value = random.choice([random.randint(10, 100), -5, 9999])

    # Creamos un diccionario con los campos de la alarma
    data.append({
        "timestamp": timestamp,                  # Fecha/hora con formato inconsistente
        "tag": random.choice(tags),              # Nombre de variable, puede ser vacío o nulo
        "severity": random.choice(severities),   # Severidad, mezclando texto, números y nulos
        "value": value,                          # Valor numérico, con posibles anomalías
        "status": random.choice(["ACTIVE", None])# Estado de la alarma, puede ser 'ACTIVE' o nulo
    })

# Convertimos la lista de diccionarios en un DataFrame de pandas
df = pd.DataFrame(data)

# Guardamos el DataFrame en un archivo CSV dentro de 'data/raw'
df.to_csv("data/raw/alarms.csv", index=False)

# Mensaje final para confirmar que se creó el archivo
print("Archivo crudo creado con inconsistencias ✅")

