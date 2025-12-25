import pandas as pd
import os

def cargar_clientes(ruta_excel):
    """Lee el Excel y devuelve una lista de diccionarios limpia."""
    if not os.path.exists(ruta_excel):
        raise FileNotFoundError(f"El archivo {ruta_excel} no existe.")
    
    df = pd.read_excel(ruta_excel)
    
    # Limpieza básica: rellenar vacíos, asegurar tipos de datos
    df = df.fillna('') 
    return df.to_dict(orient='records')