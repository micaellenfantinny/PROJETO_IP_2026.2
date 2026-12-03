import pygame
from configuracoes import VINHO
from botao import Botao
from movimentacao import Mov_personagem


class Jogar:
    def __init__(self, largura, altura):
        self.largura = largura
        self.altura = altura
        self.pausa = False
        self.voltar = Botao("VOLTAR", 20, 20, 150, 45)
        # movimentacao do player
        self.mov_player = Mov_personagem(largura, altura)
       
        # imagens do botão de pausa
        self.pausar = pygame.image.load("assets/sprites/interface/bot_pausar-1.png.png").convert_alpha()
        self.pausar_hover = pygame.image.load("assets/sprites/interface/bot_pausar_efeito.png").convert_alpha()

        # imagens do botão de retomada
        self.retomar = pygame.image.load("assets/sprites/interface/bot_pausar-3.png.png").convert_alpha()
        self.retomar_hover = pygame.image.load("assets/sprites/interface/bot_pausar4efeito.png").convert_alpha()

        # tamanho das imagens
        self.pausar = pygame.transform.scale(self.pausar, (128, 128))
        self.pausar_hover = pygame.transform.scale(self.pausar_hover, (128, 128))
        self.retomar = pygame.transform.scale(self.retomar, (128, 128))
        self.retomar_hover = pygame.transform.scale(self.retomar_hover, (128, 128))

        # posição do botão
        self.retangulo_pausa = self.pausar.get_rect(topright=(largura - 20, -20))

    # alternar entre pausa e retomada do jogo
    def alternar_pausa(self):
        self.pausa = not self.pausa


    def click_pausa(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if self.retangulo_pausa.collidepoint(event.pos):
                    self.alternar_pausa()

    def reconhecer_mov(self, event):
        if not self.pausa:
            self.mov_player.reconhecer_mov(event)

    def atualizar_posicao(self):
        if not self.pausa:
            self.mov_player.atualizar_posicao()

    def cena(self, tela):
        tela.fill(VINHO)

        self.mov_player.desenho_personagem(tela)
        self.voltar.bordas_caixa(tela)

        mouse = pygame.mouse.get_pos()

        if self.pausa:
            if self.retangulo_pausa.collidepoint(mouse):
                imagem = self.retomar_hover
            else:
                imagem = self.retomar
        else:
            if self.retangulo_pausa.collidepoint(mouse):
                imagem = self.pausar_hover
            else:
                imagem = self.pausar

        tela.blit(imagem, self.retangulo_pausa)