import pygame
import random
import sys
pygame.init()
#screen
WIDTH,HEIGHT=800,650
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Space Invaders")
clock = pygame.time.Clock()
#load assets
background = pygame.image.load("backg.png")
rocket_img = pygame.transform.scale(pygame.image.load("rocket.png"),(60,60))
enemy_img = pygame.transform.scale(pygame.image.load("enemy.png"),(40,40))
bullet_img = pygame.transform.scale(pygame.image.load("bullet.png"),(8,16))
shoot_sound = pygame.mixer.Sound("shoot.wav")
gameover_sound = pygame.mixer.Sound("gameover.wav")
win_sound = pygame.mixer.Sound("victory.wav")
pygame.mixer.music.load("arcade.wav")
pygame.mixer.music.play(-1) #loop forever
#colors
WHITE=(255,255,255)
#player setup
player=pygame.Rect(220,600,75,75)
player_speed=6
#object ist-stop several items
bullets =[]
enemies=[]
bullet_speed=10
enemy_speed=4
score=0
win_score=100
game_over=False
win=False
font=pygame.font.SysFont("Arial",24)
big_font=pygame.font.SysFont("Arial",50)
#enemy spwaning
SPWAN_EVENT=pygame.USEREVENT+1
pygame.time.set_timer(SPWAN_EVENT,900)
def spwan_enemy():
    #random position
    x=random.randint(0,WIDTH-40)
    enemies.append(pygame.Rect(x,0,40,40))
#reset game function
def reset():
    global bullets,enemies,scoree,game_oveer,win
    bullets=[]
    enemies=[]
    score=0
    game_over=False
    win=False
    player.x=220#resteing the players position
#display everything
def draw():
    screen.blit(pygame.transform.scale(background,(WIDTH,HEIGHT)),(0,0))
    #player
    screen.blit(rocket_img,player)
    #bullets
    for b in bullets:
        screen.blit(bullet_img,b)
    #enemies
    for e in enemies:
        screen.blit(enemy_img,e)
    #score text
    screen.blit(font.render(f"Score:{score}",True,WHITE),(10,10))
    #game over
    if game_over:
        screen.blit(big_font.render("GAME OVER",True,WHITE),(110,300))
    if win:
        screen.blit(big_font.render("YOU WIN!",True,WHITE),(110,300))
    #update screen
    pygame.display.update()
#main game loop
running=True
while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
            sys.exit()
        #display enemies at intervals
        if event.type==SPWAN_EVENT and not game_over and not win:
            spwan_enemy()
        #key press
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_SPACE and not game_over and not win:
                bullets.append(
                pygame.Rect(player.x+26,player.y,8,16)
            )
                shoot_sound.play
            if event.key==pygame.K_r:
                reset()
    #continous key press
    keys= pygame.key.get_pressed()
    #game logic
    if not game_over and not win:
        #player movement
        if keys[pygame.K_LEFT] and player.x>0:
            #move player to the left
            player.x-=player_speed
        if keys[pygame.K_RIGHT] and player.x<WIDTH-60:
            #MOVE PLAYER TO RIIGHT
            player.x+=player_speed
        #bullet movement
        for b in bullets[:]:
            #move the bullets up
            b.y-=bullet_speed
            #remove bullet incase it does off screen
            if b.y<0:
                bullets.remove(b)
        #enemy movement
        for e in enemies[:]:
            #move down
            e.y+=enemy_speed
            #check if enemy is touching player
            if e.colliderect(player):
                game_over=True
                pygame.mixer.music.stop()#stop bg music
                gameover_sound.play()
            #remove the enemy if it leaves screen
            if e.y>HEIGHT:
                enemies.remove(e)
            #bull-enemy collision
            for b in bullets[:]:
                for e in enemies[:]:
                    if b.colliderect(e):
                        #remove bullet and enemy
                        bullets.remove(b)
                        enemies.remove(e)
                        #increase score
                        score+=5
                        if score>=win_score:
                            win=True
                            win_sound.play()
    #draw everything
    draw()
pygame.quit()