celsius = float(input("temperatura en °C: "))
print("1. fahrenheit\n2. kelvin")
opcion = int(input("elige opción: "))

match opcion:
    case 1:
        resultado = celsius * 9/5 + 32
        unidad = "°F"
    case 2:
        resultado = celsius + 273.15
        unidad = "K"
    case _:
        resultado = None
        print("opción inválida")

if resultado is not None:
    print("Convertido:", resultado, unidad)