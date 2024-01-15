import pygame

class Configs():

    # Constructor de la clase
    def __init__(self):
        pass

    # Datos que se reciben para mostrar texto
    def configText(self, text_size, phrase, position_x, position_y, screen, text_color):
        # Creación de un objeto de tipo fuente
        self.font = pygame.font.Font("freesansbold.ttf", text_size)
        # Crear un objeto que contendá los datos con los que se mostrará el texto: (texto, si se muestra, color de texto, color de fondo que es el cuarto parámetro, pero si no lo ponemos no nos pone color de fondo)
        self.text = self.font.render(phrase, True, text_color)
        # Crear un objeto rectangular para la superficie del objeto texto
        self.text_rect = self.text.get_rect()
        # Centrar el objeto rectangular
        self.text_rect.center = (position_x, position_y)
        # Mostrar el texto de en pantalla (el texto que se va a mostrar, la superficie donde se va a mostrar)
        screen.blit(self.text, self.text_rect)

    # Esta función nos permitirá configurar los datos de los botones con los que podremos interactuar con el juego
    def configButtons(self, phrase, position_x, position_y, screen, text_color, background_color):
        # Se crea una variable que aloja un rectángulo, se le asigna las posiciones en x y y, asi como su ancho y alto
        background_message = pygame.Rect(position_x, position_y, 80, 30)        
        # Se crea una variable en la que se guarda el tipo de fuente que utilizaremos, None, significa que va a ponerse una fuente por defecto, mientras que 20 simboliza el tamaño
        font = pygame.font.Font(None, 20)
        # Ahora se dibuja un rectángulo, se debe indicar (la superficie, el color, y una tupla de cuatro elementos que contiene posiciones y dimensiones, pero como le pasamos la variable que declaramos al principio)
        pygame.draw.rect(screen, background_color, background_message)
        # Para renderizar el texto (se indica la frase, si se va a mostrar, y el color del texto)
        message = font.render(phrase, True, text_color, background_color)
        # La ultima linea es para mostrar el texto en la pantalla, utilizado el metodo blit (indicando el mensaje, y el espacio donde se va a mostrar)
        # Sin embargo, para el segundo argumento, se estan haciendo varias operaciones en el que basicamente se especifica el espacio, utilizando los anchos para x y los altos para y
        screen.blit(message, (background_message.x+(background_message.width - message.get_width())/2, background_message.y+(background_message.height - message.get_height())/2))