from propulsion.motor import Motor


class Cohete:
    """Representa el cohete que transportará a la tripulación.

    Aplica composición estricta con Motor (CA 2.1.3): el propio
    constructor del Cohete crea su Motor internamente, por lo que si
    el cohete se elimina de memoria, su motor muere con él. Por eso
    Cohete NO recibe un objeto Motor ya creado, sino los datos crudos
    para construirlo él mismo.

    Attributes:
        nombre (str): Nombre identificador del cohete.
        peso_toneladas (float): Peso total del cohete en toneladas.
        motor (Motor): Motor instanciado internamente por el cohete.
    """

    nombre: str
    peso_toneladas: float
    motor: Motor

    def __init__(self, nombre: str, peso_toneladas: float,
                 modelo_motor: str, empuje_kn: float):
        """Crea una nueva instancia de Cohete junto con su Motor.

        Args:
            nombre (str): Nombre identificador del cohete.
            peso_toneladas (float): Peso total del cohete en toneladas.
            modelo_motor (str): Modelo del motor a instanciar.
            empuje_kn (float): Empuje en kilonewtons del motor a
                instanciar.
        """
        self.nombre = nombre
        self.peso_toneladas = peso_toneladas
        # Composición: el Motor nace aquí dentro, no se recibe ya
        # construido desde afuera.
        self.motor = Motor(modelo_motor, empuje_kn)

    def calcular_aceleracion_estimada(self) -> float:
        """Calcula la aceleración estimada del cohete.

        Divide el empuje del motor (kN) entre el peso del cohete (T),
        siguiendo la fórmula física definida en la HU 2.1.

        Returns:
            float: Aceleración estimada resultante.
        """
        return self.motor.empuje_kn / self.peso_toneladas