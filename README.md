# 🤖 Sistema de Facturación Automatizada (RPA)

> Una solución robusta en Python para la generación masiva de facturas PDF y distribución automática vía correo electrónico.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Stable-brightgreen)

## 📖 Descripción

Este proyecto automatiza el ciclo de facturación ("Order-to-Cash") para servicios profesionales. Reemplaza la creación manual de documentos por un pipeline automatizado que:
1.  Lee datos estructurados de clientes desde Excel.
2.  Calcula impuestos (IVA), subtotales y fechas de vencimiento.
3.  Renderiza facturas PDF con diseño corporativo (HTML/CSS Paged Media).
4.  Envía las facturas personalizadas por correo electrónico usando SMTP seguro.

## 🚀 Características Técnicas

* **Ingesta de Datos:** Procesamiento de archivos `.xlsx` con `pandas`.
* **Motor de Renderizado:** Generación de PDFs de alta fidelidad con `WeasyPrint` y `Jinja2`.
* **CSS Avanzado:** Uso de *Running Elements* para encabezados y pies de página fijos en documentos multipágina.
* **Seguridad:** Manejo de credenciales mediante variables de entorno (`.env`) para protección de datos sensibles.
* **Rate Limiting:** Control de flujo de envío para evitar bloqueos SMTP (Anti-SPAM).

## 🛠️ Stack Tecnológico

| Componente | Tecnología | Uso |
|:--- |:--- |:--- |
| **Lenguaje** | Python | Lógica del sistema |
| **Datos** | Pandas / OpenPyXL | Lectura y manipulación de Excel |
| **Plantillas** | Jinja2 | Inyección dinámica de datos en HTML |
| **PDF Engine** | WeasyPrint | Conversión HTML+CSS a PDF |
| **Config** | Python-Dotenv | Gestión de secretos |

## 📂 Estructura del Proyecto

```text
AutomatorFacturas/
├── data/
│   └── clientes.xlsx       # Fuente de datos (Input)
├── output/                 # Carpeta donde se guardan los PDFs (Output)
├── src/
│   ├── procesador_data.py  # Lógica de lectura de Excel
│   ├── generador_pdf.py    # Lógica de renderizado
│   └── notificador.py      # Lógica de envío de email
├── templates/
│   ├── factura.html        # Plantilla maestra HTML/CSS
│   └── logo.png            # Recursos gráficos
├── .env                    # Credenciales (No subir a repo)
├── .gitignore              # Configuración de Git
├── requirements.txt        # Dependencias
└── run.py                  # Orquestador principal