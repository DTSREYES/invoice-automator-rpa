import pandas as pd
import os
import random

# --- CONFIGURACIÓN ---
# PON AQUÍ TU CORREO REAL PARA RECIBIR LOS 10 EJEMPLOS Y NO HACER SPAM A DESCONOCIDOS
CORREO_PRUEBA = "reyescuerojuanjose@gmail.com" 

CARPETA_DATA = "data"

if not os.path.exists(CARPETA_DATA):
    os.makedirs(CARPETA_DATA)

def generar_excel():
    nombres = ["Ana García", "Carlos López", "María Rodriguez", "Juan Martinez", 
               "Lucía Hernandez", "Pedro González", "Sofía Perez", "Miguel Torres", 
               "Elena Ramirez", "David Flores"]
    
    conceptos = ["Consultoría Python", "Desarrollo Web", "Auditoría SEO", 
                 "Mantenimiento Servidores", "Diseño UX/UI", "Campaña Marketing", 
                 "Licencia Software", "Soporte Técnico", "Capacitación Equipo", "Migración Cloud"]

    datos = []
    for i in range(10):
        fila = {
            "Nombre": nombres[i],
            "Email": CORREO_PRUEBA, # Todos al mismo correo para prueba
            "Concepto": conceptos[i],
            "Monto": random.randint(150, 5000) # Montos aleatorios entre 150 y 5000
        }
        datos.append(fila)

    df = pd.DataFrame(datos)
    ruta = os.path.join(CARPETA_DATA, 'clientes.xlsx')
    df.to_excel(ruta, index=False)
    print(f"✅ Archivo generado exitosamente con 10 clientes en: {ruta}")

if __name__ == "__main__":
    generar_excel()