import zipfile
import random
from pathlib import Path
import re


texto = "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat."

ruta = Path(__file__).parent.resolve()
patron = re.compile(r"archivo_[0-9]+_[0-9]+\.txt")


#Crear 10 archivos
tamano = 0
for i in range(10):
    num = random.randint(0, len(texto))

    arch = open(f"archivo_{i}_{num + 1}.txt", "w")
    arch.write(texto[0:num])
    tamano += num
    arch.close()
print(f"Se crearon 10 archivos, en total son {num} bytes")

#Agregarlos al zip
with zipfile.ZipFile("data.zip", "w", compression=zipfile.ZIP_DEFLATED) as z:
    contador = 0
    for archivo in sorted(ruta.iterdir()):
        if patron.search(archivo.name):
            z.write(archivo, arcname=f"archivo_{contador}.txt")
            contador += 1
    print(f"Se creó el zip")


#Borrar los archivos sueltos
for archivo in ruta.iterdir():
    if patron.search(archivo.name):
        archivo.unlink()


#Muestra el contenido de los archivos
with zipfile.ZipFile("data.zip") as z:
    nombres = [archivo.filename for archivo in z.filelist]
    for nombre in nombres:
        texto = z.read(nombre).decode("utf-8")
        print(f"{nombre}:")
        print(f"\t{texto}")
        print("")

