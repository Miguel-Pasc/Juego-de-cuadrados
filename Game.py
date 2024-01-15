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
        self.one = Enemy(10, 10, 0, 0, 80, 80, (153, 0, 76))
        self.two = Enemy(20, 20, 480, 0, 80, 80, (0, 220, 0))
        self.three = Enemy(20, 15, 240, 0, 80, 80, (155, 155, 155))
        self.four = Enemy(30, 20, 235, 400, 20, 20, (0, 200, 200))
        # Instancias de la clase Player
        self.player = Player(20, 20, 240, 240, 0, 0, (200, 200, 0))
        self.food = Player(5, 5, random.randint(5, 490), random.randint(5, 490), 0, 0, (200, 160, 160))
        # Instancias de la clase Rects, es el apartado donde se van a mostrar los datos del jugador
        self.marked = Rects(500, 49, 0, 501, 0, 0, (0, 0, 255))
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
        # Esta variable nos ayudará a contar los puntos al momento de que el jugador capture la comida
        self.points = 0
        # Esta variable contará el tiempo para cerrar la pantalla
        self.time_for_close = 0
        # La variable funcionará como límite, para que el texto en pantalla se pueda ver con efecto de parpadeo
        self.lim = 0.5
        # Variables para cambiar de diferentes colores
        self.red = 0
        self.green = 0
        self.blue = 0
        self.color = [0, 0, 0]

# Función que muestra los datos del jugador
    def showData(self, screen):
        # Llamamos la función de la clase padre que nos permite dibujar un rectángulo
        self.marked.drawRect(screen)
        # Mostramos los datos con texto
        self.config.configButtons("Nombre:", 0, 510, self.screen, (0, 0, 0), (255, 0, 0))
        self.config.configButtons(self.name, 70, 510, self.screen, (255, 255, 255), (255, 0, 0))
        self.config.configButtons("Puntaje:", 210, 510, self.screen, (0, 0, 0), (255, 0, 0))
        self.config.configButtons(str(self.points), 280, 510, self.screen, (255, 255, 255), (255, 0, 0))
        self.config.configButtons("Tiempo:", 350, 510, self.screen, (0, 0, 0), (255, 0, 0))
        self.config.configButtons(str(self.excecution_time)[0:6], 420, 510, self.screen, (255, 255, 255), (255, 0, 0))

# Función que nos va a mostrar el mensaje cuando se pierda
    def lossMessage(self):
        # La función mostrará el mensaje correspondiente
        self.config.configText(40, "Game over", self.screen.get_width() // 2, self.screen.get_width() // 2, self.screen, (255, 0, 0))
        

# Función que lanza el juego
    def playGame(self):        
        # Inicio de donde se encuentra la lógica del programa
        while True:
            delta_time = self.clock.tick(60) / 1000                    
            print(f"\nSeconds for each turn: {delta_time} \nTime of counter: {self.counter}")    
            print(f"Seconds for close: {self.time_for_close}") 
            # En caso de que se perdió, cuando pasen 5 segundos va a cerrarse el programa
            if self.time_for_close > 5:
            # Impresión del tiempo en que estuvo en ejecución el programa
                print(f"Excecution time: {self.excecution_time}")              
                pygame.quit()
                sys.exit()   
            for event in pygame.event.get():
                # Verificar si uno de los eventos es que se presiona la X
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

        # Los colores de relleno se actualizarán
            if self.time_for_close != 0:
                self.color = [0, 0, 0]   
                print("azul oscuro")   
            elif round(self.counter) % 3 == 0:                      
                if self.blue < 250:
                    self.color = [0, self.green, self.blue]
                    self.blue += 2
                    self.green += 1
                    print("azul claro")                         
                elif self.red == 0:
                    self.red = 250
                    print("rojo")
                elif self.green > 1:                
                    self.color = [self.red, self.green, 0]
                    self.red -= 2
                    self.green -= 1
                    print("naranja")
                else:
                    self.blue = 0
                    self.green = 0
                    self.red = 0
                    print("restableciendo")
                
        # Relleno de la superficie de un color
            self.screen.fill(self.color)

        # Cambiar el color del apartado donde están los datos
            self.marked.setColor(self.color)

        # Modificación de algunos atributos durante la ejecución    
            if self.counter >= 5:
                self.four.setSpeed(random.randint(50, 100), random.randint(50, 100))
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
                        # Incrementamos el contador para cerrar el juego
                        self.time_for_close += delta_time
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
            # Preguntamos si el tiempo de haber perdido es mayor al limite    
                if self.time_for_close > self.lim:
                    # Mandamos llamar a la función que mustra el mensaje cuando se pierde
                    self.lossMessage()  
                    # Si el tiempo de haber perdido es el doble del limite, se incrementa el limite 
                    if self.time_for_close > self.lim + 0.5:
                        # Incrementamos el límite                            
                        self.lim += 1
                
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