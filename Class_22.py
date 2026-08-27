import pygame
import random
import time
import sys

pygame.init()

WIDTH, HEIGHT = 1600, 800
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy bird")

sky = pygame.image.load("BLUE_SKY.jpg")
sky_real = pygame.transform.scale(sky, (WIDTH, HEIGHT))

platform = pygame.image.load("GRASS_GAME.png")
platform_real = pygame.transform.scale(platform, (WIDTH + 280, 700))
platform_rect = pygame.Rect(-70, 750, platform_real.get_width(), platform_real.get_height())

bird = pygame.image.load("flappy_bird.png")
bird_real = pygame.transform.scale(bird, (100, 100))


player_y = 100
score = 0
pixel_font = pygame.font.Font("PixelifySans-Regular.ttf", 48)
bird_gravity = .1
bird_velocity = 0
player_x = 50
flappy_bird = pygame.Rect(player_x, player_y, bird_real.get_width(), bird_real.get_height())

long_pipe = pygame.image.load("LONG_PIPE.png")
top_pipe = pygame.transform.flip(long_pipe, True, True) 
bird_mask = pygame.mask.from_surface(bird_real)
long_mask = pygame.mask.from_surface(long_pipe)
top_mask = pygame.mask.from_surface(top_pipe)

# Concept : 
# 2 pipes per point goes on forever unless the player hits Q. Then it will show the ending screen and final score
# Maybe, we can save the highscore in a table using th update evrytime. It will also tel you if 
# If you beat your previous high score or not
# or we can have a timer for 2:00. once it is done the game will end.
class Pipe:
    def __init__(self):
        self.x=WIDTH
        self.height = 0
        self.width=70
        self.gap=100
        self.speed=3
        self.choice=random.choice([1, 2])
        if self.choice==1:
            self.y_top = -100
            self.y_long = 600
        if self.choice==2:
            self.y_top = -300
            self.y_long = 400
        global top_pipe_rect
        global long_pipe_rect
        top_pipe_rect=pygame.Rect(self.x, self.y_top, top_pipe.get_width(), top_pipe.get_height())
        long_pipe_rect=pygame.Rect(self.x, self.y_long, long_pipe.get_width(), long_pipe.get_height())
        self.top_y = random.randint(300, 500)
    def blit_pipes(self):
        if self.choice == 1:
            win.blit(long_pipe, (self.x, self.y_long))
            win.blit(top_pipe, (self.x, self.y_top))

        elif self.choice == 2:
            win.blit(long_pipe, (self.x, self.y_long))
            win.blit(top_pipe, (self.x, self.y_top))
    def move(self):
        self.x -= self.speed
        #move the rectangles
        top_pipe_rect.x= self.x
        long_pipe_rect.x=self.x
        top_pipe_rect.y= self.y_top
        long_pipe_rect.y=self.y_long
        if self.x < -100:
            self.x = WIDTH
            self.choice = random.choice([1, 2])
            if self.choice==1:
                self.y_top = -100
                self.y_long = 600
            if self.choice==2:
                self.y_top = -300
                self.y_long = 400
    def end(self):
        global game_over
        game_over = True
    

    
        
pipe = Pipe()     
        


def draw():
    if game_over:
        time.sleep(2)
        win.fill("black")
        text_surface2 = pixel_font.render(f"Game over", False, (255, 0, 0))
        win.blit(text_surface2, (WIDTH // 2 - 100, HEIGHT // 2))
    else:
        win.blit(sky_real, (0, 0))
        win.blit(platform_real, (-200, 400))
        win.blit(bird_real, (player_x, player_y))
        text_surface = pixel_font.render(f"Score : {score}", False, (255, 255, 255))
        win.blit(text_surface, (10, 0))
        

game_over = False
clock = pygame.time.Clock()
while True:
    clock.tick(60)
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if i.type == pygame.KEYDOWN:
            if i.key == pygame.K_SPACE:
                bird_velocity -= 5
        if i.type == pygame.KEYUP:
            bird_velocity -= .25
    if not game_over:
        bird_velocity += bird_gravity
        player_y += bird_velocity
        flappy_bird.y = player_y
        flappy_bird.x = player_x
        if flappy_bird.colliderect(platform_rect):
            game_over = True
        if player_y < -70:
            game_over = True
    draw()
    pipe.blit_pipes()
    pipe.move()
    offset_t=(top_pipe_rect.x - flappy_bird.x, top_pipe_rect.y-flappy_bird.y)
    offser_b=(long_pipe_rect.x - flappy_bird.x, long_pipe_rect.y-flappy_bird.y)

    if bird_mask.overlap(top_mask, offset_t):
        pipe.end()

    if bird_mask.overlap(long_mask, offser_b):
        pipe.end()

    if flappy_bird.x == long_pipe_rect.x + 100 :
       score+=1
        
    
    pygame.display.update()