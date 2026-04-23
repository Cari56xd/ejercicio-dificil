print("=== CLIENTE 1 ===")
oppcion1 = input("Desea comida? (si/no): ").strip().lower()
precio_total = 0
tamano = "nada"
bebida = "nada"

if oppcion1 == "si":
    tamano = input("¿Que tamaño? (chico/mediano/grande): ").strip().lower()
    if tamano == "chico":
        precio_total += 1500
    elif tamano == "mediano":
        precio_total += 2500
    elif tamano == "grande":
        precio_total += 3500
    else:
        precio_total += 2500
        print("Advertencia, tamaño no reconocido, se cobra precio estándar.")
else:
    print("No se cobra comida.")

B_opcion = input("Desea bebida? (si/no): ").strip().lower()
if B_opcion == "si":
    bebida = input("caliente o fria?: ").strip().lower()
    if bebida == "caliente":
        precio_total += 1000
    elif bebida == "fria":
        precio_total += 800
    else:
        precio_total += 800
        print("Advertencia, tipo no reconocido, se cobra precio estándar.")
else:
    print("No se cobra bebida.")

print("Subtotal cliente 1: ", precio_total)


print("=== CLIENTE 2 ===")

oppcion2 = input("Desea comida? (si/no): ").strip().lower()
precio_total2 = 0
tamano2 = "nada"
bebida2 = "nada"

if oppcion2 == "si":
    tamano2 = input("¿Que tamaño? (chico/mediano/grande): ").strip().lower()
    if tamano2 == "chico":
        precio_total2 += 1500
    elif tamano2 == "mediano":
        precio_total2 += 2500
    elif tamano2 == "grande":
        precio_total2 += 3500
    else:
        precio_total2 += 2500
        print("Advertencia, tamaño no reconocido, se cobra precio estándar.")
else:
    print("No se cobra comida.")

B_opcion2 = input("Desea bebida? (si/no): ").strip().lower()
if B_opcion2 == "si":
    bebida2 = input("caliente o fria?: ").strip().lower()
    if bebida2 == "caliente":
        precio_total2 += 1000
    elif bebida2 == "fria":
        precio_total2 += 800
    else:
        precio_total2 += 800
        print("Advertencia, tipo no reconocido, se cobra precio estándar.")
else:
    print("No se cobra bebida.")

print("Subtotal cliente 2: ", precio_total2)


print("=== TOTAL DEL TURNO ===")
total = precio_total + precio_total2
print("Total: ", total)

if total > 8000:
    print("¡Turno de alto consumo! Total supera los $8000.")