# Importación de bibliotecas
import pygame, sys, random
from time import sleep
#import uuid

# Nombre de la clase, definición del objeto
class Rect:

# Variable estática y privada    
    __rect_number = 0

# Constructor de la clase que recibe como argumentos algunos valores y los asigna a variables que se declaran como privadas
    def __init__(self, width, height, x, y, speed_x, speed_y, color):    
        Rect.__rect_number += 1    
        self.__reverse = [False, False]
        self.__dimension = [width, height]
        self.__position = [x, y]
        self.__speed = [speed_x, speed_y]
        self.__color = color        
        self.__number = Rect.__rect_number             
        #self.__id = uuid.

# Función que valida las reversas de los rectángulos
    def validateReverse(self, screen):
        # Formas de reversa para x
        if self.__position[0] >= (screen.get_width() - self.__dimension[0]):
            self.__reverse[0] = True
        if self.__position[0] <= 0:
            self.__reverse[0] = False
        # Formas de reversa para y
        if self.__position[1] >= (screen.get_height() - self.__dimension[1]):            
            self.__reverse[1] = True
        if self.__position[1] <= 0:
            self.__reverse[1] = False
    
# Función que cambia la posición del rectángulo dependiendo de si éste va en reversa o no    
    def changePosition(self, delta_time):
        # Cambio de posición en x dependiendo de si va en reversa o no
        if self.__reverse[0]:
            self.__position[0] -= self.__speed[0] * delta_time
        else:
            self.__position[0] += self.__speed[0] * delta_time
        # Cambio de posición en y dependiendo de si va en reversa o no
        if self.__reverse[1]:
            self.__position[1] -= self.__speed[1] * delta_time
        else:
            self.__position[1] += self.__speed[1] * delta_time

# Función que dibuja al rectángulo
    def drawRect(self, screen):        
        pygame.draw.rect(screen, self.__color, (self.__position[0], self.__position[1], self.__dimension[0], self.__dimension[1]))
        print(f"Coordinates (x, y) of rect #{self.__number}: {round(self.__position[0])}, {round(self.__position[1])}")        

# Función que analiza si existe una colisión de un rectángulo con los demás
    def isCollitionX(self, position_enemy, dimension_enemy):
        # Verificar colisión por la izquierda
        if (self.__position[0] >= position_enemy) and (self.__position[0] <= (position_enemy + dimension_enemy)):            
            return True        
        # Verificar colisión por la derecha
        elif ((self.__position[0] + self.__dimension[0]) >= position_enemy) and ((self.__position[0] + self.__dimension[0]) <= (position_enemy + dimension_enemy)):
            return True
        # Por si no se ha producido una colisión, entonces, se va a retornar False
        else:
            return False
        
    def isCollitionY(self, position_enemy, dimension_enemy):
        # Verificar colisión por la abajo
        if ((self.__position[1] + self.__dimension[1]) >= position_enemy) and ((self.__position[1] + self.__dimension[1]) <= (position_enemy + dimension_enemy)):            
            return True
        # Verificar colisión por arriba
        elif (self.__position[1] >= position_enemy) and (self.__position[1] <= (position_enemy + dimension_enemy)):
            return True
        # Por si no se ha producido una colisión, entonces, se va a retornar False
        else:
            return False

# GETTERS Y SETTERS
    def setReverse(self, x, y):
        self.__reverse[0] = x
        self.__reverse[1] = y

    def setSpeed(self, x, y):
        self.__speed[0] = x
        self.__speed[1] = y    

    def setPosition(self, x, y):
        self.__position[0] = x
        self.__position[1] = y
    
    def getPositionX(self) -> int:
        return self.__position[0]

    def getPositionY(self) -> int:
        return self.__position[1]

    def getDimensionX(self) -> int:
        return self.__dimension[0]

    def getDimensionY(self) -> int:
        return self.__dimension[1]


# -----------------------------------------------------------------------------------------------------------------------------------------------------------------

# Instancias de la clase, inicialización de los objetos
    # Parámetros (width, height, x, y, speed_x, speed_y, tuple_color)   Total == 7
one = Rect(10, 10, 0, 0, 100, 100, (25, 10, 200))
two = Rect(20, 20, 480, 0, 80, 80, (0, 0, 0))
three = Rect(20, 15, 240, 0, 150, 150, (155, 155, 155))
four = Rect(30, 20, 235, 240, 20, 20, (0, 200, 200))
player = Rect(20, 20, 240, 240, 0, 0, (200, 200, 0))
food = Rect(5, 5, random.randint(10, 490), random.randint(10, 490), 0, 0, (200, 160, 160))


# Creación de una lista de objetos
objects = [one, two, three, four, player, food]

# Modificación de algun atributo de la clase antes de empezar a mostrar la parte gŕafica
three.setReverse(True, False)

# Inicialización de pygame, así como la generación de una superficie y declaración de una variable que contiene a la clase Clock()
pygame.init()
screen = pygame.display.set_mode((500, 500))
clock = pygame.time.Clock()
counter = 0
excecution_time = 0

# Inicio de donde se encuentra la lógica del programa
while True:
    delta_time = clock.tick(60) / 1000
    counter += delta_time
    excecution_time += delta_time
    print(f"\nSeconds for each turn: {delta_time} \nTime of counter: {counter}")    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
        # Impresión del tiempo en que estuvo en ejecución el programa
            print(f"Excecution time: {excecution_time}")              
            pygame.quit()
            sys.exit()
        # En caso de que se presione una de las teclas de dirección se hará una acción
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                player.setSpeed(0, -200)
            elif event.key == pygame.K_DOWN:
                player.setSpeed(0, 200)
            elif event.key == pygame.K_LEFT:
                player.setSpeed(-200, 0)
            elif event.key == pygame.K_RIGHT:
                player.setSpeed(200, 0)
        # Ahora bien, si se suelta una de las teclas de dirección el objeto en movimiento se detendrá
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_UP or event.key == pygame.K_DOWN:
                player.setSpeed(0, 0)
            elif event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                player.setSpeed(0, 0)            

    screen.fill((244, 22, 100))

# Modificación de algunos atributos durante la ejecución    
    if counter >= 5:
        four.setSpeed(random.randint(50, 500), random.randint(50, 500))
        four.setReverse(bool(random.randint(0,1)), bool(random.randint(0,1)))
        counter = 0

# Ciclo que permite ejecutar las funciones de cada objeto instanciado
    for obj in objects:
        obj.validateReverse(screen)
        obj.changePosition(delta_time)
        obj.drawRect(screen)   
        
        if objects.index(obj) < objects.index(player):
            if player.isCollitionX(obj.getPositionX(), obj.getDimensionX()) and player.isCollitionY(obj.getPositionY(), obj.getDimensionY()):
                print("Hay una colisión")                
            else:
                print("No hay colisión")

# Evaluación de si la comida fue capturada
    if food.isCollitionX(player.getPositionX(), player.getDimensionX()) and food.isCollitionY(player.getPositionY(), player.getDimensionY()):
        food.setPosition(random.randint(10, 490), random.randint(10, 490))        

    pygame.display.flip()

