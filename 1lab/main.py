import figures
import pygame

WINDOW_WIDTH = 1520
WINDOW_HEIGHT = 780
BOARD_WIDTH = 378
TILE_WIDTH = 30
BOARD_CONTOUR_WIDTH = 3
BOARD_X_COORD = 560
BOARD_Y_COORD = 130
BOARD_COLOR = (139, 135, 128)
BOARD_CONTOUR_COLOR = (106, 104, 102)

NO_PLAYER_STATUS = 0
PLAYER1_STATUS = 1
PLAYER2_STATUS = 2

RED = (255, 0, 0)
BLUE = (0, 0, 255)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
LIGHT_RED = (255, 200, 200)
LIGHT_BLUE = (200, 200, 255)

pygame.init()
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Блокус")

font = pygame.font.SysFont('Arial', 24)
large_font = pygame.font.SysFont('Arial', 36)

all_board_tiles = []
tiles_status = {}

for x in range(BOARD_X_COORD, BOARD_X_COORD + BOARD_WIDTH, TILE_WIDTH - BOARD_CONTOUR_WIDTH):
    for y in range(BOARD_Y_COORD, BOARD_Y_COORD + BOARD_WIDTH, TILE_WIDTH - BOARD_CONTOUR_WIDTH):
        tile = pygame.Rect(x, y, TILE_WIDTH, TILE_WIDTH)
        all_board_tiles.append(tile)
        tiles_status.update({(x, y): NO_PLAYER_STATUS})

skip_button = pygame.Rect(WINDOW_WIDTH - 200, 50, 150, 50)

current_player = PLAYER1_STATUS
player1_score = 0
player2_score = 0
consecutive_skips = 0
game_over = False

available_red_figures = figures.red_figures.copy()
available_blue_figures = figures.blue_figures.copy()

initial_red_positions = {}
initial_blue_positions = {}

for i, figure in enumerate(figures.red_figures):
    initial_red_positions[i] = [(rect.x, rect.y) for rect in figure.rects]

for i, figure in enumerate(figures.blue_figures):
    initial_blue_positions[i] = [(rect.x, rect.y) for rect in figure.rects]

def draw_board():
    for tile in all_board_tiles:
        pygame.draw.rect(window, BOARD_COLOR, tile, BOARD_CONTOUR_WIDTH)

        x, y = tile.x, tile.y
        if tiles_status.get((x, y)) == PLAYER1_STATUS:
            pygame.draw.rect(window, LIGHT_RED, tile)
            pygame.draw.rect(window, RED, tile, BOARD_CONTOUR_WIDTH)
        elif tiles_status.get((x, y)) == PLAYER2_STATUS:
            pygame.draw.rect(window, LIGHT_BLUE, tile)
            pygame.draw.rect(window, BLUE, tile, BOARD_CONTOUR_WIDTH)

def draw_figures():
    for figure in available_red_figures + available_blue_figures:
        figure.draw(window)

def draw_ui():
    player1_text = font.render(f"Игрок 1: {player1_score} очков", True, RED)
    player2_text = font.render(f"Игрок 2: {player2_score} очков", True, BLUE)
    window.blit(player1_text, (50, 20))
    window.blit(player2_text, (50, 50))

    current_text = font.render(f"Сейчас ходит: Игрок {1 if current_player == PLAYER1_STATUS else 2}", True, BLACK)
    window.blit(current_text, (50, 80))

    pygame.draw.rect(window, GRAY, skip_button)
    skip_text = font.render("Пропуск хода", True, BLACK)
    window.blit(skip_text, (skip_button.x + 10, skip_button.y + 15))

    if game_over:
        overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 128))
        window.blit(overlay, (0, 0))
        
        if player1_score > player2_score:
            winner_text = large_font.render("Игрок 1 победил!", True, RED)
        elif player2_score > player1_score:
            winner_text = large_font.render("Игрок 2 победил!", True, BLUE)
        else:
            winner_text = large_font.render("Ничья!", True, BLACK)
        
        window.blit(winner_text, (WINDOW_WIDTH // 2 - winner_text.get_width() // 2, 
                                 WINDOW_HEIGHT // 2 - winner_text.get_height() // 2))
        
        restart_text = font.render("Нажмите R для новой игры", True, WHITE)
        window.blit(restart_text, (WINDOW_WIDTH // 2 - restart_text.get_width() // 2, 
                                  WINDOW_HEIGHT // 2 + 50))

def snap_to_grid(x, y):
    snapped_x = BOARD_X_COORD + round((x - BOARD_X_COORD) / (TILE_WIDTH - BOARD_CONTOUR_WIDTH)) * (TILE_WIDTH - BOARD_CONTOUR_WIDTH)
    snapped_y = BOARD_Y_COORD + round((y - BOARD_Y_COORD) / (TILE_WIDTH - BOARD_CONTOUR_WIDTH)) * (TILE_WIDTH - BOARD_CONTOUR_WIDTH)
    return snapped_x, snapped_y

def is_valid_placement(figure, player):
    for rect in figure.rects:
        snapped_x, snapped_y = snap_to_grid(rect.x, rect.y)
        
        if (snapped_x < BOARD_X_COORD or snapped_x >= BOARD_X_COORD + BOARD_WIDTH or
            snapped_y < BOARD_Y_COORD or snapped_y >= BOARD_Y_COORD + BOARD_WIDTH):
            return False
            
        if tiles_status.get((snapped_x, snapped_y), NO_PLAYER_STATUS) != NO_PLAYER_STATUS:
            return False

    has_any_figures = any(status != NO_PLAYER_STATUS for status in tiles_status.values())
    
    if not has_any_figures:
        if player == PLAYER1_STATUS:
            player_corner = (BOARD_X_COORD, BOARD_Y_COORD)
        else:
            player_corner = (BOARD_X_COORD + BOARD_WIDTH - (TILE_WIDTH - BOARD_CONTOUR_WIDTH), 
                            BOARD_Y_COORD + BOARD_WIDTH - (TILE_WIDTH - BOARD_CONTOUR_WIDTH))
        
        has_corner = False
        for rect in figure.rects:
            snapped_x, snapped_y = snap_to_grid(rect.x, rect.y)
            if (snapped_x, snapped_y) == player_corner:
                has_corner = True
                break
                
        return has_corner
    else:
        has_player_figures = any(status == player for status in tiles_status.values())
        
        if not has_player_figures:
            if player == PLAYER1_STATUS:
                player_corner = (BOARD_X_COORD, BOARD_Y_COORD)
            else:
                player_corner = (BOARD_X_COORD + BOARD_WIDTH - (TILE_WIDTH - BOARD_CONTOUR_WIDTH), 
                                BOARD_Y_COORD + BOARD_WIDTH - (TILE_WIDTH - BOARD_CONTOUR_WIDTH))

            other_player_corner = (BOARD_X_COORD + BOARD_WIDTH - (TILE_WIDTH - BOARD_CONTOUR_WIDTH), 
                                  BOARD_Y_COORD + BOARD_WIDTH - (TILE_WIDTH - BOARD_CONTOUR_WIDTH)) if player == PLAYER1_STATUS else (BOARD_X_COORD, BOARD_Y_COORD)

            in_own_corner = False
            in_other_corner = False
            
            for rect in figure.rects:
                snapped_x, snapped_y = snap_to_grid(rect.x, rect.y)
                if (snapped_x, snapped_y) == player_corner:
                    in_own_corner = True
                if (snapped_x, snapped_y) == other_player_corner:
                    in_other_corner = True
            
            return in_own_corner and not in_other_corner
        else:
            has_corner_contact = False
            has_side_contact = False
            
            for rect in figure.rects:
                snapped_x, snapped_y = snap_to_grid(rect.x, rect.y)

                for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    neighbor_x = snapped_x + dx * (TILE_WIDTH - BOARD_CONTOUR_WIDTH)
                    neighbor_y = snapped_y + dy * (TILE_WIDTH - BOARD_CONTOUR_WIDTH)
                    
                    if tiles_status.get((neighbor_x, neighbor_y), NO_PLAYER_STATUS) == player:
                        has_side_contact = True
                
                for dx, dy in [(-1, -1), (-1, 1), (1, -1), (1, 1)]:
                    neighbor_x = snapped_x + dx * (TILE_WIDTH - BOARD_CONTOUR_WIDTH)
                    neighbor_y = snapped_y + dy * (TILE_WIDTH - BOARD_CONTOUR_WIDTH)
                    
                    if tiles_status.get((neighbor_x, neighbor_y), NO_PLAYER_STATUS) == player:
                        has_corner_contact = True

            return has_corner_contact and not has_side_contact

def place_figure(figure, player):
    global player1_score, player2_score

    points = len(figure.rects)

    for rect in figure.rects:
        snapped_x, snapped_y = snap_to_grid(rect.x, rect.y)

        rect.x, rect.y = snapped_x, snapped_y
        
        tiles_status[(snapped_x, snapped_y)] = player

        color = LIGHT_RED if player == PLAYER1_STATUS else LIGHT_BLUE
        border_color = RED if player == PLAYER1_STATUS else BLUE
        tile_rect = pygame.Rect(snapped_x, snapped_y, TILE_WIDTH, TILE_WIDTH)
        pygame.draw.rect(window, color, tile_rect)
        pygame.draw.rect(window, border_color, tile_rect, BOARD_CONTOUR_WIDTH)

    if player == PLAYER1_STATUS:
        player1_score += points
    else:
        player2_score += points

    if player == PLAYER1_STATUS and figure in available_red_figures:
        available_red_figures.remove(figure)
    elif player == PLAYER2_STATUS and figure in available_blue_figures:
        available_blue_figures.remove(figure)

def skip_turn():
    global current_player, consecutive_skips, game_over
    
    consecutive_skips += 1
    if consecutive_skips >= 2:
        game_over = True
    else:
        current_player = PLAYER2_STATUS if current_player == PLAYER1_STATUS else PLAYER1_STATUS

def reset_game():
    global current_player, player1_score, player2_score, consecutive_skips, game_over
    global available_red_figures, available_blue_figures, tiles_status
    
    current_player = PLAYER1_STATUS
    player1_score = 0
    player2_score = 0
    consecutive_skips = 0
    game_over = False

    available_red_figures = figures.red_figures.copy()
    available_blue_figures = figures.blue_figures.copy()

    for i, figure in enumerate(available_red_figures):
        for j, rect in enumerate(figure.rects):
            rect.x, rect.y = initial_red_positions[i][j]
    
    for i, figure in enumerate(available_blue_figures):
        for j, rect in enumerate(figure.rects):
            rect.x, rect.y = initial_blue_positions[i][j]

    for pos in tiles_status:
        tiles_status[pos] = NO_PLAYER_STATUS

selected_figure = None
drag_offset_x = 0
drag_offset_y = 0
original_position = None

running = True
while running:
    window.fill(WHITE)
    
    draw_board()
    draw_figures()
    draw_ui()
    
    pygame.display.flip()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r and game_over:
                reset_game()
        
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and not game_over:
                mouse_pos = pygame.mouse.get_pos()

                if skip_button.collidepoint(mouse_pos):
                    skip_turn()
                    continue

                figures_to_check = available_red_figures if current_player == PLAYER1_STATUS else available_blue_figures
                for figure in figures_to_check:
                    if figure.contains(mouse_pos):
                        selected_figure = figure
                        bounding_rect = figure.get_bounding_rect()
                        drag_offset_x = mouse_pos[0] - bounding_rect.x
                        drag_offset_y = mouse_pos[1] - bounding_rect.y
                        original_position = [(rect.x, rect.y) for rect in figure.rects]
                        break
        
        elif event.type == pygame.MOUSEMOTION:
            if selected_figure:
                mouse_pos = pygame.mouse.get_pos()
                bounding_rect = selected_figure.get_bounding_rect()
                dx = mouse_pos[0] - bounding_rect.x - drag_offset_x
                dy = mouse_pos[1] - bounding_rect.y - drag_offset_y
                selected_figure.move(dx, dy)
        
        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1 and selected_figure:
                for rect in selected_figure.rects:
                    rect.x, rect.y = snap_to_grid(rect.x, rect.y)

                if is_valid_placement(selected_figure, current_player):
                    place_figure(selected_figure, current_player)

                    consecutive_skips = 0

                    current_player = PLAYER2_STATUS if current_player == PLAYER1_STATUS else PLAYER1_STATUS
                else:
                    for i, rect in enumerate(selected_figure.rects):
                        rect.x, rect.y = original_position[i]
                
                selected_figure = None
                original_position = None

pygame.quit()