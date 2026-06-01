import sqlite3

# 1. Crear BD de Fundapec (Origen)
conn_fundapec = sqlite3.connect('fundapec.db')
cursor_fundapec = conn_fundapec.cursor()
cursor_fundapec.execute('''
    CREATE TABLE IF NOT EXISTS creditos_aprobados (
        id_credito INTEGER PRIMARY KEY AUTOINCREMENT,
        matricula_estudiante TEXT NOT NULL,
        monto_aprobado REAL NOT NULL,
        periodo_academico TEXT NOT NULL,
        fecha_aprobacion TEXT NOT NULL
    )
''')

# Insertar un dato de prueba
cursor_fundapec.execute('''
    INSERT INTO creditos_aprobados (matricula_estudiante, monto_aprobado, periodo_academico, fecha_aprobacion)
    VALUES ('A00115699', 45000.00, '2026-C2', '2026-06-01')
''')
conn_fundapec.commit()
conn_fundapec.close()

# 2. Crear BD de Unapec (Destino)
conn_unapec = sqlite3.connect('unapec.db')
cursor_unapec = conn_unapec.cursor()
cursor_unapec.execute('''
    CREATE TABLE IF NOT EXISTS pagos_credito_estudiantil (
        id_transaccion INTEGER PRIMARY KEY AUTOINCREMENT,
        matricula TEXT NOT NULL,
        monto_acreditado REAL NOT NULL,
        periodo TEXT NOT NULL,
        estado TEXT DEFAULT 'APLICADO'
    )
''')
conn_unapec.commit()
conn_unapec.close()

print("Bases de datos 'fundapec.db' y 'unapec.db' creadas con éxito.")