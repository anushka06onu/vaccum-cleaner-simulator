import pygame
import sys
from vacuum import Vacuum
from room import Room
from ui import draw_grid, draw_vacuums, draw_header, draw_gradient_bg

# Constants
ROWS, COLS = 32, 32
CELL_SIZE = 20

pygame.init()
screen = pygame.display.set_mode((COLS * CELL_SIZE, ROWS * CELL_SIZE + 32))
pygame.display.set_caption("Vacuum Cleaner Simulation")

# Initialize room and vacuums
room = Room(ROWS, COLS)
vacuums = [
    Vacuum(0, 0, 3, room, 0),
    Vacuum(0, COLS - 1, 2, room, 1),
    Vacuum(ROWS - 1, COLS - 1, 1, room, 2),
    Vacuum(ROWS - 1, 0, 0, room, 3)
]

clock = pygame.time.Clock()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    for vac in vacuums:
        vac.clean()
        vac.move()

    draw_gradient_bg(screen, COLS * CELL_SIZE, ROWS * CELL_SIZE + 32)
    draw_header(screen, COLS * CELL_SIZE)
    draw_grid(screen, room, CELL_SIZE)
    draw_vacuums(screen, vacuums, CELL_SIZE)
    pygame.display.flip()
    clock.tick(5)