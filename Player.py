# Importación de la librería de pygame
import pygame

# Importación de la clase padre, se debe especificar el nombre del archivo y lo que se va a importar
from Rects import Rects

# Declaración de la clase
class Player(Rects):

# El constructor de esta clase, solicita los valores que requiere su padre y se los manda con super
    def __init__ (self, width, height, position_x, position_y, speed_x, speed_y, color):
        super().__init__(width, height, position_x, position_y, speed_x, speed_y, color)

# Función que cambia la posición del rectángulo
    def changePosition(self, delta_time, screen, x_y):
        # Cambio de posición en X y en Y hacia atras
        if (self._position[x_y] > 0) and (self._position[x_y] <= screen.get_width() - self._dimension[x_y]):
            self._position[x_y] += self._speed[x_y] * delta_time        
        else:
            if (self._position[x_y] <= 0):
                self._position[x_y] = 1
            else:
                self._position[x_y] = screen.get_width() - self._dimension[x_y] - 1
              

# Función que analiza si existe una colisión de un rectángulo con los demás
    def isCollition(self, position_enemy, dimension_enemy, x_y):
        # Verificar colisión por la izquierda o por arriba, es decir toma en cuenta solo su posicion
        if (self._position[x_y] >= position_enemy) and (self._position[x_y] <= (position_enemy + dimension_enemy)):            
            return True        
        # Verificar colisión por la derecha o por debajo, es decir , toma en cuenta su posición y su dimensión
        elif ((self._position[x_y] + self._dimension[x_y]) >= position_enemy) and ((self._position[x_y] + self._dimension[x_y]) <= (position_enemy + dimension_enemy)):
            return True
        # Por si no se ha producido una colisión, entonces, se va a retornar False
        else:
            return False

    def setSpeedX(self, speed):
        self._speed[0] = speed

    def setSpeedY(self, speed):
        self._speed[1] = speed