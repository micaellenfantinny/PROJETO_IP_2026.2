# Codigo para controlar a movimentacao do personagem

import pygame
from pygame.locals import *
from sys import exit

pygame.init()

#apenas pra fim de entendimento
# config de tela
largura = 1050
altura = 730
largura_boneco = 40
altura_boneco = 40

jogo = pygame.display.set_mode((largura, altura))\

#posicao inicial do personagem
x = 200
y = (altura - altura_boneco)/2

#loop principal
while True:
    jogo.fill((0, 0, 0))

    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            exit()

        if event.type == KEYDOWN:
            y_inicial = y
            if event.key == K_SPACE:
               y -= 40
            if y != y_inicial:
                y = y_inicial

            if event.key == K_w or event.key == K_UP:
                delta_y = 0
                while delta_y < altura/3:
                    y -= 1/4
                    delta_y += 1/4
                if y < altura/6 - 20:
                    y = altura/6 - 20
            if event.key == K_s or event.key == K_DOWN:
                delta_y = 0
                while delta_y < altura/3:
                    y += 1/4
                    delta_y += 1/4
                """y += altura/3"""    
                if y > 5*altura/6 - 20:
                    y = 5*altura/6 - 20

    '''if pygame.key.get_pressed()[K_w] or pygame.key.get_pressed()[K_UP]:
        y -= 1
        if y < 0:
            y = 0'''
    if pygame.key.get_pressed()[K_a] or pygame.key.get_pressed()[K_LEFT]:
        x -= 1
        if x < 0:
            x = 0
    '''if pygame.key.get_pressed()[K_s] or pygame.key.get_pressed()[K_DOWN]:
        y += 1
        if y > altura - 40:
            y = altura - 40'''
    if pygame.key.get_pressed()[K_d] or pygame.key.get_pressed()[K_RIGHT]:
        x += 1
        if x > largura - largura_boneco:
            x = largura - largura_boneco

    pygame.draw.rect(jogo, (0, 150, 200), (x, y, largura_boneco, altura_boneco))

    pygame.display.update()