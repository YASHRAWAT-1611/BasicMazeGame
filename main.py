import pygame
from screens.home import home_screen
from screens.level_select import level_select_screen
from screens.game import game_screen


pygame.init()

WIDTH, HEIGHT = 1280, 720
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("MAZES")

clock = pygame.time.Clock()

# Screen states
HOME = "home"
LEVEL_SELECT = "level_select"
GAME = "game"

current_screen = HOME
selected_level = 1

running = True
while running:
    clock.tick(60)

    if current_screen == HOME:
        current_screen = home_screen(screen)

    elif current_screen == LEVEL_SELECT:
        current_screen, selected_level = level_select_screen(screen)

    elif current_screen == GAME:
        current_screen = game_screen(screen, selected_level)

pygame.quit()
