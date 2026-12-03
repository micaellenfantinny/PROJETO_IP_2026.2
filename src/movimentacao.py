# Codigo para controlar a movimentacao do personagem

import pygame
from pygame.locals import *

class Mov_personagem:
    def __init__(self, largura, altura):
        # caracteristicas da tela
        self.largura = largura
        self.altura = altura

        # caracteristicas personagem
        self.largura_personagem = 40
        self.altura_personagem = 40

        self.faixas = [altura/6, altura/2, 5*altura/6]  # centros das faixas
        self.faixa_atual = 1  # começa na faixa do meio

        # posicao inicial do personagem
        self.x = 200
        self.y = self.faixas[self.faixa_atual] - self.altura_personagem / 2

        self.velocidade_x = 5
        self.velocidade_y = 12  # troca de faixa

        # pulo: delta_y = altura acima do chão (0 = no chão)
        self.pulo = False
        self.subindo = False
        self.delta_y = 0
        self.altura_pulo = 60
        self.velocidade_pulo = 4


    def reconhecer_mov(self, event):
        if event.type == KEYDOWN:
            if event.key == K_w or event.key == K_UP:
                self.faixa_atual = max(0, self.faixa_atual - 1)
            elif event.key == K_s or event.key == K_DOWN:
                self.faixa_atual = min(2, self.faixa_atual + 1)
            elif event.key == K_SPACE and not self.pulo:
                self.pulo = True
                self.subindo = True

    def atualizar_posicao(self):
        teclas = pygame.key.get_pressed()
        if teclas[K_a] or teclas[K_LEFT]:
            self.x -= self.velocidade_x
        if teclas[K_d] or teclas[K_RIGHT]:
            self.x += self.velocidade_x
        self.x = max(0, min(self.x, self.largura - self.largura_personagem))

        # troca de faixa: desliza até o alvo
        y_alvo = self.faixas[self.faixa_atual] - self.altura_personagem / 2
        if self.y < y_alvo:
            self.y = min(self.y + self.velocidade_y, y_alvo)
        elif self.y > y_alvo:
            self.y = max(self.y - self.velocidade_y, y_alvo)

        # pulo: sobe até a altura máxima e depois desce, em velocidade constante
        if self.pulo:
            if self.subindo:
                self.delta_y += self.velocidade_pulo
                if self.delta_y >= self.altura_pulo:
                    self.delta_y = self.altura_pulo
                    self.subindo = False
            else:
                self.delta_y -= self.velocidade_pulo
                if self.delta_y <= 0:
                    self.delta_y = 0
                    self.pulo = False

    def desenho_personagem(self, tela):
        pygame.draw.rect(tela, (0, 150, 200),(self.x, self.y - self.delta_y, self.largura_personagem, self.altura_personagem))