class Motor:
    """Representa el motor de propulsión incorporado a un cohete.

    Esta clase existe para ser instanciada dentro de un Cohete
    mediante composición estricta: no tiene sentido ni vida propia
    fuera de un cohete que la contenga.

    Attributes:
        modelo (str): Modelo o designación del motor.
        empuje_kn (float): Potencia de empuje en kilonewtons.
    """

    modelo: str
    empuje_kn: float

    def __init__(self, modelo: str, empuje_kn: float):
        """Crea una nueva instancia de Motor.

        Args:
            modelo (str): Modelo o designación del motor.
            empuje_kn (float): Potencia de empuje en kilonewtons.
        """
        self.modelo = modelo
        self.empuje_kn = empuje_kn

    def encender_propulsor(self) -> str:
        """Enciende el propulsor del motor.

        Returns:
            str: Mensaje confirmando el encendido del motor.
        """
        return f"Motor {self.modelo} encendido, generando {self.empuje_kn} kN de empuje."