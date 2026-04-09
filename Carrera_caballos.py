Carreras = {

    "Sandoval" : 83,
    "Blanquito" : 64,
    "Balto" : 45,
    "Caramelo" : 30,
    "Abelin" : 29,
    "Natanael" : 15
}

lista_caballos = list(Carreras.items())

lista_caballos.sort(key=lambda x: x[1], reverse=True)

for indice, (nombre, puntos) in enumerate(lista_caballos):

    if indice == 0:
        print(f"🐴 el ganador es: {nombre} ({puntos})")
    else:
        print(f"{indice + 1} Lugar: {nombre} ({puntos})")