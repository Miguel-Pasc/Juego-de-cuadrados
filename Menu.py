# Importación de las librerias que se van a ocupar
import pygame, sys
# Importación de un modulo
from Configs import Configs

# Declaración de la clase
class Menu():

# Constructor de la clase
    def __init__(self):
        # Inicializamos pygame
        pygame.init()        
        # Colocamos un titulo que se mostrará en la ventana ejecutada
        pygame.display.set_caption("Menú")
        # Creamos una variable que contendrá una superficie
        self.screen = pygame.display.set_mode((500, 500))
        # Creamos una variable que contendrá una clase que servirá para utilizar el tiempo de ejecución del programa
        self.clock = pygame.time.Clock()
        self.config = Configs()

# Función que mostrará el texto correspondiente
    def showText(self):
        # Enviamos los datos que queremos que tenga el mensaje que se va a mostrar, 
        # le tenemos que pasar (el tamaño de texto, el texto, la posicion en x, y en y, la superficie, color de texto y color de fondo)
        self.config.configText(28, "BIENVENIDO", self.screen.get_width() // 2, 50, self.screen, (0, 0, 0))                    
        self.config.configText(20, "AL JUEGO DE LOS RECTÁNGULOS", self.screen.get_width() // 2, 100, self.screen, (0, 0, 0))        
        self.config.configText(10, "Creado por Miguel Ángel Pascual Martínez", self.screen.get_width() // 2, 150, self.screen, (0, 0, 0))
        self.config.configText(15, "Nombre:", self.screen.get_width() // 2, 220, self.screen, (0, 0, 0))

# La función dibujará los botones necesarios    
    def drawButtons(self):
        # Aqui estamos pasando los datos que contendrá cada boton (frase, posicion en x, y en y, la superficie, el color de texto, el color de fondo)
        self.config.configButtons("JUGAR", 210, 420, self.screen, (0, 200, 200), (100, 100, 100))
        self.config.configButtons("PUNTAJES", 50, 420, self.screen, (0, 200, 200), (100, 100, 100))
        self.config.configButtons("SALIR", 370, 420, self.screen, (0, 200, 200), (100, 100, 100))

# Función que determina si se presiona un botón
    def pressButton(self, position, dimension, x_y):
        if position <= pygame.mouse.get_pos()[x_y] <= position + dimension:
            return True
        else: 
            return False

# Función que nos permite ejecutar la interfaz del menú
    def showMenu(self):
        while True:
            # Ciclo que recorre los eventos ocurridos
            for event in pygame.event.get():
                # Si uno de los eventos es que el usuario presionó el botón de la X, se va a cerrar el programa
                if  event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    print(pygame.mouse.get_pos())
                    # Evaluar si se presionó el botón puntaje
                    if self.pressButton(50, 80, 0) and self.pressButton(420, 30, 1):
                        continue
                    # Evaluar si se presionó el botón jugar
                    elif self.pressButton(210, 80, 0) and self.pressButton(420, 30, 1):
                        return 2
                    # Evaluar si se presionó el botón salir
                    elif self.pressButton(370, 80, 0) and self.pressButton(420, 30, 1):
                        return 3

            # Colorear la superficie
            self.screen.fill((200, 240, 39))

            # Mostramos texto mandando a llamar la función que hace eso
            self.showText()
            # Dibujamos rectángulos que van a funcionar como botones 
            self.drawButtons()

            # Actualizar toda la superficie
            pygame.display.flip()

            # Controla los fotogramas por segundo que se van a mostrar
            self.clock.tick(60)
