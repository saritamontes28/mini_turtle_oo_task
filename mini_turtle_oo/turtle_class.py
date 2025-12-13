class Tortuga:
    def __init__(self):
        # El estado es un atributo de instancia, inicializado en 0
        self.posicion_x = 0  #

    def adelante(self, distancia):
        # Los métodos manipulan el estado exclusivamente con self.posicion_x
        self.posicion_x += distancia  #
        print(f"Tortuga movida adelante. Posición actual: {self.posicion_x}")

    def abajo(self, distancia):
        print(f"Tortuga movida abajo {distancia}")

    def reiniciar(self):
        # Elimina variables globales; usa el atributo de la clase
        self.posicion_x = 0  #
        print("Tortuga reiniciada a la posición 0.")
