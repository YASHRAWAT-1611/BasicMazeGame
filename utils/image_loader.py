import pygame

def load_and_scale(path, screen):
    image = pygame.image.load(path).convert()
    return pygame.transform.smoothscale(image, screen.get_size())
