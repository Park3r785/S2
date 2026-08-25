valor_hora = float(input("Ingrese el valor de la hora trabajada: "))
horas_trabajadas = float(input("Ingrese las horas trabajadas por el trabajador: "))
sueldo_bruto = valor_hora * horas_trabajadas
sueldo_neto = sueldo_bruto - sueldo_bruto * 0.05
print(f"El sueldo bruto es: {sueldo_bruto}")
print(f"El descuento es de: {sueldo_bruto * 0.05}")
print(f"El sueldo neto es: {sueldo_neto}")