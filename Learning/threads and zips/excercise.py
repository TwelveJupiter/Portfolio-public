import time
from concurrent.futures import ThreadPoolExecutor

PAGINAS = {"a.pdf": 3, "b.pdf": 10, "c.pdf": 1, "d.pdf": 7, "e.pdf": 4, "f.pdf": 2}

def leer_pdf(nombre):
    time.sleep(0.5)          # simula esperar al disco o a la red
    return PAGINAS[nombre]


'''
Escribe contar_paginas(nombres, hilos=3), que lea los PDFs en paralelo con map y devuelva un diccionario {nombre: páginas}.

Agrega asserts para:

1. El diccionario exacto con los 6 archivos.
1. La lista vacía.
1. Que tarde menos que la versión secuencial (mide con time.perf_counter()).
'''


def contar_paginas(nombres, hilos=3):
    posicion = 0
    diccionario = {}
    with ThreadPoolExecutor(hilos) as grupo:
        for n in list(grupo.map(leer_pdf, nombres)):
            diccionario[nombres[posicion]] = n
            posicion += 1
    return diccionario

nombres = ["a.pdf", "b.pdf", "c.pdf", "d.pdf", "e.pdf", "f.pdf"]

t1 = time.monotonic() #¿Es mejor que perf_counter?
resultado1 = contar_paginas(nombres)
t1 = time.monotonic() - t1

t2 = time.monotonic()
resultado2 = {}
for nombre in nombres:
    resultado2[nombre] = leer_pdf(nombre)
t2 = time.monotonic() - t2

print(t1)
print(t2)

assert contar_paginas(nombres) == {"a.pdf": 3, "b.pdf": 10, "c.pdf": 1, "d.pdf": 7, "e.pdf": 4, "f.pdf": 2}
assert contar_paginas([]) == {}
assert t2>t1
