import pygame
import random
import sys
pygame.init()
#screen
WIDTH,HEIGHT=800,650
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.ste_caption("Space Invaders")
clock = pygame.time.Clock()
#load assets
background = pygame.image.load("backg.png")
rocket_img = pygame.transform.scale(pygame.image.load("rocket.png"),(60,60))
enemy_img = pygame.transform.scale(pygame.image.load("enemy.png"),(40,40))
bullet_img = pygame.transform.scale(pygame.image.load("bulet.png"),(8,16))
shoot_sound = pygame.mixer.Sound("shoot.wav")
gameover_sound = pygame.mixer.Sound("gameover.wav")
win_sound = pygame.mixer.Sound("victory.wav")
pygame.mixer.music.load("arcade.wav")
pygame.mixer.music.play(-1) #loop forever