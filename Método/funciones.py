def imprime(texto):
    print(texto)
def edad(edad:int=0)->int:
    return edad+10
def imprimedos(nom, edad):
    text= nom + str(edad)
    print(text)
imprime("Hola Mundo")
print(edad(25))