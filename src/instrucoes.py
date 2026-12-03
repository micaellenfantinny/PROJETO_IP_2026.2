import pygame
from botao import Botao
from configuracoes import FONTE_TITULOS, FONTE_DE_TEXTO, VINHO, CREME, TAM_TITULO, TAM_TXT


class Instrucoes:
    def __init__(self, largura, altura):
        self.largura = largura
        self.fonte = pygame.font.SysFont(FONTE_DE_TEXTO, TAM_TXT)
        self.titulo = pygame.font.SysFont(FONTE_TITULOS, TAM_TITULO)
        self.voltar = Botao("VOLTAR", largura // 2 - 115, altura - 90, 230, 55)

    def cena(self, tela):
        tela.fill(VINHO)

        titulo = self.titulo.render("INSTRUÇÕES", True, CREME)
        tela.blit(titulo, titulo.get_rect(center=(self.largura//2, 80)))

        objetivo = self.fonte.render(
            "Colete os itens antes que o tempo acabe!", True, CREME)
        tela.blit(objetivo, objetivo.get_rect(center=(self.largura//2, 180)))

        comandos = [
            ("W", "Avançar", 90, 265),
            ("A", "Mover à esquerda", 90, 350),
            ("S", "Recuar", 90, 435),
            ("D", "Mover à direita", 90, 520),
            ("ESPAÇO", "Pular", 560, 265),
            ("P", "Pausar o jogo", 560, 350),
            ("ESC", "Sair da tela", 560, 435)
        ]

        for tecla, descricao, x, y in comandos:
            caixa = pygame.Rect(x, y, 120, 55)
            pygame.draw.rect(tela, CREME, caixa, border_radius=5)

            texto = self.fonte.render(tecla, True, VINHO)
            tela.blit(texto, texto.get_rect(center=caixa.center))

            acao = self.fonte.render(descricao, True, CREME)
            tela.blit(acao, (x + 145, y + 14))

        self.voltar.bordas_caixa(tela)