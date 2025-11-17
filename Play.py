# Importación de librerías 
import sys, pygame

# Importación de los módulos que se van a ocupar
from Menu import Menu
from Game import Game

# Creación de objetos
menu = Menu()
game = Game("Miguel")

# Mostrar el menú del juego y almacenar la opción en una variable
option = menu.showMenu()

# Condicionales que realizan la acción dependiendo de qué botón se presionó
if option == 1:
    pass
elif option == 2:
    # Si se selecciona jugar, se iniciará el juego
    game.playGame()
elif option == 3:
    pygame.quit()
    sys.exit()