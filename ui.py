import math
import pygame


DIRTY = (230, 230, 240)      # RGB
CLEAN = (255, 255, 255)      # RGB
GRID_LINE = (210, 210, 220)  # RGB
VACUUM_COLORS = [(255, 80, 80), (80, 255, 120), (80, 120, 255), (255, 220, 80)]
VACUUM_SHADOW = (120, 120, 120, 80)  # RGBA for surface fill
VACUUM_BORDER = (40, 40, 40)
HEADER_BG = (60, 90, 160)
HEADER_TEXT = (255, 255, 255)
ICON_COLOR = (255, 220, 80)

fade_grid = {}

def draw_gradient_bg(screen, width, height):
    for y in range(height):
        color = (
            245 - int(20 * y / height),
            245 - int(30 * y / height),
            255 - int(10 * y / height)
        )
        pygame.draw.line(screen, color, (0, y), (width, y))

def draw_grid(screen, room, cell_size):
    for i in range(room.rows):
        for j in range(room.cols):
            rect = pygame.Rect(j*cell_size+2, i*cell_size+32+2, cell_size-4, cell_size-4)
            color = CLEAN if room.grid[i][j] else DIRTY
            pygame.draw.rect(screen, color, rect)
            pygame.draw.rect(screen, GRID_LINE, rect, 1)
def draw_vacuums(screen, vacuums, cell_size):
    for vac in vacuums:
        x, y = vac.x, vac.y
        color = VACUUM_COLORS[vac.color_idx]
        # Draw shadow using a surface with alpha
        shadow_rect = pygame.Rect(
            y*cell_size+6, x*cell_size+32+6, cell_size-8, cell_size-8
        )
        shadow_surf = pygame.Surface((cell_size-8, cell_size-8), pygame.SRCALPHA)
        shadow_surf.fill(VACUUM_SHADOW)
        screen.blit(shadow_surf, shadow_rect.topleft)
        # Vacuum body (RGB only)
        rect = pygame.Rect(
            y*cell_size+2, x*cell_size+32+2, cell_size-4, cell_size-4
        )
        pygame.draw.rect(screen, color, rect, border_radius=cell_size//3)
        pygame.draw.rect(screen, VACUUM_BORDER, rect, 2, border_radius=cell_size//3)
        # Direction indicator (small dot)
        dx, dy = [(-1, 0), (0, -1), (1, 0), (0, 1)][vac.direction]
        dot_x = y*cell_size + cell_size//2 + dy*cell_size//3
        dot_y = x*cell_size + 32 + cell_size//2 + dx*cell_size//3
        pygame.draw.circle(screen, VACUUM_BORDER, (dot_x, dot_y), cell_size//7)

def draw_header(screen, width):
    pygame.draw.rect(screen, HEADER_BG, (0, 0, width, 32))
    font = pygame.font.SysFont("Segoe UI", 22, bold=True)
    text = font.render("Vacuum Cleaner Simulation", True, HEADER_TEXT)
    screen.blit(text, (16, 4))
    # Draw a simple vacuum icon
    pygame.draw.circle(screen, ICON_COLOR, (width-32, 16), 12)
    pygame.draw.rect(screen, (200, 200, 200), (width-38, 10, 12, 12), border_radius=4)