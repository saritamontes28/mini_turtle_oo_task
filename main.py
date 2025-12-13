from mini_turtle_oo import Tortuga

# 1. Crear dos objetos independientes (instancias)
t1 = Tortuga()
t2 = Tortuga()

print("--- Acciones con T1 ---")
t1.adelante(10)

print("\n--- Acciones con T2 ---")
t2.adelante(50)

# 2. Demostración de independencia y encapsulamiento
print("\n--- Verificación de Independencia ---")
print(f"Posición final de t1: {t1.posicion_x}")  # Debe mostrar 10
print(f"Posición final de t2: {t2.posicion_x}")  # Debe mostrar 50

# 3. Reiniciar solo uno
t1.reiniciar()
print(f"Posición t1 después de reiniciar: {t1.posicion_x}")
print(f"Posición t2 sigue intacta: {t2.posicion_x}")
