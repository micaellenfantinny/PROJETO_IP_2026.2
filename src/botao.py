import pygame
from configuracoes import FONTE_BOTAO, TAM_BOT, VERMELHO, HOVER, SOMBRA, BORDA, CREME


class Botao:
    def __init__(self, txt, x, y, largura, altura):
        self.texto = txt
        self.retangulo = pygame.Rect(x, y, largura, altura)
        self.fonte = pygame.font.SysFont(FONTE_BOTAO, TAM_BOT)

    def bordas_caixa(self, tela):
        sombreado_rect = pygame.Rect(
            self.retangulo.x,
            self.retangulo.bottom,
            self.retangulo.width,
            6
        )

        pygame.draw.rect(tela, SOMBRA, sombreado_rect)
        caixa = pygame.Surface(self.retangulo.size, pygame.SRCALPHA)
        mouse = pygame.mouse.get_pos()

        # aplicando o conceito aprendido de operador ternário
        caixa.fill((*HOVER, 255) if self.retangulo.collidepoint(mouse) else (*VERMELHO, 255))
        cor_txt = CREME

        tela.blit(caixa, self.retangulo.topleft)

        pygame.draw.rect(tela, BORDA, self.retangulo, 3)

        txt_botao = self.fonte.render(self.texto, True, cor_txt)
        posicao_txt = txt_botao.get_rect(center=self.retangulo.center)
        tela.blit(txt_botao, posicao_txt)

    def click(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if self.retangulo.collidepoint(event.pos):
                    return True
        return False