# Importacion de las clases
import pygame

# Nombre de la clase, definición del objeto
class Rects():

# Variable estática y privada    
    _rect_number = 0

# Constructor de la clase que recibe como argumentos algunos valores y los asigna a variables que se declaran como privadas
    def __init__(self, width, height, position_x, position_y, speed_x, speed_y, color):    
        Rects._rect_number += 1            
        self._dimension = [width, height]
        self._position = [position_x, position_y]
        self._speed = [speed_x, speed_y]
        self._color = color        
        self._number = Rects._rect_number                     

# Función que dibuja al rectángulo
    def drawRect(self, screen):        
        pygame.draw.rect(screen, self._color, (self._position[0], self._position[1], self._dimension[0], self._dimension[1]))
        print(f"Coordinates (x, y) of rect #{self._number}: {round(self._position[0])}, {round(self._position[1])}")        

# GETTERS Y SETTERS
    def setSpeed(self, x, y):
        self._speed[0] = x
        self._speed[1] = y    

    def setPosition(self, x, y):
        self._position[0] = x
        self._position[1] = y
    
    def setColor(self, color):
        self._color = color

    def getPositionX(self) -> int:
        return self._position[0]

    def getPositionY(self) -> int:
        return self._position[1]

    def getDimensionX(self) -> int:
        return self._dimension[0]

    def getDimensionY(self) -> int:
        return self._dimension[1]    

