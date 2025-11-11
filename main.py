from funciones import *

# lista de estudiantes
estudiantes = ["Ana", "Luis", "María", "Carlos", "Sofía"]

# Matriz de calificaciones: cada fila es un estudiante,
# cada columna es una materia (Matemáticas, Historia, Ciencias)

calificaciones = [
    [8, 7, 9],   # Ana
    [6, 5, 7],   # Luis
    [9, 9, 10],  # María
    [4, 6, 5],   # Carlos
    [7, 8, 8]    # Sofía
]

# Variable de control
seguir = True

while seguir:
    mostrar_menu()

    opcion = int(input("Ingrese una de las opciones disponibles: ")) # Pedido de la opción
    opcion = validar_rango(opcion, 1, 4) # Validación

    if opcion == 1:
        materia = int(input('''1- Matemáticas | 2- Historia | 3- Ciencias
            Ingrese el número correspondiente de
            la materia deseada: ''')) #Pedido de la materia para listar las notas
        materia = validar_rango(materia, 1, 3) # Validación

        materia -= 1 # Resto 1 para luego usar la variable como índice

        # Listo las notas de la materia indicada
        mostrar_estudiante_por_materia(calificaciones, estudiantes, materia)

    elif opcion == 2:
        nota_mas_baja = buscar_valor_en_matriz(calificaciones, "p") # Busco la nota más baja
        nota_mas_alta = buscar_valor_en_matriz(calificaciones, "g") # y acá la más alta
        
        mostrar_resultado(nota_mas_baja, estudiantes, "baja")
        mostrar_resultado(nota_mas_alta, estudiantes, "alta")

    elif opcion == 3:
        # Saco los promedios de las notas de los estudiantes
        lista_promedios = hacer_promedio_matriz(calificaciones)
        
        # Ordeno los promedios del menor al mayor junto con las otras listas para mantener la sincronización
        ordenar_listas_ascendente(lista_promedios, estudiantes, calificaciones)
        
        # Printeo los promedios
        for i in range(len(lista_promedios)):
            print(f"El promedio de las notas de {estudiantes[i]} "\
                  f"es {lista_promedios[i]}")
            print("-" * 20)

    elif opcion == 4:
        # Confirmación en caso de que se presione 4
        confirmacion = input("¿Está seguro de que desea salir? S/N: ")

        confirmacion = confirmar_eleccion(confirmacion)
        
        if confirmacion == "S":
            seguir = False