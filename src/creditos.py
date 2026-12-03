import pygame 
from botao import Botao
from configuracoes import VINHO, CREME, FONTE_TITULOS, FONTE_DE_TEXTO, TAM_TITULO, TAM_TXT


class Creditos:
    def __init__(self, largura, altura):
        self.largura = largura
        self.altura = altura 
        self.fonte = pygame.font.SysFont(FONTE_DE_TEXTO, TAM_TXT)
        self.titulo = pygame.font.SysFont(FONTE_TITULOS, TAM_TITULO)
        self.voltar = Botao("VOLTAR", largura // 2 - 115, altura - 90, 230, 55)

    def cena(self, tela):
        tela.fill(VINHO)

        pygame.draw.rect(tela, CREME, (20, 20, self.largura - 40, self.altura - 40), 3)

        titulo = self.titulo.render("CRÉDITOS", True, CREME)
        tela.blit(titulo, titulo.get_rect(center=(self.largura // 2, 90)))

        pygame.draw.line(tela, CREME, (330, 134), (720, 134), 2)

        texto = self.fonte.render("Desenvolvido por:", True, CREME)
        tela.blit(texto, texto.get_rect(center=(self.largura // 2, 190)))

        integrantes = [
            "Ana Helena Notaro",
            "Ana Júlia Andrade",
            "Melina Dias",
            "Micaellen Fantinny",
            "Vicente Scripnick"
        ]

        y = 250

        for nome in integrantes:
            texto = self.fonte.render(nome, True, CREME)
            tela.blit(texto, texto.get_rect(center=(self.largura // 2, y)))
            y += 52

        disciplina = self.fonte.render(
            "Introdução à Programação - 2026.2", True, CREME)
        tela.blit(disciplina, disciplina.get_rect(center=(self.largura // 2, 530)))

        universidade = self.fonte.render(
            "Centro de Informática - UFPE", True, CREME)
        tela.blit(universidade, universidade.get_rect(center=(self.largura // 2, 565)))

        self.voltar.bordas_caixa(tela)
    