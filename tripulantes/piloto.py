from tripulantes.tripulante import Tripulante


class Piloto(Tripulante):
    """Representa a un piloto capacitado para comandar lanzamientos.

    Hereda los atributos generales de Tripulante (CA 1.2.1) y añade el
    control de horas de vuelo necesario para evaluar su aptitud para
    una misión.

    Attributes:
        horas_de_vuelo (int): Horas de simulación de vuelo acumuladas.
    """

    horas_de_vuelo: int

    def __init__(self, nombre: str, edad: int, rango: str,
                 horas_de_vuelo: int):
        """Crea una nueva instancia de Piloto.

        Args:
            nombre (str): Nombre completo del piloto.
            edad (int): Edad del piloto en años.
            rango (str): Rango militar o científico del piloto.
            horas_de_vuelo (int): Horas de vuelo iniciales acumuladas.
        """
        # Invoca al constructor del padre (Tripulante) para reutilizar
        # sus atributos generales, en vez de repetirlos aquí.
        super().__init__(nombre, edad, rango)
        self.horas_de_vuelo = horas_de_vuelo

    def pilotar_nave(self) -> str:
        """Pone al piloto al mando de los sistemas de navegación.

        Returns:
            str: Mensaje indicando que el piloto tomó el control.
        """
        return f"{self.nombre} ha tomado el control de los sistemas de navegación."

    def registrar_entrenamiento(self, horas: int) -> None:
        """Acumula nuevas horas de entrenamiento a las ya existentes.

        Args:
            horas (int): Número entero positivo de horas a sumar.
        """
        self.horas_de_vuelo += horas

    def es_apto_para_mision(self) -> bool:
        """Determina si el piloto puede comandar un lanzamiento real.

        Returns:
            bool: True si acumula más de 500 horas de vuelo, False en
                caso contrario.
        """
        return self.horas_de_vuelo > 500