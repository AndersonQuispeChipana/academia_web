
from src.datos import matriculas, unidades


def mostrar_unidades(estudiante: str):
    print(f"\nUnidades didacticas disponibles para {estudiante}:")
    for i, unidad in enumerate(unidades, start=1):
        print(f"{i}. {unidad}")


def registrar_matricula(estudiante: str):
    mostrar_unidades(estudiante)

    seleccion = input(
        "\nIngresa los numeros de las unidades separados por coma: "
    )

    try:
        numeros = [int(x.strip()) for x in seleccion.split(",")]

        if not numeros or any(n < 1 or n > len(unidades) for n in numeros):
            print("Seleccion no valida.")
            return

        seleccionadas = list(dict.fromkeys(
            unidades[n - 1] for n in numeros
        ))

        matriculas[estudiante] = seleccionadas

        print("\nMatricula registrada correctamente.")
        print("Unidades matriculadas:", seleccionadas)

    except ValueError:
        print("Error: ingresa solamente numeros.")
