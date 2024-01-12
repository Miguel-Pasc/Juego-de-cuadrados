# Importación de bibliotecas
import pygame, sys, random
# Importación de un módulo, especificando el nombre del archivo y las clases
from Enemy import Enemy
from Player import Player
from Rects import Rects
from Configs import Configs

# Declaración de la clase
class Game():

# Constructor de la clase
    def __init__(self, name):
    # Parámetros (width, height, x, y, speed_x, speed_y, tuple_color)   Total == 7
        # Instanias de la clase Enemy
        self.one = Enemy(10, 10, 0, 0, 100, 100, (25, 10, 200))
        self.two = Enemy(20, 20, 480, 0, 80, 80, (0, 0, 0))
        self.three = Enemy(20, 15, 240, 0, 150, 150, (155, 155, 155))
        self.four = Enemy(30, 20, 235, 400, 20, 20, (0, 200, 200))
        # Instancias de la clase Player
        self.player = Player(20, 20, 240, 240, 0, 0, (200, 200, 0))
        self.food = Player(5, 5, random.randint(5, 490), random.randint(5, 490), 0, 0, (200, 160, 160))
        # Instancias de la clase Rects
        self.marked = Rects(500, 49, 0, 501, 0, 0, (255, 0, 0))
        # Instancia con la clase Configs
        self.config = Configs()
        # Creación de una lista de objetos        
        self.objects = [self.one, self.two, self.three, self.four, self.player, self.food]
        # Modificación de algun atributo de la clase antes de empezar a mostrar la parte gŕafica
        self.three.setReverse(True, False)
        # Inicialización de pygame, así como la generación de una superficie y declaración de una variable que contiene a la clase Clock()
        pygame.init()
        pygame.display.set_caption("Jugando")
        self.screen = pygame.display.set_mode((500, 550))  # En y tendrá 50 extras para mostrar los datos
        self.clock = pygame.time.Clock()
        self.counter = 0
        self.excecution_time = 0
        # Recuperamos y almacenamos el dato pasado por parámetro
        self.name = name
        self.points = 0

# Función que muestra los datos del jugador
    def showData(self, screen):
        # Llamamos la función de la clase padre que nos permite dibujar un rectángulo
        self.marked.drawRect(screen)
        # Mostramos los datos con texto
        self.config.configButtons("Nombre:", 0, 510, self.screen, (255, 0, 0))
        self.config.configButtons(self.name, 70, 510, self.screen, (255, 0, 0))
        self.config.configButtons("Puntaje:", 210, 510, self.screen, (255, 0, 0))
        self.config.configButtons(str(self.points), 280, 510, self.screen, (255, 0, 0))
        self.config.configButtons("Tiempo:", 350, 510, self.screen, (255, 0, 0))
        self.config.configButtons(str(self.excecution_time)[0:6], 420, 510, self.screen, (255, 0, 0))


# Función que lanza el juego
    def playGame(self):        
        # Inicio de donde se encuentra la lógica del programa
        while True:
            delta_time = self.clock.tick(60) / 1000                    
            print(f"\nSeconds for each turn: {delta_time} \nTime of counter: {self.counter}")    
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                # Impresión del tiempo en que estuvo en ejecución el programa
                    print(f"Excecution time: {self.excecution_time}")              
                    pygame.quit()
                    sys.exit()
                # En caso de que se presione una de las teclas de dirección se hará una acción
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        self.player.setSpeed(0, -200)
                    elif event.key == pygame.K_DOWN:
                        self.player.setSpeed(0, 200)
                    elif event.key == pygame.K_LEFT:
                        self.player.setSpeed(-200, 0)
                    elif event.key == pygame.K_RIGHT:
                        self.player.setSpeed(200, 0)
                # Ahora bien, si se suelta una de las teclas de dirección el objeto en movimiento se detendrá
                elif event.type == pygame.KEYUP:
                    if event.key == pygame.K_UP or event.key == pygame.K_DOWN:
                        self.player.setSpeed(0, 0)
                    elif event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                        self.player.setSpeed(0, 0)            

        # Relleno de la superficie de un color
            self.screen.fill((244, 22, 100))

        # Modificación de algunos atributos durante la ejecución    
            if self.counter >= 5:
                self.four.setSpeed(random.randint(50, 500), random.randint(50, 500))
                self.four.setReverse(bool(random.randint(0,1)), bool(random.randint(0,1)))
                self.counter = 0

        # Ciclo que permite ejecutar las funciones de cada objeto instanciado
            for obj in self.objects:
            # Si el objeto es instanciado de la clase Enemy, entonces se van a usar las funciones de esa clase        
                if isinstance(obj, Enemy):
                    obj.validateReverse(self.screen)
                    obj.changePosition(delta_time)            
                # Como estos objetos pueden colisionar con el jugador, se verifica precisamente eso con lo siguiente
                    if self.player.isCollition(obj.getPositionX(), obj.getDimensionX(), 0) and self.player.isCollition(obj.getPositionY(), obj.getDimensionY(), 1):
                        print("Hay una colisión")
                        # El ciclo va a detener todos los objetos cuando se produzca una colisión    
                        for obj2 in self.objects:                              
                            obj2.setSpeed(0, 0)                        
                    else:
                        print("No hay colisión")
                # Para que pueda incrementar el contador de tiempo se debe de averiguar si hay movimiento, si no lo hay es porque el juego ha acabado
                    if obj.isMovement():
                        self.excecution_time += delta_time   
                        self.counter += delta_time                     
            # De lo contrario, se van a usar las funciones de la clase Player
                else:            
                    obj.changePosition(delta_time, self.screen, 0)
                    obj.changePosition(delta_time, self.screen, 1)
            # Ésta función dibujará a los rectángulos
                obj.drawRect(self.screen)  
                
        # Evaluación de si la comida fue capturada
            if self.food.isCollition(self.player.getPositionX(), self.player.getDimensionX(), 0) and self.food.isCollition(self.player.getPositionY(), self.player.getDimensionY(), 1):
                self.food.setPosition(random.randint(10, 490), random.randint(10, 490))        
                self.points += 1

        # Dibujar el pie del juego, donde contendrá todos los datos del jugador
            self.showData(self.screen)

        # Actualización de toda la superficie
            pygame.display.flip()


# Creacion de un objeto de prueba
game = Game("Miguel")
game.playGame()