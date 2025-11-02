class Artista:
    def __init__(self, nombre, genero, popularidad):
        self.nombre = nombre
        self.genero = genero
        self.popularidad = popularidad

    def presentarse(self):
        print(f"Damos la bienvenida a {self.nombre}!")

    def actuar(self):
        print("Actuación genérica del artista.")

    def despedirse(self):
        print(f"Gracias a todos {self.nombre} se despide")


class Cantante(Artista):
    def __init__(self, nombre, genero, popularidad, cancion_mas_popular):
        super().__init__(nombre, genero, popularidad)
        self.cancion_mas_popular = cancion_mas_popular

    def actuar(self):
        print(f" {self.nombre} canta su éxito {self.cancion_mas_popular} con gran energía.")


class DJ(Artista):
    def __init__(self, nombre, genero, popularidad, estilo):
        super().__init__(nombre, genero, popularidad)
        self.estilo = estilo

    def actuar(self):
        print(f" El DJ {self.nombre} mezcla temas de estilo {self.estilo}, haciendo vibrar al público.")


class Banda(Artista):
    def __init__(self, nombre, genero, popularidad, integrantes):
        super().__init__(nombre, genero, popularidad)
        self.integrantes = integrantes

    def actuar(self):
        print(f" La banda {self.nombre} con {self.integrantes} integrantes toca un poderoso solo de guitarra.")


def iniciar_festival(lista_artistas):
    for artista in lista_artistas:
        artista.presentarse()
        artista.actuar()
        artista.despedirse()
        print(" Fin de la actuación \n")


if __name__ == "__main__":
    lista_artistas = []
    num_artistas = int(input("¿Cuántos artistas se presentarán en el festival? "))

    for i in range(num_artistas):
        print(f"\nArtista #{i + 1}:")
        tipo_artista = input("Tipo de artista (Cantante, DJ o Banda): ").capitalize()
        nombre = input("Nombre: ")
        genero = input("Género musical: ")
        popularidad = int(input("Popularidad (1-100): "))

        if tipo_artista == "Cantante":
            cancion_mas_popular = input("Canción más popular: ")
            artista = Cantante(nombre, genero, popularidad, cancion_mas_popular)
        elif tipo_artista == "Dj":
            estilo = input("Estilo de DJ: ")
            artista = DJ(nombre, genero, popularidad, estilo)
        elif tipo_artista == "Banda":
            integrantes = int(input("Número de integrantes: "))
            artista = Banda(nombre, genero, popularidad, integrantes)
        else:
            print("Tipo de artista no válido.")
            continue

        lista_artistas.append(artista)

    print("\n¡Comienza el festival!\n")
    iniciar_festival(lista_artistas)
    print("El festival ha terminado")