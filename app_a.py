import sqlite3
import json
from datetime import datetime

conn = sqlite3.connect("fundapec.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS creditos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        matricula TEXT NOT NULL,
        cedula TEXT NOT NULL,
        nombres TEXT NOT NULL,
        apellidos TEXT NOT NULL,
        numero_prestamo TEXT NOT NULL,
        monto_aprobado REAL NOT NULL,
        monto_desembolsado REAL NOT NULL,
        moneda TEXT NOT NULL,
        periodo_academico TEXT NOT NULL,
        estado_credito TEXT NOT NULL
    )
""")

conn.commit()
print("Base de datos y tabla creadas exitosamente.")


cursor.execute("DELETE FROM creditos")  

estudiantes = [
    ("A00115699", "402-1234567-8", "Pepito", "Montero Almonte", "FDP-2026-0899", 150000.00, 50000.00, "DOP", "2026-C2", "Activo"),
    ("A00223456", "402-2345678-9", "Devorah", "Perez Gomez", "FDP-2026-0900", 120000.00, 120000.00, "DOP", "2026-C2", "Activo"),
    ("A00334567", "402-3456789-0", "ThurealCarlos", "Ramirez Diaz", "FDP-2026-0901", 180000.00, 90000.00, "DOP", "2026-C2", "Activo"),
]

cursor.executemany("""
    INSERT INTO creditos (matricula, cedula, nombres, apellidos, numero_prestamo, monto_aprobado, monto_desembolsado, moneda, periodo_academico, estado_credito)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
""", estudiantes)

conn.commit()
print("Datos insertados exitosamente.")



cursor.execute("SELECT * FROM creditos")
registros = cursor.fetchall()


data = {
    "intercambioCreditos": {
        "institucionOrigen": "Fundapec",
        "institucionDestino": "UNAPEC",
        "fechaTransaccion": datetime.now().strftime("%Y-%m-%dT%H:%M:%SZ"),
        "estudiantes": []
    }
}

for registro in registros:
    estudiante = {
        "matricula": registro[1],
        "cedula": registro[2],
        "nombres": registro[3],
        "apellidos": registro[4],
        "credito": {
            "numeroPrestamo": registro[5],
            "montoAprobado": registro[6],
            "montoDesembolsado": registro[7],
            "moneda": registro[8],
            "periodoAcademico": registro[9],
            "estadoCredito": registro[10]
        }
    }
    data["intercambioCreditos"]["estudiantes"].append(estudiante)

with open("creditos_fundapec.json", "w", encoding="utf-8") as archivo:
    json.dump(data, archivo, indent=2, ensure_ascii=False)

print("Archivo JSON generado exitosamente: creditos_fundapec.json")

conn.close()