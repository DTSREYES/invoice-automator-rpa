from jinja2 import Environment, FileSystemLoader
from weasyprint import HTML
import os

# AGREGA ESTO AL INICIO DEL ARCHIVO src/generador_pdf.py
# Esto ayuda a Windows a encontrar la librería GTK que acabas de instalar
gtk_location = r"C:\Program Files\GTK3-Runtime Win64\bin"
if os.path.exists(gtk_location):
    os.add_dll_directory(gtk_location)

def crear_pdf(datos, template_name, output_folder):
    """Renderiza HTML y guarda PDF."""
    
    # Configurar Jinja para buscar en la carpeta templates (un nivel arriba)
    template_dir = os.path.join(os.path.dirname(__file__), '..', 'templates')
    env = Environment(loader=FileSystemLoader(template_dir))
    template = env.get_template(template_name)
    
    # Renderizar
    html_string = template.render(datos)
    
    # --- CORRECCIÓN REALIZADA ---
    # 1. Obtenemos el nombre de forma segura (buscando 'nombre_cliente')
    nombre_archivo = datos.get('nombre_cliente', datos.get('Nombre', 'Cliente_Sin_Nombre'))

    # 2. ¡OJO AQUÍ! Usamos la variable 'nombre_archivo' que acabamos de calcular, 
    # NO usamos datos['Nombre']
    safe_name = "".join([c for c in nombre_archivo if c.isalnum() or c==' ']).strip()
    
    filename = f"Factura_{safe_name.replace(' ', '_')}.pdf"
    output_path = os.path.join(output_folder, filename)
    
    # Generar PDF
    HTML(string=html_string, base_url=template_dir).write_pdf(output_path)
    
    return output_path