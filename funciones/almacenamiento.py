import json
import os
import tempfile

# Carpeta raíz del proyecto (la que contiene main.py), sin depender de
# desde dónde se ejecute la aplicación
RAIZ_PROYECTO = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Carpeta donde se guardan todos los datos
CARPETA_DATOS = os.path.join(RAIZ_PROYECTO, "data")


# Obtener la ruta completa de un archivo de datos
def ruta_dato(nombre_archivo):

    return os.path.join(CARPETA_DATOS, nombre_archivo)


# Leer un archivo JSON. Si no existe, se crea con el valor por defecto
def leer_json(ruta, por_defecto):

    if not os.path.exists(ruta):

        guardar_json(ruta, por_defecto)

        return por_defecto

    with open(ruta, "r", encoding="utf-8") as archivo:
        return json.load(archivo)


# Guardar un archivo JSON de forma segura.
# Se escribe primero en un archivo temporal y después se sustituye el original,
# de modo que un cierre inesperado nunca deja el JSON a medio escribir.
def guardar_json(ruta, datos):

    carpeta = os.path.dirname(ruta)
    os.makedirs(carpeta, exist_ok=True)

    descriptor, ruta_temporal = tempfile.mkstemp(
        dir=carpeta,
        prefix=".tmp_",
        suffix=".json"
    )

    try:

        with os.fdopen(descriptor, "w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, indent=4, ensure_ascii=False)
            archivo.flush()
            os.fsync(archivo.fileno())

        os.replace(ruta_temporal, ruta)

    except Exception:

        # Si algo falla, eliminar el archivo temporal y repetir el error
        if os.path.exists(ruta_temporal):
            os.remove(ruta_temporal)

        raise
