def CountingSort (arr, tam, colum, n, maximo):
    
    #Orden basado en colum

    C = [0]*tam # Indices
    B = [0]*(n + 1) # Celda para letra falsa

    minimo = ord ("a") - 1 # Caracter imaginario

    for i in arr: # Genera cuenta
        letra = ord (i [colum]) - minimo if colum < len (i) else 0 # Obtiene la letra en la columna sino, entonces 0
        
        B [letra] += 1 # Cambia la posicion

    for j in range (len (B) - 1): # Acumula cuenta
        B [j + 1] += B [j] # Incrementa al arreglo B en + 1

    for i in reversed (arr): # Iteracon inversa
        letra = ord (i [colum]) - minimo if colum < len (i) else 0 # Indice de la letra, de la palabra en turno

        C [B [letra] - 1] = i # Asigna a i
        B [letra] -= 1 # Cambia la posicion

    return C # Regresa el arreglo C

def RadixSort (arr, MaxColum = None):

    # Comienza a clasificar
    if not MaxColum: # Sino se cumple
        MaxColum = len (max (arr, key = len)) # Cambia la longuitud maxima

    for col in range (MaxColum - 1, - 1, - 1): # Maximo - 1, Maximo - 2, Maximo - 3, ... 0
        arr = CountingSort (arr, len (arr), col, 255, MaxColum) # Llama a la funcion, pasandole el arreglo, en la columna, con codigo, en la posicion maxima

    return arr # Regresa el arreglo

lista = ["Juan", "Jose Luis", "Maria", "Francisco", "Guadalupe", "Daniela", "Juana", "Antonio", "Jesus", "Alejandro", "Manuel", "Fernando"]

print ("\n>>> RADIX SORT LEXICOGRAFICO<<<\n")

print ("\nLista Desordenada")
print (lista) # Imprime el arreglo

print ("\nLista Ordenada")
print (RadixSort (lista)) # Llama a la funcion, le pasa la lista y la imprime ordenada

print ("")