# Problema 5: Cálculo de horas laborales semanales

def calcular_horas(horas):
    return sum(horas)


# Matriz para almacenar los datos de cuatro recursos
recursos = []

dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]

print("CALCULO DE HORAS LABORALES SEMANALES")

for i in range(4):
    print("\nRecurso", i + 1)

    nombre = input("Ingrese el nombre del recurso: ")

    horas = []

    for dia in dias:
        while True:
            try:
                cantidad = float(input("Horas trabajadas el " + dia + ": "))
                if cantidad < 0:
                    print("Ingrese un número positivo.")
                else:
                    horas.append(cantidad)
                    break
            except ValueError:
                print("Ingrese un valor numérico válido.")

    recursos.append([nombre] + horas)


# Mostrar resultados
print("\n--- RESULTADOS SEMANALES ---")

for recurso in recursos:
    nombre = recurso[0]
    horas = recurso[1:]

    total = calcular_horas(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    print("\nNombre:", nombre)
    print("Total de horas:", total)
    print("Clasificación:", clasificacion)
input("\nPresione Enter para cerrar el programa...")
