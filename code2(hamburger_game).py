import pygame, sys
from pygame.locals import *
import random
pygame.init()

game_clock = pygame.time.Clock ()

pygame.mixer.music.load("pygame/background.mp3")
pygame.mixer.music.play()

game_over_sound = pygame.mixer.Sound("pygame/game_over.mp3")

game = pygame.display.set_mode(
    (600,600),
    0,
    32
)

pygame.display.set_caption("Running Fruit")
PrimaryFont = pygame.font.SysFont('Arial', 30)
text_game_over = PrimaryFont.render("Game Over Press the R key to continue.",True, (225,0,0))

background_image = pygame.image.load("pygame/background.jpg")
background_image = pygame.transform.scale(background_image, (600, 600))

pleyer_image = pygame.image.load("pygame/player.png")
pleyer_image = pygame.transform.scale(pleyer_image, (70, 70))


squeres_list = []
player_position_x = 300
player_position_y = 300
counter = 10
is_game_over = False
score_count=0
best_score=0

while True :
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

    
    if is_game_over == True:
        game.fill([0,0,0])
        game.blit(text_game_over, [ 100,300])

        score_text = PrimaryFont.render(f"Your score is : {score_count}", True , (250,255,255))
        game.blit(score_text,  [250,400])
        
        best_score_text = PrimaryFont.render(f"Your Best Score is: {best_score}", True , (250,255,255))
        game.blit(best_score_text , [250,450])

        if score_count > best_score :
            best_score = score_count

        clicked_keys = pygame.key.get_pressed()
        if clicked_keys[K_r]:
            is_game_over = False
            score_count = 0
            squeres_list = []
            player_position_x = 300
            player_position_y = 300
            counter = 10
            pygame.mixer.music.play()

    else:
        game.blit(background_image, (0,0))

        score_text = PrimaryFont.render(f"Your score is : {score_count}", True , (0,0,0))
        game.blit(score_text,  [40,35])

        best_score_text = PrimaryFont.render(f"Your Best Score is: {best_score}", True , (0,0,0))
        game.blit(best_score_text , [40,85])
        

        clicked_keys = pygame.key.get_pressed()

        if clicked_keys[K_UP]:
            player_position_y -=5
        if clicked_keys[K_DOWN]:
            player_position_y +=5
        if clicked_keys[K_LEFT]:
            player_position_x -=5
        if clicked_keys[K_RIGHT]:
            player_position_x +=5
        game.blit(pleyer_image, [player_position_x, player_position_y])

        player_rect = pygame.Rect(
            player_position_x +10,
            player_position_y +10,
            50,50
        )
        counter -= 1
        if counter < 0 :
            new_square = {
                "x": random.randint(100,500) , 
                "y": -100
            }
            squeres_list.append(new_square)
            counter = 10
        for square in squeres_list  :
            square["y"] +=7
            if square["y"] > 600:
                squeres_list.remove(square)
                score_count += 1
            else:
                square_rect = pygame.Rect(
                    square["x"] + 3,
                    square["y"] + 3,
                    39, 39
                )
                
                hamburger_image = pygame.image.load("pygame/hamburger.png")

                hamburger_image = pygame.transform.scale(hamburger_image, (45,45))

                game.blit(hamburger_image, [square["x"],square["y"]])

                if player_rect.colliderect(square_rect):
                    is_game_over = True

    pygame.mixer.music.stop()
    game_over_sound.play()

    game_clock.tick(30)

    pygame.display.update()
