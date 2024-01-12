# Importación de un módulo
from Rects import Rects

# Declaración de la clase
class Enemy(Rects):

    # El constructor de esta clase, solicita los valores que requiere su padre y se los manda con super
    def __init__ (self, width, height, position_x, position_y, speed_x, speed_y, color):
        super().__init__(width, height, position_x, position_y, speed_x, speed_y, color)
        self.__reverse = [False, False]

# Función que valida las reversas de los rectángulos
    def validateReverse(self, screen):
        # Formas de reversa para x
        if self._position[0] >= (screen.get_width() - self._dimension[0]):
            self.__reverse[0] = True
        if self._position[0] <= 0:
            self.__reverse[0] = False
        # Formas de reversa para y
        if self._position[1] >= (screen.get_width() - self._dimension[1]):            
            self.__reverse[1] = True
        if self._position[1] <= 0:
            self.__reverse[1] = False
    
# Función que cambia la posición del rectángulo dependiendo de si éste va en reversa o no    
    def changePosition(self, delta_time):
        # Cambio de posición en x dependiendo de si va en reversa o no
        if self.__reverse[0]:
            self._position[0] -= self._speed[0] * delta_time
        else:
            self._position[0] += self._speed[0] * delta_time
        # Cambio de posición en y dependiendo de si va en reversa o no
        if self.__reverse[1]:
            self._position[1] -= self._speed[1] * delta_time
        else:
            self._position[1] += self._speed[1] * delta_time

# Esta función determinará si los enemigos se están moviendo
    def isMovement(self):
        if self._speed[0] != 0 and self._speed[1] != 0:
            return True
        else:
            return False

# GETTERS Y SETTERS
    def setReverse(self, x, y):
        self.__reverse[0] = x
        self.__reverse[1] = y