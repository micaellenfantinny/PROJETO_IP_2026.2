import pygame
from pygame.locals import *
from sys import exit
from configuracoes import LARGURA, ALTURA
from menu import Menu
from jogar import Jogar
from instrucoes import Instrucoes
from creditos import Creditos 
from coleta import coletavel, Cracha, Relogio, Livro, verde, vermelho, laranja
from hud import HUD


pygame.init()
clock = pygame.time.Clock() #regular qnt de fps no jogo

# config de tela
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption('CIn Surfers')

capa =  pygame.image.load("assets/backgrounds/capa_claro.png")
capa = pygame.transform.scale(capa, (LARGURA, ALTURA))

# menu
menu = Menu(LARGURA)
jogar = Jogar(LARGURA, ALTURA)
instrucoes = Instrucoes(LARGURA, ALTURA)
creditos = Creditos(LARGURA, ALTURA)
tela_atual = "menu"

# coletaveis 

todos = pygame.sprite.Group()
todos.add(Cracha(), Relogio(), Livro(), verde(), vermelho(), laranja())

while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            exit()

        if tela_atual == "menu":
            if menu.jogar.click(event):
                tela_atual = "jogar"

            if menu.instrucoes.click(event):
                tela_atual = "instrucoes"

            if menu.creditos.click(event):
                tela_atual = "creditos"

            if menu.sair.click(event):
                pygame.quit()
                exit()

            if event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    pygame.quit()
                    exit()

        elif tela_atual == "jogar":
            jogar.click_pausa(event)
            jogar.reconhecer_mov(event)

            if jogar.voltar.click(event):
                tela_atual = "menu"
                jogar.pausa = False

            if event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    tela_atual = "menu"
                    jogar.pausa = False   

                elif event.key == K_p:
                    jogar.alternar_pausa()

        elif tela_atual == "instrucoes":
            if instrucoes.voltar.click(event):
                tela_atual = "menu"

            if event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    tela_atual = "menu"

        elif tela_atual == "creditos":
            if creditos.voltar.click(event):
                tela_atual = "menu"

            if event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    tela_atual = "menu"

    if tela_atual == "menu":
        tela.blit(capa, (0, 0))

        menu.jogar.bordas_caixa(tela)
        menu.instrucoes.bordas_caixa(tela)
        menu.creditos.bordas_caixa(tela)
        menu.sair.bordas_caixa(tela)

    elif tela_atual == "jogar":
        jogar.atualizar_posicao()
        jogar.cena(tela)

    elif tela_atual == "instrucoes":
        instrucoes.cena(tela)

    elif tela_atual == "creditos":
        creditos.cena(tela)

    pygame.display.update()
    clock.tick(60)

