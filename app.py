import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import threading
import os
import sys

# Importamos tu lógica existente (Reutilizamos lo que ya creaste)
from src.procesador_data import cargar_clientes
from src.generador_pdf import crear_pdf
from src.notificador import enviar_correo
from datetime import date, timedelta
import random
import time
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

class FacturadorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🤖 Robot Facturador RPA v1.0")
        self.root.geometry("600x500")
        self.root.resizable(False, False)

        # Variables
        self.ruta_excel = tk.StringVar()
        
        # --- UI LAYOUT ---
        
        # 1. Sección de Archivo
        frame_archivo = tk.LabelFrame(root, text="Origen de Datos", padx=10, pady=10)
        frame_archivo.pack(padx=20, pady=10, fill="x")

        self.btn_buscar = tk.Button(frame_archivo, text="📂 Seleccionar Excel", command=self.seleccionar_archivo)
        self.btn_buscar.pack(side="left", padx=5)

        self.lbl_archivo = tk.Label(frame_archivo, textvariable=self.ruta_excel, fg="blue")
        self.lbl_archivo.pack(side="left", padx=5)

        # 2. Sección de Logs (Pantalla negra visual)
        frame_log = tk.LabelFrame(root, text="Registro de Actividad", padx=10, pady=10)
        frame_log.pack(padx=20, pady=5, fill="both", expand=True)

        self.txt_log = scrolledtext.ScrolledText(frame_log, height=15, state='disabled', bg="#f0f0f0")
        self.txt_log.pack(fill="both", expand=True)

        # 3. Botón de Acción
        self.btn_ejecutar = tk.Button(root, text="🚀 GENERAR Y ENVIAR FACTURAS", 
                                      bg="#00aa9d", fg="white", font=("Arial", 12, "bold"),
                                      command=self.iniciar_proceso_hilo, state="disabled")
        self.btn_ejecutar.pack(pady=20, fill="x", padx=20)

    def log(self, mensaje):
        """Escribe mensajes en la ventanita de texto"""
        self.txt_log.config(state='normal')
        self.txt_log.insert(tk.END, mensaje + "\n")
        self.txt_log.see(tk.END) # Auto-scroll al final
        self.txt_log.config(state='disabled')

    def formatear_moneda(self, valor):
        return "{:,.2f}".format(valor)

    def seleccionar_archivo(self):
        filename = filedialog.askopenfilename(
            title="Selecciona el archivo de Clientes",
            filetypes=(("Archivos Excel", "*.xlsx"), ("Todos los archivos", "*.*"))
        )
        if filename:
            self.ruta_excel.set(filename)
            self.btn_ejecutar.config(state="normal")
            self.log(f"✅ Archivo cargado: {os.path.basename(filename)}")

    def iniciar_proceso_hilo(self):
        """Usamos un hilo separado para no congelar la ventana mientras trabaja"""
        hilo = threading.Thread(target=self.procesar_facturas)
        hilo.start()

    def procesar_facturas(self):
        self.btn_ejecutar.config(state="disabled", text="⏳ Procesando...")
        self.btn_buscar.config(state="disabled")
        
        try:
            ruta_excel = self.ruta_excel.get()
            output_dir = os.path.join(os.path.dirname(__file__), 'output')
            
            if not os.path.exists(output_dir):
                os.makedirs(output_dir)

            self.log("------------------------------------------------")
            self.log("🚀 INICIANDO PROCESO AUTOMATIZADO")
            
            # 1. Cargar Clientes
            clientes = cargar_clientes(ruta_excel)
            self.log(f"📋 Clientes encontrados: {len(clientes)}")

            # 2. Procesar
            for i, fila in enumerate(clientes, start=1):
                try:
                    self.log(f"➡️ ({i}/{len(clientes)}) Procesando: {fila['Nombre']}...")
                    
                    # Cálculos
                    monto = float(fila['Monto'])
                    iva = monto * 0.19
                    total = monto + iva
                    hoy = date.today()
                    
                    datos = {
                        'numero_factura': f"FAC-{random.randint(1000, 9999)}",
                        'fecha_emision': hoy.strftime("%d/%m/%Y"),
                        'fecha_vencimiento': (hoy + timedelta(days=30)).strftime("%d/%m/%Y"),
                        'nombre_cliente': fila['Nombre'],
                        'id_cliente': "22222222", # Dato dummy si no está en excel
                        'email_cliente': fila['Email'],
                        'items': [{'descripcion': fila['Concepto'], 'cantidad': 1, 'total': self.formatear_moneda(monto)}],
                        'subtotal': self.formatear_moneda(monto),
                        'iva': self.formatear_moneda(iva),
                        'gran_total': self.formatear_moneda(total)
                    }

                    # Generar PDF
                    pdf_path = crear_pdf(datos, 'factura.html', output_dir)
                    
                    # Enviar Email
                    self.log(f"   📧 Enviando correo a {fila['Email']}...")
                    enviar_correo(
                        destinatario=fila['Email'],
                        asunto=f"Nueva Factura - {fila['Nombre']}",
                        cuerpo=f"Hola {fila['Nombre']}, adjunto tu factura.",
                        ruta_adjunto=pdf_path
                    )
                    
                    self.log("   ✅ Éxito.")
                    time.sleep(2) # Pausa anti-spam

                except Exception as e:
                    self.log(f"   ❌ Error: {str(e)}")

            self.log("🏁 PROCESO TERMINADO CON ÉXITO")
            messagebox.showinfo("Éxito", "El robot ha terminado de enviar las facturas.")

        except Exception as e:
            self.log(f"⛔ Error Fatal: {str(e)}")
            messagebox.showerror("Error", str(e))
        
        finally:
            self.btn_ejecutar.config(state="normal", text="🚀 GENERAR Y ENVIAR FACTURAS")
            self.btn_buscar.config(state="normal")

if __name__ == "__main__":
    root = tk.Tk()
    app = FacturadorApp(root)
    root.mainloop()