# Función reciclada
def validar_rango(num: int, 
             start: int, 
             end: int)-> int:
    '''
    Esta función valida un número dentro de un rango deseado.
    
    Parámetro 1: un número entero. |
    Parámetro 2: un número entero. |
    Parámetro 3: un número entero.

    Retorna un número entero.
    '''
    while num < start or num > end:
        num = int(input(f"Error. Ingrese nuevamente un número entre {start} y {end}: "))
    
    return num

def mostrar_menu():
    '''
    La función printea el menú del programa.

    No recibe variables.

    No retorna ningún valor.
    '''

    print('''Gestión de Estudiantes y Calificaciones en Python:
            1- Listar estudiantes por materia.
            2- Listar estudiante con la calificación más alta y más baja.
            3- Listar promedio de las notas de los estudiantes y
               ordenados de menor a mayor.
            4- Salir.
            ''')

def mostrar_estudiante_por_materia(lista1: list,
                                   lista2: list,
                                   colum: int):
    '''
    La función printea el estudiante y la nota de la materia elegida.

    Parámetro 1: la lista de notas. |
    Parámetro 2: la lista de estudiantes. |
    Parámetro 3: el índice (materia).

    No retorna valores.
    '''
    for i in range(len(lista1)):
        print(f"Estudiante: {lista2[i]}")
        print(f"Nota: {lista1[i][colum]}")
        print("-" * 20)

# Función reciclada
def buscar_valor_en_matriz(lista: list,
                           criterio: str)-> list:
    '''
    La función busca el valor más pequeño ('p') o más grande 
    ('g') en una matriz.

    Parámetro 1: una matriz. | 
    Parámetro 2: el criterio de búsqueda.

    Retorna el valor y su posición [valor, fila, columna].
    '''
    valor = lista[0][0]
    for i in range(len(lista)):
        for j in range(len(lista[i])):
            if (criterio == "p") and (lista[i][j] < valor):
                valor = lista[i][j]
                fila = i
                columna = j
            if (criterio == "g") and (lista[i][j] > valor):
                valor = lista[i][j]
                fila = i
                columna = j
    
    return [valor, fila, columna]

def mostrar_resultado(lista_notas: list,
                lista_estudiantes: list,
                p_o_g: str):
    '''
    La función printea el estudiante y la nota de la lista resultado.

    Parámetro 1: una lista. | 
    Parámetro 2: una lista. | 
    Parámetro 3: si se está mostrando el valor más bajo o el más
    alto.

    No retorna valores.
    '''
    print(f"El estudiante con la nota más {p_o_g} es:")
    print(f"Estudiante: {lista_estudiantes[lista_notas[1]]}")
    print(f"Nota: {lista_notas[0]}")
    print("-" * 20)

# Función reciclada
def hacer_promedio_matriz(matriz: list)-> list:
    '''
    La función realiza el promedio de la suma de los enteros
    dentros de las listas dentro de una matriz.

    Parámetro 1: la lista de enteros.

    Retorna una lista con los promedios.
    '''
    lista_promedios = [0] * len(matriz)
    
    for i in range(len(matriz)):
        promedio = 0
        
        for j in range(len(matriz[i])):
            promedio += matriz[i][j]

        resultado = promedio / len(matriz[i])
        lista_promedios[i] = resultado

    return lista_promedios

# Función reciclada
def ordenar_listas_ascendente(lista_principal: list,
               lista_secundaria: list,
               lista_terciaria: list):
    '''
    La función realiza el ordenamiento de 3 listas paralelas.

    Parámetro 1: la lista principal que se toma para el criterio 
    de ordenamiento. | 
    Parámetro 2: la lista secundaria. |
    Parámetro 3: la última lista.

    No retorna valores.
    '''
    for i in range(len(lista_principal) - 1):
        for j in range(i + 1, len(lista_principal)):
            if lista_principal[i] > lista_principal[j]:
            
                aux_principal = lista_principal[i]
                lista_principal[i] = lista_principal[j]
                lista_principal[j] = aux_principal

                aux_secundario = lista_secundaria[i]
                lista_secundaria[i] = lista_secundaria[j]
                lista_secundaria[j] = aux_secundario

                aux_terciario = lista_terciaria[i]
                lista_terciaria[i] = lista_terciaria[j]
                lista_terciaria[j] = aux_terciario

def confirmar_eleccion(rps: str)-> str:
    '''
    Esta función realiza la validación de la elección del usuario.

    Parámetro: la elección del usuario (S|N).

    Retorna la elección validada.
    '''

    while rps != "S" and rps != "N":
            rps = input("Error. Escriba 'S' para confirmar "\
                        "o 'N' para volver al menú principal: ")
    
    return rps