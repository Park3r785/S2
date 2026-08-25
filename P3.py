"""Supónga que en una reciente elección hubo cuatro candidatos, con identificadores 1, 2, 3, 4. 
Usted habrá de encontrar mediante un programa, 
el número de votos correspondiente a cada candidato y el porcentaje que obtuvo respecto al total de los votantes.
El usuario ingresara los votos de manera desorganizada, tal y como se obtuvieron en la elección, 
el final de datos está representado por un cero. Observe, como ejemplo, la siguiente lista.: 
1 3 1 4 2 2 1 3 1 1 1 3 4 1 2 4 4 0"""

votos = [0, 0, 0, 0]  # Inicializamos una lista para contar los votos de cada candidato
total_votos = 0  # Inicializamos el total de votos
votos_invalidos = 0  # Inicializamos el contador de votos inválidos
while True:
    dato = int(input("Ingrese los votos uno por uno (ingrese 0 para finalizar): "))
    if dato == 0:
        break
    if 1 <= dato <= 4:
        votos[dato - 1] += 1
        total_votos += 1
    else:
        votos_invalid += 1

print("\n--- RESULTADOS DE LA ELECCIÓN ---")
if total_votos == 0:
        print("No se registraron votos válidos.")
else:
    for candidato in range(1, 5):
        porcentaje = (votos[candidato - 1] / total_votos) * 100
        print(f"Candidato {candidato}: {votos[candidato - 1]} votos ({porcentaje:.2f}%)")

    print(f"\nTotal de votos válidos: {total_votos}")
    if votos_invalidos > 0:
        print(f"Votos inválidos ignorados: {votos_invalidos}")