#--------------------Pygame--------------
#Pygame is a library in python used to make animations and games.
#It is mainly used for 2d game animation, although you can create the illusion of a 3d game
import time
import pygame
import random

#Steps basic structure 
#1. import pygame
#2. initialize pygame  : pygame.init()
#3. craete screen : pygame.dispay.set_mode((width, height))
#4. craete title pygame.dispaly.set_caption("GAMENAME")
#5. to load images : pygame.image.load()
#6. use while loop fpr loop to keep on going  while True
#7. we need to code cldoe screen : we have events in functiin pygame.event.get()
#events : QUIT, mouse press, mose relase, key press, key release
#use for loop to get all events. use if else to check whcih event teh person has used and perform teh action
#for i in pygame.eevnt.get():
#     if i.key==pygame.QUIT:
#.          pygame.quit()
#8. use pygame.display.update() to update the value



pygame.init()

pygame.mixer.init()


WIDTH, HEIGHT = 800, 800
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ballon pop-up game")
#Concept :  The balloon starts at the bottom of the screen and floats up until 

bg = pygame.image.load("background.png")
bg_real = pygame.transform.scale(bg, (WIDTH, HEIGHT))

balloon = pygame.image.load("Red_Balloon.png")
balloon_real = pygame.transform.scale(balloon, (100, 100))

heart = pygame.image.load("Heart_for_game.png")
heart_real = pygame.transform.scale(heart, (50, 50))

pixel_font = pygame.font.Font("PixelifySans-Regular.ttf", 48)

START_TIME = 90 
game_timer = START_TIME
start_ticks = pygame.time.get_ticks()  
pygame.mixer.music.load("background_track.mp3")
pygame.mixer.music.play(-1)

score = 0
balloon_x = random.randint(10, WIDTH - 10)
balloon_y = HEIGHT
balloon_speed = random.uniform(.25, .75)
pop_text_active = False
pop_text_x = 0
pop_text_y = 0
pop_text_timer = 0
lives = 5
def draw():
    global balloon_x
    global balloon_y
    global balloon_speed
    global pop_text_active
    global pop_text_timer
    global lives
    balloon_y -= balloon_speed
    if balloon_y <= -100:
        balloon_y = HEIGHT
        balloon_x = random.randint(10, WIDTH - 10)
        lives -= 1 
    win.blit(bg_real)
    win.blit(balloon_real, (balloon_x, balloon_y))
    text_surface = pixel_font.render(f"Score : {score}", False, (255, 255, 255))
    win.blit(text_surface, (10, 0))
    if pop_text_active:
        pop_surface = pixel_font.render("POP!", True, (255, 255, 0))
        win.blit(pop_surface, (pop_text_x, pop_text_y))
        time.sleep(.05)
        pop_text_timer -= 1
        if pop_text_timer <= 0:
            pop_text_active = False  
    timer_surface = pixel_font.render(f"Time: {game_timer}", True, (255, 255, 255))
    win.blit(timer_surface, (10, 50))  # Placed just below your score
    if start_ticks + START_TIME * 1000 <= pygame.time.get_ticks() or lives == 0:
        game_over_surface = pixel_font.render(f"""Game Over!
Score: {score}""", True, (255, 0, 0))
        win.blit(game_over_surface, (WIDTH // 2 - game_over_surface.get_width() // 2, HEIGHT // 2))
        pygame.display.update()
        time.sleep(3)
        pygame.quit()
    for i in range(lives):
        win.blit(heart_real, (750 - (i * 50), 10))




while True:
  
    seconds_passed = (pygame.time.get_ticks() - start_ticks) // 1000
    game_timer = START_TIME - seconds_passed

    if game_timer <= 0:
        game_timer = 0


    for i in pygame.event.get():
        if i.type == pygame.QUIT :
            pygame.quit()
        if i.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = i.pos
    
            if (balloon_x <= mouse_x <= balloon_x + 100 and 
                balloon_y <= mouse_y <= balloon_y + 100):
                
                score += 1
                
                pop_text_active = True
                pop_text_x = balloon_x + 20  
                pop_text_y = balloon_y + 30
                pop_text_timer = 30        
    
                balloon_y = HEIGHT
                balloon_x = random.randint(10, WIDTH - 110)


        
    draw()
    pygame.display.update()

