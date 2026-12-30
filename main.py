import pygame as pg

import config

# automatically initalizes the display
pg.init()

screen = pg.display.set_mode((config.SCREEN_WIDTH, config.SCREEN_HEIGHT))
pg.display.set_caption("TIC - TAC - TOE")
clock = pg.time.Clock()
running = True
delta_time = 0

player_pos = pg.Vector2(screen.get_width() / 2, screen.get_height() / 2)

while running:

    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

    screen.fill("black")

    pg.draw.circle(screen, "purple", player_pos, 40)

    # first vertical line
    line_start_pos = pg.Vector2(screen.get_width() / 3, screen.get_height())
    line_end_pos = pg.Vector2(screen.get_width() / 3, 0)
    pg.draw.line(screen, "white", line_start_pos, line_end_pos)

    # second vertical line
    line_start_pos = pg.Vector2((screen.get_width() / 3) * 2, screen.get_height())
    line_end_pos = pg.Vector2((screen.get_width() / 3) * 2, 0)
    pg.draw.line(screen, "white", line_start_pos, line_end_pos)

    # first horizontal line
    line_start_pos = pg.Vector2(0, screen.get_height() / 3)
    line_end_pos = pg.Vector2(screen.get_width(), screen.get_height() / 3)
    pg.draw.line(screen, "white", line_start_pos, line_end_pos)

    # second horizontal line
    line_start_pos = pg.Vector2(0, (screen.get_height() / 3) * 2)
    line_end_pos = pg.Vector2(screen.get_width(), (screen.get_height() / 3) * 2)
    pg.draw.line(screen, "white", line_start_pos, line_end_pos)

    # pg.draw.lines(screen, "white", False, [(200, 200), (300, 300), (400, 400)], width=2)

    keys = pg.key.get_pressed()
    if keys[pg.K_w]:
        player_pos.y -= 300 * delta_time
    if keys[pg.K_a]:
            player_pos.x -= 300 * delta_time
    if keys[pg.K_s]:
            player_pos.y += 300 * delta_time
    if keys[pg.K_d]:
            player_pos.x += 300 * delta_time

    pg.display.flip()

    delta_time = clock.tick(60) / 1000

# automatically closes the display
pg.quit()