# Nivel 1

## def array_rotation_detector(arr1: list, arr2: list) -> bool:

- Duplicar lista original (arr1)
- Guardar el tamanho de la lista original (arr1) en size
- La lista rotada (arr2) para que sea rotacion debe ser del mismo tamanho que la lista original. Si tienen distinto tamanho, retornar Falso
- Si alguna de las dos listas tiene tamanho cero. Retornar Falso
- Voy a recorrer la lista duplicada desde la posicion 0 hasta la ultima posicion con una longitud de tamanho size
- Si en alguno de esos slices la lista coincide con arr2, entonces es una rotacion y retorno True

for i in range(len(duplicated)):
	if duplicated[i:i + size] == arr2:
		return True
return False

## def constellation_mapper(stars: list[tuple[int, int]], dim: int) -> list[str]:

- Crear lista de strings vacia para guardar las cadenas (filas de la matriz de salida)
- Crear una matriz vacia (lista de listas)
- Inicializar la lista de listas con valor 0 (0 no tiene estrellas, 1 si tiene estrellas)
- Recorrer la lista de tuplas y grabar en la matriz un 1 para esos puntos
- Usar try-except para tuplas fuera del rango valido de dim
- Recorrer la matriz e ir armando la cadena para cada fila y agregando a la lista de salida
- Retornar la lista de salida

# Nivel 2

## def list_intersection_finder(lists: list[list[int]]) -> list[int]:

- Transformo la lista de listas a una lista de conjuntos
- Creo un conjunto vacio para llenar la interseccion de todas las listas que ahora son conjuntos
- Inicializo el conjunto vacio con el primer conjunto de la lista de conjuntos
- Recorro la lista de conjuntos y voy intersectando cada conjunto
- Retorno el conjunto final convertido en lista

## def merge_sorted_lists(lists: list[list[int]]) -> list[int]:

- Inicializo la lista result como vacia
- Si la lista de listas ordenadas esta vacia, devuelvo lista vacia
- Mientras la lista de listas tenga al menos una lista no vacia, a result le voy a insertar el menor numero de todas las listas
- Cuando obtengo el menor numero de todas las listas, elimino ese numero de la lista. Para ello recorro cada lista, valido que tenga elementos y valido si su primer elemento es menor que el minimo, en ese caso es el nuevo minimo. Debo guardar el indice de esa lista, para accederla y el valor min de esa lista (uso el metodo remove para eliminar por valor, primer valor encontrado)

# Nivel 3

## def palindrome_partitioner(s: str) -> int:

- Defino la funcion is_palindrome usando slices
- Inicializo el menor numero de cortes (best) como el maximo numero de cortes (size - 1)
- La funcion es recursiva, caso base si str es palindrome retorno 0 (costo cero)
- Si no es palindrome, empiezo a recorrer todas las subcadenas de tamanho 1,2,3, ... n-1, calculando el costo a futuro de cortar el resto de la cadena + 1 que es el costo del corte de la subcadena actual. Debo guardar el costo minimo de cada recorrido subcadenico y comparar con best si alguna subcadena es menor que best, actualizar best a ese minimo.
- Retornar best

## def package_dependency_resolver(packages: dict[str, list[str]]) -> list[str]:

- Crear una lista vacia de paquetes que se pueden instalar (independents)
- Inicializar esa lista recorriendo una copia diccionario y selecionando las claves donde el valor es la []. Significa que no tienen dependencia. Borrar del diccionario esa key. Por eso se recorre con la copia porque vamos a alterar el diccionario dentro del for
- Ordenar independents
- Si independents es vacio, retornar []. No se puede instalar nada
- Hacemos un while sobre el diccionario de dependencias, mientra tenga valores, porque en la medida que encontremos paquetes que puedan instalarse vamos a ir eliminando elementos del diccionario
- Usamos una lista temporal para ordenar los paquetes que puedan instalarse en cada ciclo alfabeticamente. Luego anexo a la lista de independientes y elimino del diccionario. Tambien recorro una copia para poder eliminar elementos del diccionario dentro del for
- Uso una bandera para que el for siga iterando mientras pueda instalar paquetes, cuando deje de instalar, salgo del for.

# Nivel 4

## def sliding_window_maximum(nums: list[int], k: int) -> list[int]:

- Defino una funcion get_max para obtener el maximo elemento de una lista
- Valido si el tamanho de la ventana es 0 o es mayor que el tamanho de la lista original. En ese caso retorno lista vacia
- Voy armando las ventanas validas hasta el final. Cada ventana es una lista
- Para cada ventan valida tomo el maximo y lo grabo en una lista de maximos
- Retorno la lista de maximos