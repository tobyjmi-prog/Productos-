productos = [
   {"nombre": "Mouse", "precio": 1500},
   {"nombre": "Teclado", "precio": 3000},
   {"nombre": "Monitor", "precio": 25000},
   {"nombre": "Auriculares", "precio": 1800}
]

def mostrar_productos(lista, numero_maximo):
    """
    Muestra los nombres de los productos
    cuyo precio sea mayor al valor recibido.
    """

    for producto in lista:

        if producto["precio"] > numero_maximo:

            print(producto["nombre"])


mostrar_productos(productos, 2000)


# Se crea una lista llamada productos que contiene diccionarios, lo visto en la cursada
# Cada diccionario representa un producto con nombre y precio
# Tanto lista como numero_maximo son parametros formales
# Los actuales son productos y 2000
# Invocación:mostrar_productos(productos, 2000)
