import sqlite3
import json
import os

def cargar_datos_unapec():
    print("Iniciando Aplicación B: Carga de datos en Unapec...")
    nombre_archivo = 'layout_creditos.json'
    
    # Verificar si el archivo existe
    if not os.path.exists(nombre_archivo):
        print(f"Error: El archivo {nombre_archivo} no se encuentra. Ejecute la Aplicación A primero.")
        return

    # Leer el archivo JSON
    with open(nombre_archivo, 'r', encoding='utf-8') as archivo_json:
        datos_importados = json.load(archivo_json)
        
    # Conectar a la BD de Unapec
    conn = sqlite3.connect('unapec.db')
    cursor = conn.cursor()
    
    registros_insertados = 0
    
    # Procesar y cargar los datos
    for item in datos_importados:
        matricula = item["estudiante"]["matricula"]
        monto = item["detalle_credito"]["monto"]
        periodo = item["detalle_credito"]["periodo"]
        
        # Insertar en la tabla de Unapec
        cursor.execute('''
            INSERT INTO pagos_credito_estudiantil (matricula, monto_acreditado, periodo)
            VALUES (?, ?, ?)
        ''', (matricula, monto, periodo))
        
        registros_insertados += 1
        print(f" -> Crédito aplicado: Matrícula {matricula} | Monto: RD${monto}")

    conn.commit()
    conn.close()
    print(f"Proceso finalizado. Se insertaron {registros_insertados} registro(s) en la BD de Unapec.")

if __name__ == '__main__':
    cargar_datos_unapec()