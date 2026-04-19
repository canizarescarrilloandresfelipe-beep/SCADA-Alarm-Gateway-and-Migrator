import pandas as pd
from datetime import datetime

# 1. Leer dataset crudo
df = pd.read_csv("data/raw/alarms.csv")

print("=== ANTES DE LIMPIEZA ===")
print(df.head(10))

# 2. Función para normalizar fechas con múltiples formatos
def parse_date(x):
    formats = ["%Y-%m-%d %H:%M:%S", "%d/%m/%Y %H:%M", "%m-%d-%Y %H:%M:%S"]
    for fmt in formats:
        try:
            return datetime.strptime(str(x), fmt)
        except:
            continue
    return "INVALID_DATE"

df["timestamp"] = df["timestamp"].apply(parse_date)

# 3. Normalizar texto en columnas
df["severity"] = df["severity"].astype(str).str.strip().str.lower()
df["tag"] = df["tag"].astype(str).str.strip().str.upper()
df["status"] = df["status"].astype(str).str.strip().str.upper()

# 4. Mapear severidad a números
severity_map = {"low": 1, "medium": 2, "high": 3, "critical": 4}
def map_severity(x):
    try:
        num = int(x)
        if num in [1, 2, 3, 4]:
            return num
    except:
        pass
    return severity_map.get(x, "UNKNOWN")

df["severity"] = df["severity"].apply(map_severity)

# 5. Validar valores
def validate_value(x):
    try:
        if 0 <= float(x) <= 100:
            return float(x)
        else:
            return "INVALID_VALUE"
    except:
        return "INVALID_VALUE"

df["value"] = df["value"].apply(validate_value)

# 6. Reemplazar NaN por UNKNOWN en tag y status
df["tag"] = df["tag"].replace(["", "NAN", "NONE"], "UNKNOWN").fillna("UNKNOWN")
df["status"] = df["status"].replace(["", "NAN", "NONE"], "UNKNOWN").fillna("UNKNOWN")

print("=== DESPUÉS DE LIMPIEZA ===")
print(df.head(19))

# 7. Guardar dataset limpio
output_path = "data/processed/alarms_clean.csv"
df.to_csv(output_path, index=False)

print(f"Dataset limpio generado en {output_path} ✅")
