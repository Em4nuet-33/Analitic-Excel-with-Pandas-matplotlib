import os
from pathlib import Path

def renombrar_y_listar(directorio, prefijo="semana__"):
    """
    Renombra todos los archivos en el directorio dado con un prefijo y un número secuencial.
    Luego lista los archivos renombrados.
    """
    try:
        ruta = Path(directorio)

        # Validar que el directorio existe
        if not ruta.exists() or not ruta.is_dir():
            print(f"Error: El directorio '{directorio}' no existe o no es válido.")
            return

        archivos = [f for f in ruta.iterdir() if f.is_file()]

        if not archivos:
            print("No se encontraron archivos en el directorio.")
            return

        print(f"Renombrando {len(archivos)} archivos en '{directorio}'...\n")

        for i, archivo in enumerate(archivos, start=1):
            extension = archivo.suffix  # Mantener la extensión original
            nuevo_nombre = f"{prefijo}{i}{extension}"
            nuevo_path = ruta / nuevo_nombre

            # Evitar sobrescribir archivos existentes
            if nuevo_path.exists():
                print(f"⚠️  El archivo '{nuevo_nombre}' ya existe. Saltando...")
                continue

            archivo.rename(nuevo_path)
            print(f"✅ {archivo.name}  →  {nuevo_nombre}")

        print("\n📂 Archivos actuales en el directorio:")
        for f in sorted(ruta.iterdir()):
            if f.is_file():
                print(f"- {f.name}")

    except Exception as e:
        print(f"Error inesperado: {e}")

# Ejemplo de uso:
if __name__ == "__main__":
    # Cambia la ruta y el prefijo según tus necesidades
    carpeta = "./Files".strip()
    prefijo = "Semana__".strip() # input("Ingrese el prefijo para renombrar (por defecto 'archivo_'): ").strip() or "archivo_"
    renombrar_y_listar(carpeta, prefijo)