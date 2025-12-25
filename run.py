import os
import time
import logging
import random
from dotenv import load_dotenv
from src.procesador_data import cargar_clientes
from src.generador_pdf import crear_pdf
from src.notificador import enviar_correo
from datetime import date, timedelta

# 1. Configuración Inicial
load_dotenv() 

logging.basicConfig(
    level=logging.INFO, 
    format='%(asctime)s - [%(levelname)s] - %(message)s',
    datefmt='%H:%M:%S'
)

def formatear_moneda(valor):
    """Convierte números en texto con formato moneda (ej: 1,500.00)"""
    return "{:,.2f}".format(valor)

def main():
    logging.info("🚀 INICIANDO SISTEMA DE FACTURACIÓN AUTOMÁTICA")
    
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    DATA_FILE = os.path.join(BASE_DIR, 'data', 'clientes.xlsx')
    OUTPUT_DIR = os.path.join(BASE_DIR, 'output')
    
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    try:
        # A. Cargar Datos
        clientes = cargar_clientes(DATA_FILE)
        logging.info(f"📋 Se encontraron {len(clientes)} clientes.\n")

        # B. Procesar cada cliente
        for i, fila_excel in enumerate(clientes, start=1):
            # --- AGREGA ESTA LÍNEA PARA VER QUÉ HAY ---
            # --- print(f"DEBUG - Columnas encontradas: {list(fila_excel.keys())}")
            try:
                logging.info(f"➡️  Procesando {i}/{len(clientes)}: {fila_excel['Nombre']}")
                
                # --- [NUEVO] TRANSFORMACIÓN DE DATOS ---
                # Aquí calculamos los totales y preparamos el diccionario exacto que pide el HTML
                
                monto_unitario = float(fila_excel['Monto'])
                iva = monto_unitario * 0.19
                total_pagar = monto_unitario + iva
                
                hoy = date.today()
                vencimiento = hoy + timedelta(days=15)

                # Este diccionario 'datos_factura' debe tener LAS MISMAS claves que {{ variable }} en tu HTML
                datos_factura = {
                    'numero_factura': f"FAC-{random.randint(1000, 9999)}",
                    'fecha_emision': hoy.strftime("%d/%m/%Y"),
                    'fecha_vencimiento': vencimiento.strftime("%d/%m/%Y"),
                    
                    'nombre_cliente': fila_excel['Nombre'],
                    'email_cliente': fila_excel['Email'],
                    'id_cliente': "900.123.456-7", # Dato dummy o leer del excel si existiera
                    
                    # La tabla en HTML espera una lista de items
                    'items': [
                        {
                            'descripcion': fila_excel['Concepto'], 
                            'cantidad': 1, 
                            'total': formatear_moneda(monto_unitario)
                        }
                    ],
                    
                    'subtotal': formatear_moneda(monto_unitario),
                    'iva': formatear_moneda(iva),
                    'gran_total': formatear_moneda(total_pagar)
                }
                
                # ---------------------------------------

                # C. Generar PDF (Pasamos 'datos_factura' en vez de la fila cruda)
                pdf_path = crear_pdf(datos_factura, 'factura.html', OUTPUT_DIR)
                
                # D. Enviar Correo
                logging.info(f"   📧 Enviando factura a: {fila_excel['Email']}...")
                
                enviar_correo(
                    destinatario=fila_excel['Email'],
                    asunto=f"Factura Disponible - {fila_excel['Nombre']}",
                    cuerpo=f"Hola {fila_excel['Nombre']},\n\nGracias por tu confianza. Adjuntamos tu factura por valor de ${formatear_moneda(total_pagar)} correspondiente a {fila_excel['Concepto']}.\n\nAtentamente,\nEl Equipo.",
                    ruta_adjunto=pdf_path
                )
                
                logging.info("   ✅ Enviado correctamente.")
                time.sleep(3) 

            except Exception as e:
                logging.error(f"   ❌ Error con este cliente: {e}")
                continue

    except Exception as e:
        logging.critical(f"⛔ Error fatal: {e}")
    
    logging.info("\n🏁 PROCESO TERMINADO 🏁")

if __name__ == "__main__":
    main()