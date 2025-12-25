import smtplib
import os
from email.message import EmailMessage

def enviar_correo(destinatario, asunto, cuerpo, ruta_adjunto):
    """Envía correo usando credenciales de entorno."""
    
    # Leemos las variables de entorno (seguridad)
    user = os.getenv('EMAIL_USER')
    password = os.getenv('EMAIL_PASS')
    server = os.getenv('SMTP_SERVER')
    port = int(os.getenv('SMTP_PORT'))

    msg = EmailMessage()
    msg['Subject'] = asunto
    msg['From'] = user
    msg['To'] = destinatario
    msg.set_content(cuerpo)

    with open(ruta_adjunto, 'rb') as f:
        file_data = f.read()
        file_name = os.path.basename(ruta_adjunto)
        msg.add_attachment(file_data, maintype='application', subtype='pdf', filename=file_name)

    with smtplib.SMTP_SSL(server, port) as smtp:
        smtp.login(user, password)
        smtp.send_message(msg)