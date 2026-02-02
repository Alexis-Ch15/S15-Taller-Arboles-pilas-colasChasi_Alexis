"""
#1.	Verificar si una palabra es palíndromo usando pila
#oso, ojo, reconocer

def es_palindromo(palabra):
    pila = []
    for letra in palabra:
        pila.append(letra)
        reverso = ""
    while len(pila) > 0:
            reverso += pila.pop()
    
    return palabra == reverso

palabra = input("Ingrese una palabra  y le digo si es palindromo: ")
print("la palabra", palabra, " es palindromo ? ",es_palindromo(palabra))


#2.	Invertir una cadena usando pila
def invertir_cadena(cadena):
    pila = []
    for caracter in cadena:
        pila.append(caracter)
    invertirda = ""
    while len(pila) > 0:
        invertirda += pila.pop()
    return invertirda

cadena = input("Ingrese una cadena e caracteres: ")
print("la cadena", cadena, " invertdia:  ",invertir_cadena(cadena))

#3.	Convertir número decimal a binario
def convertir_decimal(decimal):
    pila = []
    while decimal > 0:
        residuo = decimal % 2
        pila.append(str(residuo))
        decimal = decimal // 2
    binario = " "
    while len(pila) > 0:
         binario += pila.pop()
    return binario

decimal= int(input("Ingrese un número decimal: "))
print("El número decimal es:", decimal,"convierta a binario: ",convertir_decimal(decimal))
"""
def evaluar_postfija(expresion):
    pila = []
    for  token in expresion.split(): 
        if token.isdigit():
            pila.append(int(token))
        else:
            a = pila.pop()
            b = pila.pop()
            if token == "+":
                pila.append(b+a)
            elif token == "-":
                pila.append(b-a)
            elif token == "*":
                pila.append(b*a)
            elif token == "/":
                pila.append(b/a)                
    return pila[0]

print("Evaluar postfija: ", evaluar_postfija("3 4 + 2 * 7 /"))
#5.	Eliminar los duplicados de una lista manteniendo el orden usando pila
elementos=[1,2,5,7,8,3,54,24,2]
print("lista original", elementos)
def eliminar_dobles(lista):
    pila = []
    for i in lista:
        if i not in pila:
            pila.append(i)
    return pila

print("Lista sin elementos duplicado",eliminar_dobles(elementos))
operacion = "8+8(4-2)/(4+2)"
def parentesis(operacion):
    pila = []
    for i in operacion:
        if i == "(":
            pila.append(i)
        if i==")":
            if not pila:
                return False
            else:
                pila.pop()
    if not pila:
        return True
    return False

print("la operacion ", operacion, "es", parentesis(operacion) )