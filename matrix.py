import pygame
import random
import os
import sys
import multiprocessing
from screeninfo import get_monitors

def run_on_monitor(mx, my, mw, mh):
    os.environ['SDL_VIDEO_WINDOW_POS'] = f"{mx},{my}"
    pygame.init()

    FONT_SIZE = 16
    CHARS = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789@#$%^&*()"

    screen = pygame.display.set_mode((mw, mh), pygame.NOFRAME)
    font = pygame.font.SysFont("Courier New", FONT_SIZE, bold=True)

    cols = mw // FONT_SIZE
    drops = [random.randint(-50, 0) for _ in range(cols)]

    fade = pygame.Surface((mw, mh))
    fade.set_alpha(25)
    fade.fill((0, 0, 0))

    clock = pygame.time.Clock()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); return
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_ESCAPE, pygame.K_q):
                    pygame.quit(); return

        screen.blit(fade, (0, 0))

        for i in range(cols):
            char = random.choice(CHARS)
            y = drops[i] * FONT_SIZE

            # Bright white head
            screen.blit(font.render(char, True, (200, 255, 200)), (i * FONT_SIZE, y))

            drops[i] += 1
            if drops[i] * FONT_SIZE > mh and random.random() > 0.975:
                drops[i] = random.randint(-20, 0)

        pygame.display.flip()
        clock.tick(20)

if __name__ == "__main__":
    multiprocessing.freeze_support()
    monitors = get_monitors()
    procs = []
    for m in monitors:
        p = multiprocessing.Process(target=run_on_monitor, args=(m.x, m.y, m.width, m.height))
        p.start()
        procs.append(p)
    try:
        for p in procs:
            p.join()
    except KeyboardInterrupt:
        for p in procs:
            p.terminate()
