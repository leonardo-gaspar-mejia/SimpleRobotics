import SimpleRobotics as sr


def test_all_exports_exist():
    """Comprueba que todos los nombres de __all__ existen."""

    faltantes = [
        nombre for nombre in sr.__all__
        if not hasattr(sr, nombre)
    ]

    assert not faltantes, f"Exportaciones inexistentes: {faltantes}"


def test_all_exports_are_unique():
    """Comprueba que no existan exportaciones duplicadas."""

    assert len(sr.__all__) == len(set(sr.__all__))


def test_no_private_names_are_exported():
    """Comprueba que las funciones privadas no formen parte de la API."""

    privados = [
        nombre for nombre in sr.__all__
        if nombre.startswith("_")
    ]

    assert not privados, f"Funciones privadas exportadas: {privados}"


def test_star_import():
    """Comprueba que la importación global funcione."""

    namespace = {}

    exec("from SimpleRobotics import *", namespace)

    faltantes = [
        nombre for nombre in sr.__all__
        if nombre not in namespace
    ]

    assert not faltantes, f"Importaciones faltantes: {faltantes}"