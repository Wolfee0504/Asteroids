import pygame
import sys
from constants import *
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from circleshape import CircleShape
from shot import Shot




def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print ("Screen width: 1280")
    print ("Screen height: 720")
    pygame.init()
    screen=pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock=pygame.time.Clock()
    dt = 0.0

    drawable = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()



    Player.containers = (updatable, drawable)        
    Asteroid.containers = (asteroids, drawable, updatable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (updatable, drawable, shots)


    player=Player(x = SCREEN_WIDTH / 2, y = SCREEN_HEIGHT / 2    )
    field = AsteroidField()
    print("asteroidfield has been called")


    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updatable.update(dt)
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print ("Game over!")
                sys.exit()

        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()

        screen.fill("black")
        for sprites in drawable:
            sprites.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000
       


if __name__ == "__main__":
    main()
