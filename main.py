import pygame
from constants import *
import player
import asteroid
import asteroidfield
import shot


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    player.Player.containers = (updatable, drawable)
    asteroidfield.AsteroidField.containers = updatable
    asteroid.Asteroid.containers = (asteroids, updatable, drawable)
    shot.Shot.containers = (updatable, drawable)

    ship = player.Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    field = asteroidfield.AsteroidField()

    clock = pygame.time.Clock()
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

        for a in asteroids:
            if a.collides(ship):
                print("Game over!")
                return

        pygame.display.flip()

        # fps limit
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
