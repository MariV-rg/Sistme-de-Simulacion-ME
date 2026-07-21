from tripulantes.piloto import Piloto
from tripulantes.cientifico import Cientifico
from propulsion.cohete import Cohete
from mision.mision import Mision


def simular_mision_astrox() -> None:
    """Arma una misión de ejemplo y ejecuta su simulación de despegue."""
    print("/// Simulación de Misión AstroX ///\n")

    # Creamos la tripulación (herencia en acción: Piloto y Cientifico
    # comparten presentarse() de Tripulante, pero cada uno tiene sus
    # propios métodos).
    comandante = Piloto("Elena Ríos", 38, "Comandante", horas_de_vuelo=650)
    investigadora = Cientifico("Marco Salas", 45, "Científico Senior",
                                area_investigacion="Geología Planetaria")

    # Creamos el cohete (composición: el Motor se crea dentro de Cohete).
    cohete_principal = Cohete("Halcón-9X", peso_toneladas=500.0,
                               modelo_motor="Raptor-V2", empuje_kn=900.0)

    # Creamos la misión (agregación: recibe el cohete ya construido).
    mision_marte = Mision("Ares-I", "Marte", cohete_principal)

    # Agregamos tripulantes (polimorfismo: el método acepta ambos tipos).
    mision_marte.agregar_tripulante(comandante)
    mision_marte.agregar_tripulante(investigadora)

    print(comandante.presentarse())
    print(investigadora.presentarse())
    print()

    # Ejecutamos la simulación completa.
    mision_marte.simular_despegue()


if __name__ == "__main__":
    simular_mision_astrox()