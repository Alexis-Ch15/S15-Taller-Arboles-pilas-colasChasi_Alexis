#1.	Simular una cola de atención

from collections import deque
def simular_cola():
    cola = deque()
    cola.append("Alexis")
    cola.append("Leo")
    cola.append("Andres")

    while len(cola) > 0:
        persona = cola.popleft()
        print("Atendiendo a: " , persona)

simular_cola()
#2.	Simular una cola de atención ingresada por el usuario
def otra_persona():
    cola= deque()
    n= int(input("ingrese el numero de personas a agregar: "))
    for i in range(n):
        agregar = input("Ingrese el nombre: ")
        cola.append(agregar)
    while len (cola) > 0:
        persona= cola.popleft()
        print("Atendido por: ", persona)
otra_persona()
#3.	Verificar si dos colas tienen el mismo contenido
def verificar_colas(cola1,cola2):
    if len(cola1) != len(cola2):
        return False
    while len(cola1) > 0:
        if cola1.popleft() != cola2.popleft():
            return False    
    return True

cola1 = deque([1,2,3,4,5])
cola2 = deque([1,2,3,4,5])
print("Verificando colas ...", verificar_colas(cola1, cola2))

#4.	Invertir el orden de una cola
def invertir_cola(cola):
    pila = []
    for i in cola:
        pila.append(i)
    cola = []
    while len(pila) > 0:
        cola.append(pila.pop())
    return cola
cola= deque([2,3,1,35])

print("COla original: ", cola)
print("la cola invertida es: ", invertir_cola(cola))

#5.	Mostrar los elementos sin eliminarlos
def mostrar_cola(cola):
    n=len(cola)
    while n > 0:
        new =cola.popleft()
        cola.append(new)
        print("recorrer la cola", new)
        n-=1
print(mostrar_cola(cola))