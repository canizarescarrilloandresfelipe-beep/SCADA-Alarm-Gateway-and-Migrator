from fastapi import FastAPI, Query
from sqlalchemy import create_engine, text

app = FastAPI(title="Alarm Management API")

# Conexión a SQL Server
connection_string = "mssql+pyodbc://@localhost\\SQLEXPRESS/alarms_db?driver=ODBC+Driver+17+for+SQL+Server"
engine = create_engine(connection_string)

# -------------------------------
# Endpoint de consulta con filtros
# -------------------------------
@app.get("/alarms")
def get_alarms(
    tag: str | None = Query(None, description="Filtro por tag"),
    severity: int | None = Query(None, description="Filtro por severidad"),
    from_time: str | None = Query(None, description="Filtro por fecha mínima (YYYY-MM-DD HH:MM:SS)")
):
    query = "SELECT * FROM alarms WHERE 1=1"
    params = {}

    if tag:
        query += " AND tag = :tag"
        params["tag"] = tag
    if severity:
        query += " AND severity = :severity"
        params["severity"] = severity
    if from_time:
        query += " AND timestamp >= :from_time"
        params["from_time"] = from_time

    with engine.connect() as conn:
        result = conn.execute(text(query), params)
        return [
            {
                "timestamp": row.timestamp,
                "tag": row.tag,
                "severity": row.severity,
                "value": row.value,
                "status": row.status
            }
            for row in result
        ]

# -------------------------------
# Endpoint de agregación (top tags)
# -------------------------------
@app.get("/alarms/top-tags")
def get_top_tags(limit: int = Query(5, description="Número de tags a mostrar")):
    with engine.connect() as conn:
        result = conn.execute(text("""
            SELECT TOP(:limit) tag, COUNT(*) AS total
            FROM alarms
            GROUP BY tag
            ORDER BY total DESC
        """), {"limit": limit})
        return [{"tag": row[0], "total": row[1]} for row in result]
