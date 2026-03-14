def calcular_total (precio,cantidad):
    total_pago = precio * cantidad
    return total_pago
print("Bienvenido al sistema de compra")
nombre_cliente = input("Ingrese el nombre del cliente: ")

while True:
    producto = input("Ingrese el nombre del producto:")
    p = float(input(f"Ingrese el precio de {producto}: "))
    c = float(input(f"¿Cuántas unidades lleva?: "))

    total_final = calcular_total(p, c)
    print(f"\nFactura para: {nombre_cliente}")
    print(f"El total a pagar por {producto} es: ${total_final}")

    opcion = input("\n¿Desea realizar otra compra? (SI/NO): ")

    if opcion.upper() == "SI":
       print(f"\nNueva compra para {nombre_cliente}")
       pass
    else: 
        print(f"\nGracias por usar nuestro sistema,{nombre_cliente}. ¡Vuelva pronto!")
        break