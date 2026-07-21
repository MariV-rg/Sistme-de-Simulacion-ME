class Tripulante:
    """Representa a un miembro general inscrito en la agencia AstroX.

    Esta es la clase base de la que heredan los tipos específicos de
    tripulantes (Piloto, Cientifico), siguiendo el requerimiento de la
    HU 1.1: todo tripulante debe tener nombre, edad y rango, además de
    poder presentarse.

    Attributes:
        nombre (str): Nombre completo del tripulante.
        edad (int): Edad del tripulante en años.
        rango (str): Rango militar o científico dentro de la agencia.
    """

    nombre: str
    edad: int
    rango: str

    def __init__(self, nombre: str, edad: int, rango: str):
        """Crea una nueva instancia de Tripulante.

        Args:
            nombre (str): Nombre completo del tripulante.
            edad (int): Edad del tripulante en años.
            rango (str): Rango militar o científico del tripulante.
        """
        self.nombre = nombre
        self.edad = edad
        self.rango = rango

    def presentarse(self) -> str:
        """Genera una presentación formal del tripulante.

        Returns:
            str: Cadena de texto con el nombre, rango y edad del
                tripulante.
        """
        return f"Soy {self.nombre}, rango {self.rango}, {self.edad} años."