from propulsion.cohete import Cohete
from tripulantes.tripulante import Tripulante
from tripulantes.piloto import Piloto
from tripulantes.cientifico import Cientifico


class Mision:
    """Articula un cohete y una tripulación bajo un nombre clave.

    A diferencia de Cohete-Motor (composición), aquí se usa
    agregación (CA 3.1.2): la Mision recibe un Cohete ya construido
    desde afuera. Si la misión se cancela, el cohete sigue existiendo
    de forma independiente.

    Attributes:
        nombre_clave (str): Nombre clave de la misión.
        destino (str): Destino de la misión (ej. "Marte").
        cohete (Cohete): Cohete asignado a la misión.
        tripulantes (list[Tripulante]): Lista de tripulantes asignados.
    """

    nombre_clave: str
    destino: str
    cohete: Cohete
    tripulantes: list[Tripulante]

    def __init__(self, nombre_clave: str, destino: str, cohete: Cohete):
        """Crea una nueva instancia de Mision.

        Args:
            nombre_clave (str): Nombre clave de la misión.
            destino (str): Destino de la misión.
            cohete (Cohete): Cohete ya construido que se asigna a la
                misión (agregación, no composición).
        """
        self.nombre_clave = nombre_clave
        self.destino = destino
        self.cohete = cohete
        # La lista inicia vacía por requerimiento (CA 3.1.3).
        self.tripulantes = []

    def agregar_tripulante(self, tripulante: Tripulante) -> None:
        """Agrega un tripulante a la misión.

        Gracias al polimorfismo, este método acepta tanto objetos
        Piloto como Cientifico, ya que ambos son subtipos de
        Tripulante (CA 3.1.4).

        Args:
            tripulante (Tripulante): Piloto o Cientifico a incorporar.
        """
        self.tripulantes.append(tripulante)

    def simular_despegue(self) -> bool:
        """Ejecuta la simulación completa de viabilidad del despegue.

        Verifica cohete y tripulación asignados, busca un piloto apto,
        valida la aceleración física y, si todo es correcto, ejecuta
        el flujo de despegue (CA 3.2.1 a CA 3.2.4).

        Returns:
            bool: True si el despegue se ejecuta con éxito, False si
                se aborta en cualquiera de las validaciones.
        """
        # CA 3.2.1: verifica cohete y tripulación no vacía.
        if self.cohete is None or len(self.tripulantes) == 0:
            print("ERROR: La misión no cuenta con cohete o tripulación asignada.")
            return False

        # CA 3.2.2: busca al menos un piloto apto en la tripulación.
        piloto_apto = False
        for tripulante in self.tripulantes:
            if isinstance(tripulante, Piloto) and tripulante.es_apto_para_mision():
                piloto_apto = True
                break

        if not piloto_apto:
            print("ERROR: No se encontró ningún piloto apto para la misión.")
            return False

        # CA 3.2.3: valida la aceleración física del cohete.
        aceleracion = self.cohete.calcular_aceleracion_estimada()
        if aceleracion < 1.5:
            print(f"ALERTA: El cohete es demasiado pesado para despegar (aceleración: {aceleracion:.2f} m/s2).")
            return False

        # CA 3.2.4: todas las validaciones pasaron, se ejecuta el despegue.
        print(self.cohete.motor.encender_propulsor())
        for tripulante in self.tripulantes:
            if isinstance(tripulante, Piloto):
                print(tripulante.pilotar_nave())
            elif isinstance(tripulante, Cientifico):
                print(tripulante.analizar_muestras())

        print(f"Despegue de la misión {self.nombre_clave} hacia {self.destino} exitoso.")
        return True