
import pygame 
import sys 
from logger import log_event, log_state
from constants import SCREEN_WIDTH, SCREEN_HEIGHT 
from logger import log_state 
from player import Player 
from asteroid import Asteroid 
from asteroidfield import AsteroidField 
from logger import log_event 
from shot import Shot 
def main(): 
    pygame.init() 
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) 

    clock = pygame.time.Clock() 
    dt = 0.0                                                
    updatable = pygame.sprite.Group()    
    drawable = pygame.sprite.Group()     
    asteroids = pygame.sprite.Group() 
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable) 
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = (updatable,)
    asteroid_field = AsteroidField()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2) 
  

    while True:
        log_state()                                         
        for event in pygame.event.get():                    
            if event.type == pygame.QUIT:                   
                return                                      
        updatable.update(dt)

        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()
                    break # Exit the inner loop to avoid modifying the group while iterating

        screen.fill("black")                                
        for obj in drawable:                                
            obj.draw(screen)                                
        pygame.display.flip()                               
        dt = clock.tick(60) / 1000.0                        
   

if __name__ == "__main__":                                    
    main()                                                     
   


