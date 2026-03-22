import pyperclip  # Helps in copying to the clipboard
import pygame
import random
import sys

WALL_COLOR = "#232323"

TILE_SIZE = 4
GRID_DIM = pygame.Vector2(241, 241)
SCREEN_SIZE = GRID_DIM * TILE_SIZE

pygame.init()
screen = pygame.display.set_mode(SCREEN_SIZE)
clock = pygame.time.Clock()

is_wall = lambda x, y: (not ((x + 1) % 2)) & (not ((y + 1) % 2))

# {0: no-wall, 1: wall}
grid = [[is_wall(x, y) for x in range(int(GRID_DIM.x))] for y in range(int(GRID_DIM.y))]
path = []

visited = set()
unvisited = {((x, y) if is_wall(x, y) else "X") for x in range(int(GRID_DIM.x)) for y in range(int(GRID_DIM.y))}
unvisited.remove("X")

def draw_walls():
    for y_axis, row in enumerate(grid):
        for x_axis, is_not_wall in enumerate(row):

            if not is_not_wall:
                pos = x_axis * TILE_SIZE, y_axis * TILE_SIZE
                pygame.draw.rect(screen, WALL_COLOR, (pos, (TILE_SIZE, TILE_SIZE)))

index = pygame.Vector2(1, 1)
visited.add(tuple(index))
path.append(index)

def tick():
    global index, grid

    neighbors = {
        tuple(index + pygame.Vector2(2, 0)),
        tuple(index + pygame.Vector2(-2, 0)),
        tuple(index + pygame.Vector2(0, 2)),
        tuple(index + pygame.Vector2(0, -2))
    }

    # Stores the intersection of the 2 sets
    unvisited_neighbors = unvisited & neighbors

    if len(unvisited_neighbors) > 0:

        next_index = pygame.Vector2(*random.choice(list(unvisited_neighbors)))
        direction = (next_index - index) * 0.5

        # Removes the wall
        wall = index + direction
        grid[int(wall.y)][int(wall.x)] = 1

        index = next_index
        visited.add(tuple(next_index))
        unvisited.remove(tuple(next_index))
        path.append(index)

    elif len(path) > 0:  # Backtracking
        index = path.pop()

    else:
        code = f"{TILE_SIZE}|{tuple(GRID_DIM)}|"

        for row in grid:
            for tile in row:
                code += str(int(tile))

        pyperclip.copy(code)
        print("DONE. CODE COPIED TO CLIPBOARD.")
        pyperclip.paste()

def update():
    tick()
    pygame.draw.rect(screen, "#aaaaaa", (index * TILE_SIZE, (TILE_SIZE, TILE_SIZE)))
    draw_walls()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    clock.tick(560)
    screen.fill("#101010")
    update()
    pygame.display.flip()
