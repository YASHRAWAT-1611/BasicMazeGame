import pygame
from utils.image_loader import load_and_scale
from utils.ui import create_rounded_surface
from utils.stars import draw_stars
from data.level_progress import level_stars, best_times

LEVELS = 16

def level_select_screen(screen):
    WIDTH, HEIGHT = screen.get_size()

    # Background for whole screen
    bg = load_and_scale("assets/images/menu_bh.jpeg", screen)

    # Button background image (maze)
    raw_btn_bg = pygame.image.load(
        "assets/images/level_bg.jpg"
    ).convert()

    title_font = pygame.font.SysFont("arialblack", 48)
    text_font = pygame.font.SysFont("arial", 24)
    time_font = pygame.font.SysFont("arial", 18)

    # Responsive sizes
    button_w = int(WIDTH * 0.15)
    button_h = int(HEIGHT * 0.13)
    padding_x = int(WIDTH * 0.03)
    padding_y = int(HEIGHT * 0.04)

    start_x = (WIDTH - (4 * button_w + 3 * padding_x)) // 2
    start_y = int(HEIGHT * 0.22)

    buttons = []

    for i in range(LEVELS):
        row = i // 4
        col = i % 4

        x = start_x + col * (button_w + padding_x)
        y = start_y + row * (button_h + padding_y)

        rect = pygame.Rect(x, y, button_w, button_h)
        btn_bg = pygame.transform.smoothscale(raw_btn_bg, (button_w, button_h))

        buttons.append((rect, btn_bg, i + 1))

    while True:
        screen.blit(bg, (0, 0))

        # MENU title (WHITE)
        title = title_font.render("MENU", True, (255, 255, 255))
        screen.blit(
            title,
            (WIDTH // 2 - title.get_width() // 2, int(HEIGHT * 0.08))
        )

        mouse_pos = pygame.mouse.get_pos()

        for rect, btn_bg, level in buttons:

            # 🔒 LOCK LOGIC
            locked = (level != 1 and level_stars[level - 1] == 0)

            # 🎨 Button container
            button_surf = create_rounded_surface((rect.width, rect.height), 18)

            # 🧩 Maze background
            button_surf.blit(btn_bg, (0, 0))

            # 🌫 Dark overlay
            overlay = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 70))
            button_surf.blit(overlay, (0, 0))

            # 🔒 Locked overlay
            if locked:
                lock_overlay = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
                lock_overlay.fill((0, 0, 0, 160))
                button_surf.blit(lock_overlay, (0, 0))

            # 🖌 Border + hover (only if unlocked)
            hover = rect.collidepoint(mouse_pos) and not locked
            border_color = (0, 255, 255) if hover else (255, 255, 255)

            pygame.draw.rect(
                button_surf,
                border_color,
                button_surf.get_rect(),
                2,
                border_radius=18
            )

            # 🧱 Draw button
            screen.blit(button_surf, rect.topleft)

            # 🔤 Level text
            level_text = text_font.render(f"Level {level:02}", True, (255, 255, 255))
            screen.blit(
                level_text,
                (
                    rect.centerx - level_text.get_width() // 2,
                    rect.y + rect.height * 0.22
                )
            )

            # ⭐ Stars
            stars_x = rect.centerx - (3 * 18 + 2 * 8) // 2
            stars_y = rect.y + rect.height * 0.55
            draw_stars(
                screen,
                stars_x,
                stars_y,
                level_stars[level],
                size=14,
                gap=8
            )

            # ⏱ Best time (if available)
            if best_times[level] is not None:
                t = best_times[level]
                time_text = time_font.render(
                    f"{t//60:02}:{t%60:02}", True, (255, 255, 255)
                )
                screen.blit(
                    time_text,
                    (
                        rect.right - time_text.get_width() - 8,
                        rect.bottom - time_text.get_height() - 6
                    )
                )

        # ---------------- EVENTS ----------------
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                for rect, _, level in buttons:
                    locked = (level != 1 and level_stars[level - 1] == 0)
                    if rect.collidepoint(event.pos) and not locked:
                        return "game", level

        pygame.display.update()
