import pygame
from utils.image_loader import load_and_scale

def home_screen(screen):
    WIDTH, HEIGHT = screen.get_size()
    bg = load_and_scale("assets/images/home_bg.jpg", screen)

    font = pygame.font.SysFont("arialblack", 90)
    start_font = pygame.font.SysFont("arial", 40)

    while True:
        screen.blit(bg, (0, 0))

        title = font.render("MAZES", True, (255, 200, 0))
        start = start_font.render("Click to Start", True, (255, 255, 255))

        screen.blit(title, (WIDTH//2 - title.get_width()//2, HEIGHT*0.35))
        screen.blit(start, (WIDTH//2 - start.get_width()//2, HEIGHT*0.55))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                return "level_select"

        pygame.display.update()
