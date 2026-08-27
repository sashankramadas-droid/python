import sys
import random
import pygame


pygame.init()


WIDTH, HEIGHT = 1600, 800
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Rock, Paper, Scissors")

regular_font = pygame.font.Font("cool.ttf", 50)
rock = pygame.image.load("rock.png")
rock_real = pygame.transform.scale(rock, (200, 100))
paper = pygame.image.load("paper.png")
paper_real = pygame.transform.scale(paper, (100, 100))
scissors = pygame.image.load("scissors.png")
player_score = 0
computer_score = 0
def draw():
    win.fill((255, 253, 208)) 
    pygame.draw.rect(win, "white", (10, 355, 200, 200))
    title = regular_font.render("ROCK, PAPER, SCISSORS", True, (0, 0, 0))
    win.blit(title, (0,0))
    win.blit(rock_real, (0, 80)) 
    win.blit(paper_real, (200, 80)) 
    win.blit(scissors, (300, 60))
    Directions = regular_font.render("Press 1 for rock, 2 for scissors, 3 for paper, and 4 to quit", True, (0, 0, 0))
    win.blit(Directions, (0, 250))
    Score = regular_font.render(f"Player score : {player_score} | Computer score : {computer_score}", True, (0, 0, 0))
    win.blit(Score, (0, 300))
    pygame.display.update()


running = True
clock = pygame.time.Clock()
while running:
    draw()
    player_response = None
    clock.tick(60)
    computer_response = random.choice(["Rock", "Paper", "Scissors"])
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_4:
                running = False
            if event.key == pygame.K_1:
                player_response="Rock"
                win.blit(rock_real, (20, 400))
            if event.key == pygame.K_2:
                player_response="Scissors"
            if event.key == pygame.K_3:
                player_response="Paper"     
    # Player Wins
    if player_response=="Rock" and computer_response=="Scissors":
        player_score += 1
    if player_response=="Paper" and computer_response=="Rock":
        player_score += 1
    if player_response=="Scissors" and computer_response=="Paper":
        player_score += 1
    # Computer Wins
    if player_response=="Rock" and computer_response=="Paper":
        computer_score += 1
    if player_response=="Paper" and computer_response=="Scissors":
        computer_score += 1
    if player_response=="Scissors" and computer_response=="Rock":
        computer_score += 1
    
    pygame.display.update()
pygame.quit()
sys.exit()