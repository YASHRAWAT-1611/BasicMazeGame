import pygame
from data.level_progress import level_stars, best_times
from utils.stars import draw_stars
from data.save_manager import save_game
from utils.maze_generator import generate_maze


def game_screen(screen, level):
    WIDTH, HEIGHT = screen.get_size()

    # Fonts
    font = pygame.font.SysFont("arialblack", int(HEIGHT * 0.045))
    timer_font = pygame.font.SysFont("arialblack", int(HEIGHT * 0.04))

    # Timer
    start_time = pygame.time.get_ticks()

    # ---------------- MAZE SETUP ----------------
    base = 13
    rows = base + level * 2
    cols = base + level * 2

    maze = generate_maze(rows, cols, seed=level, loop_chance=0.15)

    # Start & End (DFS-safe)
    player_pos = [1, 1]
    end_pos = [rows - 2, cols - 2]

    clock = pygame.time.Clock()

    while True:
        clock.tick(60)
        screen.fill((255, 255, 255))

        # ---------------- HEADER ----------------
        screen.blit(
            font.render(f"Level - {level:02}", True, (0, 0, 0)),
            (WIDTH * 0.03, HEIGHT * 0.04)
        )

        draw_stars(
            screen,
            WIDTH * 0.23,
            HEIGHT * 0.045,
            level_stars[level],
            size=18,
            gap=8
        )

        # Timer
        seconds = (pygame.time.get_ticks() - start_time) // 1000
        timer_box = pygame.Rect(WIDTH * 0.8, HEIGHT * 0.03, WIDTH * 0.15, HEIGHT * 0.08)
        pygame.draw.rect(screen, (220, 220, 220), timer_box, border_radius=12)
        pygame.draw.rect(screen, (0, 0, 0), timer_box, 2, border_radius=12)

        timer_text = timer_font.render(
            f"{seconds//60:02}:{seconds%60:02}", True, (0, 0, 0)
        )
        screen.blit(
            timer_text,
            (
                timer_box.centerx - timer_text.get_width() // 2,
                timer_box.centery - timer_text.get_height() // 2
            )
        )

        # ---------------- PUZZLE AREA ----------------
        puzzle_rect = pygame.Rect(
            WIDTH * 0.1, HEIGHT * 0.2,
            WIDTH * 0.8, HEIGHT * 0.6
        )
        pygame.draw.rect(screen, (235, 235, 235), puzzle_rect, border_radius=20)

        cell_size = min(
            puzzle_rect.width // cols,
            puzzle_rect.height // rows
        )

        maze_x = puzzle_rect.centerx - (cols * cell_size) // 2
        maze_y = puzzle_rect.centery - (rows * cell_size) // 2

        # ---------------- DRAW MAZE ----------------
        wall_margin = int(cell_size * 0.25)

        for r in range(rows):
            for c in range(cols):
                if maze[r][c] == 1:
                    rect = pygame.Rect(
                        maze_x + c * cell_size,
                        maze_y + r * cell_size,
                        cell_size,
                        cell_size
                    )
                    inner = rect.inflate(-wall_margin, -wall_margin)
                    pygame.draw.rect(screen, (180, 180, 180), inner)

        # ---------------- DRAW PLAYER ----------------
        player_rect = pygame.Rect(
            maze_x + player_pos[1] * cell_size,
            maze_y + player_pos[0] * cell_size,
            cell_size,
            cell_size
        )
        pygame.draw.ellipse(screen, (0, 200, 255), player_rect)

        # ---------------- DRAW END ----------------
        end_rect = pygame.Rect(
            maze_x + end_pos[1] * cell_size,
            maze_y + end_pos[0] * cell_size,
            cell_size,
            cell_size
        )
        pygame.draw.rect(screen, (0, 200, 0), end_rect)

        # ---------------- EVENTS ----------------
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

            if event.type == pygame.KEYDOWN:
                dr = dc = 0

                if event.key == pygame.K_ESCAPE:
                    return "level_select"

                if event.key == pygame.K_UP:
                    dr = -1
                elif event.key == pygame.K_DOWN:
                    dr = 1
                elif event.key == pygame.K_LEFT:
                    dc = -1
                elif event.key == pygame.K_RIGHT:
                    dc = 1

                new_r = player_pos[0] + dr
                new_c = player_pos[1] + dc

                if 0 <= new_r < rows and 0 <= new_c < cols:
                    if maze[new_r][new_c] == 0:
                        player_pos = [new_r, new_c]

                # -------- LEVEL COMPLETE --------
                if player_pos == end_pos:
                    elapsed = (pygame.time.get_ticks() - start_time) // 1000

                    if elapsed <= 60:
                        level_stars[level] = 3
                    elif elapsed <= 120:
                        level_stars[level] = 2
                    else:
                        level_stars[level] = 1

                    if best_times[level] is None or elapsed < best_times[level]:
                        best_times[level] = elapsed

                    save_game({
                        "level_stars": {str(k): v for k, v in level_stars.items()},
                        "best_times": {str(k): v for k, v in best_times.items()}
                    })

                    return "level_select"

        pygame.display.update()
