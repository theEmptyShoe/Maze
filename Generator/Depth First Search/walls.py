import pygame
import random
import sys

WALL_COLOR = "#232323"

TILE_SIZE = 32
TILE_PADDING = TILE_SIZE / 8
GRID_DIM = pygame.Vector2(30, 30)
SCREEN_SIZE = GRID_DIM * TILE_SIZE

pygame.init()
screen = pygame.display.set_mode(SCREEN_SIZE)
clock = pygame.time.Clock()

# 4-digit-binary(left-right-up-down)  --> {1: wall, 0: no-wall}
grid = [[0b1111 for _ in range(int(GRID_DIM.x))] for _ in range(int(GRID_DIM.y))]
visited = set()
unvisited = {(x, y) for x in range(int(GRID_DIM.x)) for y in range(int(GRID_DIM.y))}
path = []

direction_map = {
    (1, 0): 0b0100,
    (-1, 0): 0b1000,
    (0, 1): 0b0001,
    (0, -1): 0b0010
}

def draw_walls():
    for y_axis, row in enumerate(grid):
        for x_axis, tile in enumerate(row):

            if tile & 0b1000:
                wall_pos = pygame.Vector2(x_axis * TILE_SIZE, y_axis * TILE_SIZE)
                pygame.draw.rect(screen, WALL_COLOR, (wall_pos, (TILE_PADDING * 0.5, TILE_SIZE)))

            if tile & 0b0100:
                wall_pos = pygame.Vector2((x_axis + 1) * TILE_SIZE - 0.5 * TILE_PADDING, y_axis * TILE_SIZE)
                pygame.draw.rect(screen, WALL_COLOR, (wall_pos, (TILE_PADDING * 0.5, TILE_SIZE)))

            if tile & 0b0010:
                wall_pos = pygame.Vector2(x_axis * TILE_SIZE, y_axis * TILE_SIZE)
                pygame.draw.rect(screen, WALL_COLOR, (wall_pos, (TILE_SIZE, TILE_PADDING * 0.5)))

            if tile & 0b0001:
                wall_pos = pygame.Vector2(x_axis * TILE_SIZE, (y_axis + 1) * TILE_SIZE - 0.5 * TILE_PADDING)
                pygame.draw.rect(screen, WALL_COLOR, (wall_pos, (TILE_SIZE, TILE_PADDING * 0.5)))

index = pygame.Vector2(0, 0)
visited.add(tuple(index))
unvisited.remove(tuple(index))
path.append(index)

def tick():
    global index

    neighbors = {
        tuple(index + pygame.Vector2(1, 0)),
        tuple(index + pygame.Vector2(-1, 0)),
        tuple(index + pygame.Vector2(0, 1)),
        tuple(index + pygame.Vector2(0, -1))
    }

    # Stores the intersection of the 2 sets
    unvisited_neighbors = unvisited & neighbors

    if len(unvisited_neighbors) > 0:

        next_index = pygame.Vector2(random.choice(list(unvisited_neighbors)))
        direction = direction_map[tuple(next_index - index)]
        opp_direction = direction_map[tuple(index - next_index)]

        # Removes the wall
        grid[int(index.y)][int(index.x)] &= ~direction
        grid[int(next_index.y)][int(next_index.x)] &= ~opp_direction

        index = pygame.Vector2(*next_index)
        visited.add(tuple(next_index))
        unvisited.remove(tuple(next_index))
        path.append(index)

    elif len(path) > 0:  # Backtracking
        index = path.pop()

    else:
        print("DONE")

def update():
    tick()
    pos = index * TILE_SIZE + 0.5 * pygame.Vector2(TILE_PADDING, TILE_PADDING)
    pygame.draw.rect(screen, "#aaaaaa", (pos, (TILE_SIZE - TILE_PADDING, TILE_SIZE - TILE_PADDING)))
    draw_walls()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    clock.tick(120)
    screen.fill("#101010")
    update()
    pygame.display.flip()
