import pygame
import random

pygame.init()
WIDTH, HEIGHT = 626, 742
FPS = 60
BG = 156, 158, 166
BLACK = 0, 0, 0
SQUARE_COLOUR = 140, 152, 119
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Weird Tetris")
block = []
frames = 0
speed = 48
original_speed = speed

blocks_key = {}
blocks_grid = []

o = [[1, 1],
     [1, 1]]

ai = [[1, 1, 1, 1]]

s = [[0, 1, 1],
     [1, 1, 0]]

z = [[1, 1, 0],
     [0, 1, 1]]

l = [[0, 0, 1],
     [1, 1, 1]]

j = [[1, 0, 0],
     [1, 1, 1]]

t = [[1, 1, 1],
     [0, 1, 0]]

squares = []
letters = ['o', 'ai', 's', 'z', 'l', 'j', 't']
current_shape = []

move = True
move_down = True

FONT = pygame.font.SysFont(None, 50)
BIG_FONT = pygame.font.SysFont(None, 100)

dead = False
layers = 0

down = False

points = 0

linebreaks = 0

line_to_ten = 0

pause = False

next_block = []

next_letter_name = ''


def make_blocks_key():
    global blocks_key, blocks_grid

    temp = []

    for y in range(20):
        for x in range(10):
            blocks_key[((x * 37) + 4, ((y * 37) + 2))] = (x, y)

    for y in range(20):
        for x in range(10):
            temp.append(0)
        blocks_grid.append(temp)
        temp = []


def make_squares():
    global squares

    x = 10
    y = 20
    x_point = 4
    y_point = 2

    for _ in range(y):
        for _ in range(x):
            squares.append((pygame.Rect(x_point, y_point, 35, 35), pygame.Rect(x_point + 4, y_point + 4, 27, 27)))
            x_point += 37
        x_point = 4
        y_point += 37


def make_block():
    global block, current_shape
    letter_name = random.choice(letters)
    letter = eval(letter_name)
    current_shape = eval(letter_name)
    block = []
    blit_height = -len(letter) * 37 + 2
    original_blit_length = 37 * 4 + 4
    blit_length = 37 * 4 + 4
    for i in letter:
        for _ in i:
            if _ == 1:
                block.append((pygame.Rect(blit_length, blit_height, 35, 35), pygame.Rect(blit_length + 4,
                                                                                         blit_height + 4, 27, 27)))
            blit_length += 37
        blit_height += 37
        blit_length = original_blit_length


def make_next_block():
    global next_block, next_letter_name
    next_block = []
    next_letter_name = random.choice(letters)
    letter = eval(next_letter_name)
    blit_height = -len(letter) * 37 + 2
    original_blit_length = 37 * 4 + 4
    blit_length = 37 * 4 + 4
    for i in letter:
        for _ in i:
            if _ == 1:
                next_block.append((pygame.Rect(blit_length, blit_height, 35, 35), pygame.Rect(blit_length + 4,
                                                                                              blit_height + 4, 27, 27)))
            blit_length += 37
        blit_height += 37
        blit_length = original_blit_length


def move_block_down():
    for outline, inside in block:
        outline.y += 37
        inside.y += 37


def hard_drop():
    global frames
    while can_go_down():
        move_block_down()


def blocks_go_down():
    for num_1, gy in enumerate(blocks_grid):
        for num_2, gx in enumerate(gy):
            if gx == 1 and num_1 != 19:
                if blocks_grid[num_1 + 1][num_2] == 0:
                    blocks_grid[num_1][num_2] = 0
                    blocks_grid[num_1 + 1][num_2] = 1


def draw():
    WIN.fill(BG)

    for outline, inside in squares:
        pygame.draw.rect(WIN, SQUARE_COLOUR, outline, 2)
        pygame.draw.rect(WIN, SQUARE_COLOUR, inside)

    for outline, inside in block:
        pygame.draw.rect(WIN, BLACK, outline, 2)
        pygame.draw.rect(WIN, BLACK, inside)

    down_block = []

    for by, line in enumerate(blocks_grid):
        for bx, square in enumerate(line):
            if square == 1:
                down_block.append((pygame.Rect((bx * 37) + 4, (by * 37) + 2, 35, 35),
                                   pygame.Rect((bx * 37) + 8, (by * 37) + 6, 27, 27)))

    for outline, inside in down_block:
        pygame.draw.rect(WIN, BLACK, outline, 2)
        pygame.draw.rect(WIN, BLACK, inside)

    points_text = FONT.render(f"Points: {points}", 1, BLACK)

    linebreaks_text = FONT.render(f'Cleans: {linebreaks}', 1, BLACK)

    level_text = FONT.render(f'Level: {linebreaks // 10}', 1, BLACK)

    next_text = FONT.render('Next Block:', 1, BLACK)

    WIN.blit(points_text, (378, 10))

    WIN.blit(linebreaks_text, (378, 130))

    WIN.blit(level_text, (378, 250))

    WIN.blit(next_text, (378, 370))

    small_squares = []

    x_block, y_block = 408, 415

    for _ in range(2):
        for _ in range(4):
            small_squares.append((pygame.Rect(x_block, y_block, 35, 35),
                                  pygame.Rect(x_block + 4, y_block + 4, 27, 27)))
            x_block += 37
        x_block = 408
        y_block += 37

    for outline, inside in small_squares:
        pygame.draw.rect(WIN, SQUARE_COLOUR, outline, 2)
        pygame.draw.rect(WIN, SQUARE_COLOUR, inside)

    draw_next_block = eval(next_letter_name)
    x_block, y_block = 408, 415
    next_squares = []

    for i in draw_next_block:
        for grid in i:
            if grid == 1:
                next_squares.append((pygame.Rect(x_block, y_block, 35, 35),
                                     pygame.Rect(x_block + 4, y_block + 4, 27, 27)))
            x_block += 37
        x_block = 408
        y_block += 37

    for outline, inside in next_squares:
        pygame.draw.rect(WIN, BLACK, outline, 2)
        pygame.draw.rect(WIN, BLACK, inside)

    if pause:
        pause_text = BIG_FONT.render('PAUSED', 1, BLACK)
        WIN.blit(pause_text, ((WIDTH // 2) - (pause_text.get_width() // 2),
                              (HEIGHT // 2) - (pause_text.get_height() // 2)))


def turn_block():
    global current_shape, block

    if current_shape == o:
        return

    heights = []
    sides = []
    current_shape = [list(row) for row in zip(*current_shape[::-1])]
    new_block = []

    for outline, _ in block:
        heights.append(outline.y)
        sides.append(outline.x)

    the_height = min(heights)
    the_width = min(sides)
    original_min_width = min(sides)

    for i in current_shape:
        for _ in i:
            if _ == 1:
                new_block.append((pygame.Rect(the_width, the_height, 35, 35), pygame.Rect(the_width + 4,
                                                                                          the_height + 4, 27, 27)))
            the_width += 37
        the_height += 37
        the_width = original_min_width
    for outline, _ in new_block:
        if outline.x + 35 > (WIDTH - 250):
            return
        elif outline.x < 4:
            return
        down_grid_x, down_grid_y = ((outline.x - 4) // 37), (outline.y - 2) // 37
        if down_grid_y < 0:
            continue
        if blocks_grid[down_grid_y][down_grid_x] == 1:
            return

    block = new_block


def move_block(keys_pressed):
    global move, move_down

    if (keys_pressed[pygame.K_LEFT] or keys_pressed[pygame.K_a]) and move and can_go_left():
        for outside, inside in block:
            inside.x -= 37
            outside.x -= 37
        move = False

    if (keys_pressed[pygame.K_RIGHT] or keys_pressed[pygame.K_d]) and move and can_go_right():
        for outside, inside in block:
            inside.x += 37
            outside.x += 37
        move = False

    if (keys_pressed[pygame.K_DOWN] or keys_pressed[pygame.K_s]) and move_down and can_go_down():
        for outside, inside in block:
            inside.y += 37
            outside.y += 37
        move_down = False

    # can make an all the way down one with space


def can_go_down():
    for outline, _ in block:
        down_grid_x, down_grid_y = (outline.x - 4) // 37, ((outline.y - 2) // 37) + 1
        if down_grid_y < 0:
            continue
        if outline.y + 35 == HEIGHT - 2:
            return False
        if blocks_grid[down_grid_y][down_grid_x] == 1:
            return False

    return True


def die():
    global block, frames, dead, layers, down, blocks_grid, move, move_down, points, linebreaks, speed, line_to_ten

    if dead is None:
        frames = 0
        block = []
        dead = True

    if not down:
        if frames == 3:
            layers += 1
            y = HEIGHT - (layers * 37)
            for x in range(10):
                px = (x * 37) + 4
                block.append((
                    pygame.Rect(px, y, 35, 35),
                    pygame.Rect(px + 4, y + 4, 27, 27)
                ))
            frames = 0

    WIN.fill(BG)

    for outline, inside in squares:
        pygame.draw.rect(WIN, SQUARE_COLOUR, outline, 2)
        pygame.draw.rect(WIN, SQUARE_COLOUR, inside)

    for outline, inside in block:
        pygame.draw.rect(WIN, BLACK, outline, 2)
        pygame.draw.rect(WIN, BLACK, inside)

    frames += 1
    if layers == 20:
        down = True

    if down:
        if layers == 0:
            frames = 0
            block = []
            dead = False
            layers = 0
            down = False
            move = True
            move_down = True
            points = 0
            linebreaks = 0
            speed = original_speed
            line_to_ten = 0
            blocks_grid = []
            make_blocks_key()
            make_block()
            return
        if frames == 3:
            for _ in range(10):
                block.pop()
            frames = 0
            layers -= 1


def lock_block():
    global block, dead, points

    for (outline, inside) in block:
        down_grid_x, down_grid_y = (outline.x - 4) // 37, (outline.y - 2) // 37
        if down_grid_y < 0:
            dead = None
        blocks_grid[down_grid_y][down_grid_x] = 1
    points += 10
    block = []


def can_go_left():
    for outline, _ in block:
        if outline.x == 4:
            return False
        down_grid_x, down_grid_y = ((outline.x - 4) // 37) - 1, (outline.y - 2) // 37
        if down_grid_y < 0:
            continue
        if blocks_grid[down_grid_y][down_grid_x] == 1:
            return False

    return True


def can_go_right():
    for outline, _ in block:
        if outline.x == WIDTH - 39 - 250:
            return False
        down_grid_x, down_grid_y = ((outline.x - 4) // 37) + 1, (outline.y - 2) // 37
        if down_grid_y < 0:
            continue
        if blocks_grid[down_grid_y][down_grid_x] == 1:
            return False

    return True


def line_break():
    global points, linebreaks, line_to_ten, speed

    how_many_ones = 0
    how_many_lines = 0
    for line_num, line in enumerate(blocks_grid):
        for square in line:
            if square == 1:
                how_many_ones += 1
        if how_many_ones == 10:
            blocks_grid.pop(line_num)
            blocks_grid.insert(0, [0] * 10)
            how_many_lines += 1
            linebreaks += 1
            line_to_ten += 1
            if line_to_ten == 10:
                line_to_ten = 0
                speed = max(1, speed - 5)
        how_many_ones = 0
    if how_many_lines == 1:
        points += 40 * ((linebreaks // 10) + 1)
    elif how_many_lines == 2:
        points += 100 * ((linebreaks // 10) + 1)
    elif how_many_lines == 3:
        points += 300 * ((linebreaks // 10) + 1)
    elif how_many_lines == 4:
        points += 1200 * ((linebreaks // 10) + 1)


def main():
    global frames, move, move_down, dead, speed, pause, block, current_shape, next_letter_name

    clock = pygame.time.Clock()
    run = True
    make_block()
    make_squares()
    move_frames = None
    move_down_frames = None
    make_blocks_key()
    make_next_block()
    while run:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            if event.type == pygame.KEYDOWN:
                if (event.key == pygame.K_UP or event.key == pygame.K_w) and not pause:
                    turn_block()
                if event.key == pygame.K_SPACE and not pause and not dead:
                    hard_drop()
                if event.key == pygame.K_p:
                    pause = not pause
        if not dead:
            draw()
            keydown = pygame.key.get_pressed()
            move_block(keydown)
            if not can_go_down():
                lock_block()
                block = next_block
                current_shape = eval(next_letter_name)
                frames = 0
                make_next_block()

            if not pause:
                blocks_go_down()

            if frames >= speed:
                if can_go_down() and pause == False:
                    move_block_down()
                    frames = 0

            if not pause:
                frames += 1

            if not move:
                if move_frames is None:
                    move_frames = 0
                move_frames += 1
                if move_frames == 10:
                    move_frames = None
                    move = True

            if not move_down:
                if move_down_frames is None:
                    move_down_frames = 0
                move_down_frames += 1
                if move_down_frames == 3:
                    move_down_frames = None
                    move_down = True
            line_break()

        if dead or dead is None:
            die()

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
