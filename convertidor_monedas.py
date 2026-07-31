cantidad = float(input("Cantidad en mxn: "))
print("Monedas: 1.usd 2.eur 3.thb 4.jpy 5.krw 6.aud 7.pen 8.cad 9.ves 10.ars")
opcion = int(input("Elige opción: "))

match opcion:
    case 1:
        resultado = cantidad / 16.5
        moneda = "usd"
        print("conversion", resultado , moneda )
    case 2:
        resultado = cantidad / 18.0
        moneda = "eur"
        print("conversion", resultado , moneda )
    case 3:
        resultado = cantidad / 0.45
        moneda = "thb"
        print("conversion", resultado , moneda )
    case 4:
        resultado = cantidad / 0.12
        moneda = "jpy"
        print("conversion", resultado , moneda )
    case 5:
        resultado = cantidad / 0.013
        moneda = "krw"
        print("conversion", resultado , moneda )
    case 6:
        resultado = cantidad / 11.5
        moneda = "aud"
        print("conversion", resultado , moneda )
    case 7:
        resultado = cantidad / 2.8
        moneda = "pen"
        print("conversion", resultado , moneda )
    case 8:
        resultado = cantidad / 8.2
        moneda = "cad"
        print("conversion", resultado , moneda )
    case 9:
        resultado = cantidad / 0.0023
        moneda = "ves"
        print("conversion", resultado , moneda )
    case 10:
        resultado = cantidad / 0.046
        moneda = "ars"
        print("conversion", resultado , moneda )
    case _:
        print("Opción no válida")
        resultado = None
   