from mini_turtle_oo import Tortuga  #

# Crear dos objetos independientes (t1 y t2)
t1 = Tortuga()  #
t2 = Tortuga()  #

print("--- Moviendo t1 ---")
t1.adelante(10)

print("\n--- Moviendo t2 ---")
t2.adelante(50) 

# Demostración de independencia y encapsulamiento
print(f"\nPosición final de t1: {t1.posicion_x}") # Debe ser 10
print(f"Posición final de t2: {t2.posicion_x}") # Debe ser 50
