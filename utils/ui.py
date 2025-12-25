import pygame

def create_rounded_surface(size, radius):
    surface = pygame.Surface(size, pygame.SRCALPHA)
    pygame.draw.rect(
        surface,
        (255, 255, 255, 255),
        surface.get_rect(),
        border_radius=radius
    )
    return surface
