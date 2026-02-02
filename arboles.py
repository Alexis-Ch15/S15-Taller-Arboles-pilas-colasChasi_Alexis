from collections import deque

#1.	Recorrer el siguiente árbol por profundidad
arbol = {
    "valor" : "A",
    "izquierda":{
                "valor": "B",
                "izquierda" :{"valor": "D","izquierda": None,"derecha" : None},
                "derecha" :{"valor": "E","izquierda": None,"derecha" : None},

                },
    "derecha" : {"valor": "C", "izquierda": None,"derecha" : None}
}

print("Recorrido Inorden")
def inorden(nodo):
    if nodo is not None:
        inorden(nodo["izquierda"])
        print(nodo["valor"], end=" ")
        inorden(nodo["derecha"])
inorden(arbol)
print("\nRecorrido Preorden")
def preorden(nodo):
    if nodo is not None:
        print(nodo["valor"], end=" ")
        preorden(nodo["izquierda"])
        preorden(nodo["derecha"])
preorden(arbol)
print("\nRecorrido Postorden")
def postorden(nodo):
    if nodo is not None:
        postorden(nodo["izquierda"])
        postorden(nodo["derecha"])
        print(nodo["valor"], end=" ")
postorden(arbol)

#Recorrido por anchura(niveles)(BFS)
print("\nRecorrido en anchura")
def recorrido_niveles(nodo):
    if nodo is None:
        return
    cola=[nodo]

    while cola:
        actual = cola.pop(0)
        print(actual["valor"],end=" ")

        if actual["izquierda"] is not None:
            cola.append(actual["izquierda"])
        if actual["derecha"] is not None:
            cola.append(actual["derecha"])
    return cola
recorrido_niveles(arbol)    

#1.	Recorrer el siguiente árbol por anchura
#2.	Recorrer el siguiente árbol por profundidad

arbol1 = {
    "valor": "A",
    "izquierda": {
        "valor": "B",
        "izquierda": {
            "valor": "D",
            "izquierda": { "valor": "G", "izquierda": None, "derecha": None },
            "derecha": {
                "valor": "H",
                "izquierda": { "valor": "K", "izquierda": None, "derecha": None },
                "derecha": { "valor": "L", "izquierda": None, "derecha": None }
            }
        },
        "derecha": None
    },
    "derecha": {
        "valor": "C",
        "izquierda": {
            "valor": "E",
            "izquierda": None,
            "derecha": { "valor": "I", "izquierda": None, "derecha": None }
        },
        "derecha": {
            "valor": "F",
            "izquierda": None,
            "derecha": {
                "valor": "J",
                "izquierda": None,
                "derecha": { "valor": "M", "izquierda": None, "derecha": None }
            }
        }
    }
}

print("\nRecorrido Inorden")
inorden(arbol1)
print("\nRecorrido Preorden")
preorden(arbol1)
print("\nRecorrido Postorden")
postorden(arbol1)
print("\nRecorrido en anchura")
recorrido_niveles(arbol1)
#3.	Recorrer el siguiente árbol por profundidad
arbol2 = {
    "valor": 20,
    "izquierda": {"valor": 13,"izquierda": {"valor": 9,"izquierda": {"valor": 6,"izquierda": None,"derecha": None},
                                                        "derecha": {"valor": 10,"izquierda": None,"derecha": None}},
                                "derecha": {"valor": 18,"izquierda": {"valor": 14,"izquierda": None,"derecha": None},
                                                        "derecha": {"valor": 17,"izquierda": None,"derecha": None}}},
    "derecha": {"valor": 32,"izquierda": {"valor": 26,"izquierda": {"valor": 24,"izquierda": None,"derecha": None},
                                                        "derecha": {"valor": 29,"izquierda": None,"derecha": None}},
                                "derecha": {"valor": 36,"izquierda": {"valor": 34,"izquierda": None,"derecha": None},
                                                        "derecha": {"valor": 40,"izquierda": None,"derecha": None}}}}


print("\nRecorrido Inorden")
inorden(arbol2)
print("\nRecorrido Preorden")
preorden(arbol2)
print("\nRecorrido Postorden")
postorden(arbol2)
print("\nRecorrido en anchura")
recorrido_niveles(arbol2)

def recorrido_niveles_lista(raiz):
    resultado = []
    if raiz is None:
        return resultado
    cola = deque([raiz])
    while cola:
        nodo = cola.popleft()
        resultado.append(nodo["valor"])
        if nodo["izquierda"] is not None:
            cola.append(nodo["izquierda"])
        if nodo["derecha"] is not None:
            cola.append(nodo["derecha"])
    return resultado

print("\nLista con los valores en orden de niveles\n",recorrido_niveles_lista(arbol1))

from collections import deque

def recorrido_niveles_por_nivel(raiz):
    niveles = []
    if raiz is None:
        return niveles
    cola = deque([raiz])
    while cola:
        tam_nivel = len(cola)
        nivel_actual = []
        for _ in range(tam_nivel):
            nodo = cola.popleft()
            nivel_actual.append(nodo["valor"])
            if nodo["izquierda"] is not None:
                cola.append(nodo["izquierda"])
            if nodo["derecha"] is not None:
                cola.append(nodo["derecha"])
        niveles.append(nivel_actual)
    return niveles
print("Separar de niveles\n",recorrido_niveles_por_nivel(arbol1))

# Ejemplo de una estructura de árbol compatible:


def contar_nodos(nodo):
    if nodo is None:
        return 0
    return 1 + contar_nodos(nodo["izquierda"]) + contar_nodos(nodo["derecha"])
print("Cantidad de nodos:", contar_nodos(arbol))

arbol3 = {
    "valor": "Nodo A",
    "izquierda": {
        "valor": "Nodo B",
        "izquierda": None,
        "derecha": None
    },
    "derecha": {
        "valor": "Nodo C",
        "izquierda": None,
        "derecha": None
    }
}

def contar_nodos(nodo):
    if nodo is None:
        print("No hay nodo")
        return 0
    print(f"Nodo: {nodo['valor']}")  
    conteo_izquierda = contar_nodos(nodo["izquierda"])
    conteo_derecha = contar_nodos(nodo["derecha"])
    total_actual = 1 + conteo_izquierda + conteo_derecha
    print(f"Nodo {nodo['valor']} tiene: {total_actual}")
    return total_actual


print("Cantidad total de nodos:", contar_nodos(arbol))

nNodos =len( recorrido_niveles_lista(arbol))
print("La cantidad de nodos que existe es:",nNodos)

def recorrido_niveles_lista2(raiz):
    resultado = []
    if raiz is None:
        return resultado
    cola = deque([raiz])
    while cola:
        nodo = cola.popleft()
        resultado.append(nodo["valor"])
        if nodo["valor"] == "A":
            return True
        if nodo["izquierda"] is not None:
            cola.append(nodo["izquierda"])
        if nodo["izquierda"] == "A":
            return True
        if nodo["derecha"] is not None:
            cola.append(nodo["derecha"])
        if nodo["derecha"] == "A":
            return True
    return False
print("El Nodo A existe:" ,recorrido_niveles_lista2(arbol))

print("La altura del arbol del arbol",recorrido_niveles_por_nivel(arbol),"es de:",len(recorrido_niveles_por_nivel(arbol)))

#COmprobar si un arboles completo

def es_arbol_completo(raiz):
    if raiz is None:
        return True

    cola = deque()
    cola.append((raiz, 0))
    indices = []

    while cola:
        nodo, indice = cola.popleft()
        indices.append(indice)

        if nodo["izquierda"] is not None:
            cola.append((nodo["izquierda"], 2 * indice + 1))

        if nodo["derecha"] is not None:
            cola.append((nodo["derecha"], 2 * indice + 2))

    return max(indices) == len(indices) - 1
print("El arbol es completo: ", es_arbol_completo(arbol))

#COnvertir un arbol a una lista indexada
def arbol_a_lista_indexada(raiz):
    if raiz is None:
        return []

    cola = deque()
    cola.append((raiz, 0))
    elementos = {}

    while cola:
        nodo, indice = cola.popleft()
        elementos[indice] = nodo["valor"]

        if nodo["izquierda"] is not None:
            cola.append((nodo["izquierda"], 2 * indice + 1))

        if nodo["derecha"] is not None:
            cola.append((nodo["derecha"], 2 * indice + 2))

    tamaño = max(elementos.keys()) + 1
    lista = [None] * tamaño

    for i, v in elementos.items():
        lista[i] = v

    return lista

print(arbol_a_lista_indexada(arbol))