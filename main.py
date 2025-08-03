import pygame
from constants import *
import player


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    player.Player.containers = (updatable, drawable)

    clock = pygame.time.Clock()
    ship = player.Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    dt = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        # update
        updatable.update(dt)
        # draw
        for item in drawable:
            item.draw(screen)

        pygame.display.flip()

        # fps limit
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
