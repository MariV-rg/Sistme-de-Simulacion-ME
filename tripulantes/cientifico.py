from tripulantes.tripulante import Tripulante


class Cientifico(Tripulante):
    """Representa a un científico asignado a la delegación espacial.

    Hereda los atributos generales de Tripulante (CA 1.3.1) y añade su
    campo de especialización para planificar experimentos en destino.

    Attributes:
        area_investigacion (str): Campo de estudio del científico
            (ej. "Geología Planetaria").
    """

    area_investigacion: str

    def __init__(self, nombre: str, edad: int, rango: str,
                 area_investigacion: str):
        """Crea una nueva instancia de Cientifico.

        Args:
            nombre (str): Nombre completo del científico.
            edad (int): Edad del científico en años.
            rango (str): Rango científico dentro de la agencia.
            area_investigacion (str): Campo de estudio del científico.
        """
        super().__init__(nombre, edad, rango)
        self.area_investigacion = area_investigacion

    def analizar_muestras(self) -> str:
        """Ejecuta la recolección y evaluación de datos en destino.

        Returns:
            str: Mensaje detallando el análisis según su área de
                investigación.
        """
        return (f"{self.nombre} está recolectando y evaluando muestras "
                f"de {self.area_investigacion}.")