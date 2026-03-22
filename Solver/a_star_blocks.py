# DOES NOT HANDLE CONVERGENCE OF 2 INDICIES ON DESTINATION
# SEMI-WORKING

import numpy as np
import pyperclip  # Helps in pasting from the clipboard
import pygame
import sys

print("PASTING CLIPBOARD AND ASSUMING IT IS MAZE CODE")
TILE_SIZE, GRID_DIM, ENCODED_GRID = pyperclip.paste().split("|")
TILE_SIZE = int(TILE_SIZE)
GRID_DIM = pygame.Vector2(eval(GRID_DIM))

SCREEN_SIZE = GRID_DIM * TILE_SIZE
GRID = [[]]
row_idx = 0

for tile_idx, tile in enumerate(list(ENCODED_GRID)):
    col_idx = tile_idx % GRID_DIM.x

    if col_idx == 0:
        row_idx += 1
        GRID.append([])

    tile = int(tile)
    GRID[row_idx].append(tile)

GRID.pop(0)
DESTINATION = GRID_DIM - pygame.Vector2(2, 2)

is_wall = lambda x, y: (not ((x + 1) % 2)) & (not ((y + 1) % 2))
unvisited = {(x, y) if tile else "X" for y, row in enumerate(GRID) for x, tile in enumerate(row)}
unvisited.remove("X")

pygame.init()
screen = pygame.display.set_mode(SCREEN_SIZE)
clock = pygame.time.Clock()

mode = "searching"

def draw_grid():
    for y_axis, row in enumerate(GRID):
        for x_axis, is_not_wall in enumerate(row):
            pos = x_axis * TILE_SIZE, y_axis * TILE_SIZE

            if not is_not_wall:
                pygame.draw.rect(screen, "#454545", (pos, (TILE_SIZE, TILE_SIZE)))
                continue

            if (x_axis, y_axis) in unvisited:
                pygame.draw.rect(screen, "#dddddd", (pos, (TILE_SIZE, TILE_SIZE)))

def tick():
    global mode

    if mode == "searching":
        global indicies, unvisited
        new_indicies = []

        for index, *path in indicies:

            neighbors = {
                tuple(index + pygame.Vector2(1, 0)),
                tuple(index + pygame.Vector2(-1, 0)),
                tuple(index + pygame.Vector2(0, 1)),
                tuple(index + pygame.Vector2(0, -1))
            }

            unvisited_neighbors = set(unvisited) & neighbors
            index = tuple(index)

            if index in unvisited: unvisited.remove(index)
            else: continue  # 2 indicies are trying to come to same path

            for unvisited_neighbor in unvisited_neighbors:
                new_path = path
                new_path.append(unvisited_neighbor)
                new_indicies.append((unvisited_neighbor, *new_path))

                if unvisited_neighbor == DESTINATION:
                    unvisited = new_path
                    mode = "done"
                    indicies = [(DESTINATION, "X")]
                    break

        if mode == "searching":  # Mode changes mid way throught first if
            indicies = [(pygame.Vector2(new_index), *path) for new_index, *path in new_indicies]

def draw_indicies():
    for index, *_ in indicies:
        pygame.draw.rect(screen, "#777777", (index * TILE_SIZE, (TILE_SIZE, TILE_SIZE)))

def update():
    draw_grid()
    draw_indicies()
    tick()

indicies = [(pygame.Vector2(1, 1), 0, (0, 0))]

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    clock.tick(560)
    screen.fill("#101010")
    update()
    pygame.display.flip()
