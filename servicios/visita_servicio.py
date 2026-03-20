class VisitanteServicio:
    def __init__(self):
        # Encapsulamiento: la lista es interna
        self.__visitantes = []

    def registrar_visitante(self, visitante):
        self.__visitantes.append(visitante)

    def eliminar_visitante(self, cedula):
        self.__visitantes = [v for v in self.__visitantes if v.cedula != cedula]

    def obtener_todos(self):
        return self.__visitantes