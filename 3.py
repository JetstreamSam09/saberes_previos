# 3. Dadas las 3 notas de un aprendiz, calcule la definitiva de la asignatura.

nota1 = float(input("Ingrese la primera nota: "))
nota2 = float(input("Ingrese la segunda nota: "))
nota3 = float(input("Ingrese la tercera nota: "))

definitiva = (nota1 + nota2 + nota3) / 3

print("\n--- Resultado ---")
print(f"La nota definitiva del aprendiz es: {definitiva:.2f}")