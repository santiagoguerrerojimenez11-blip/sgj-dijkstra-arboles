class NodoCategoria:
    def __init__(self, nombre):
        self.nombre = nombre
        self.subcategorias = []

    def agregar_subcategoria(self, subcategoria):
        self.subcategorias.append(subcategoria)


electronica = NodoCategoria("Electrónica")

computadores = NodoCategoria("Computadores")
celulares = NodoCategoria("Celulares")
televisores = NodoCategoria("Televisores")

portatiles = NodoCategoria("Portátiles")
escritorio = NodoCategoria("Escritorio")

android = NodoCategoria("Android")
iphone = NodoCategoria("iPhone")

electronica.agregar_subcategoria(computadores)
electronica.agregar_subcategoria(celulares)
electronica.agregar_subcategoria(televisores)

computadores.agregar_subcategoria(portatiles)
computadores.agregar_subcategoria(escritorio)

celulares.agregar_subcategoria(android)
celulares.agregar_subcategoria(iphone)


def recorrido_preorden(nodo):
    print(nodo.nombre)
    for sub in nodo.subcategorias:
        recorrido_preorden(sub)


def recorrido_inorden(nodo):
    if not nodo.subcategorias:
        print(nodo.nombre)
    else:
        recorrido_inorden(nodo.subcategorias[0])
        print(nodo.nombre)
        for sub in nodo.subcategorias[1:]:
            recorrido_inorden(sub)


def recorrido_postorden(nodo):
    for sub in nodo.subcategorias:
        recorrido_postorden(sub)
    print(nodo.nombre)


print("Preorden:")
recorrido_preorden(electronica)

print("\nInorden:")
recorrido_inorden(electronica)

print("\nPostorden:")
recorrido_postorden(electronica)
