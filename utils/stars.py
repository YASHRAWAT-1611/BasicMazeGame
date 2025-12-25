import pygame
import math

WHITE = (255, 255, 255)
YELLOW = (255, 215, 0)

def draw_star(surface, color, center, radius):
    points = []
    for i in range(10):
        angle = i * math.pi / 5 - math.pi / 2
        r = radius if i % 2 == 0 else radius / 2.5
        x = center[0] + math.cos(angle) * r
        y = center[1] + math.sin(angle) * r
        points.append((x, y))
    pygame.draw.polygon(surface, color, points)

def draw_stars(screen, x, y, count, size=14, gap=10):
    for i in range(3):
        color = YELLOW if i < count else WHITE
        cx = x + i * (size * 2 + gap)
        cy = y + size
        draw_star(screen, color, (cx, cy), size)
