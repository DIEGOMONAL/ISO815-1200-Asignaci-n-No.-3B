import sqlite3
import json

def generar_layout_json():
    print("Iniciando Aplicación A: Extracción de datos de Fundapec...")
    
    # Conectar a la BD de Fundapec
    conn = sqlite3.connect('fundapec.db')
    conn.row_factory = sqlite3.Row # Para acceder a las columnas por nombre
    cursor = conn.cursor()
    
    # Leer la tabla
    cursor.execute("SELECT * FROM creditos_aprobados")
    filas = cursor.fetchall()
    
    # Construir el Layout JSON (Actividad No. 3)
    datos_exportar = []
    for fila in filas:
        registro = {
            "institucion_origen": "FUNDAPEC",
            "estudiante": {
                "matricula": fila["matricula_estudiante"]
            },
            "detalle_credito": {
                "monto": fila["monto_aprobado"],
                "periodo": fila["periodo_academico"],
                "fecha": fila["fecha_aprobacion"]
            }
        }
        datos_exportar.append(registro)
        
    conn.close()
    
    # Generar el archivo JSON
    nombre_archivo = 'layout_creditos.json'
    with open(nombre_archivo, 'w', encoding='utf-8') as archivo_json:
        json.dump(datos_exportar, archivo_json, indent=4)
        
    print(f"Archivo '{nombre_archivo}' generado exitosamente con {len(datos_exportar)} registro(s).")

if __name__ == '__main__':
    generar_layout_json()