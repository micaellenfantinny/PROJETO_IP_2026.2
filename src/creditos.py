import pygame
from botao import Botao
from configuracoes import VINHO, CREME, FONTE_TITULOS, FONTE_DE_TEXTO, TAM_TITULO


class Creditos:
    def __init__(self, largura, altura):
        self.largura = largura
        self.altura = altura

        # fontes
        self.fonte_nomes = pygame.font.SysFont(FONTE_DE_TEXTO, 20, bold=True)
        self.fonte_texto = pygame.font.SysFont(FONTE_DE_TEXTO, 20)
        self.titulo = pygame.font.SysFont(FONTE_TITULOS, TAM_TITULO)
        self.fonte_menor = pygame.font.SysFont(FONTE_DE_TEXTO, 15)
        self.voltar = Botao("VOLTAR", largura // 2 - 115, altura - 95, 230, 50)

        # imgs
        self.foto = pygame.image.load("assets/backgrounds/credito_pixel.png").convert()

        # ajuste de proporções
        proporcao = min((largura * 0.70) / self.foto.get_width(),(altura * 0.46) / self.foto.get_height())

        self.foto = pygame.transform.scale(self.foto, (int(self.foto.get_width() * proporcao), int(self.foto.get_height() * proporcao)))

    def cena(self, tela):
        tela.fill(VINHO)

        # design
        pygame.draw.rect(tela, CREME, (20, 20, self.largura - 40, self.altura - 40), 2)

        # título
        titulo = self.titulo.render("CRÉDITOS", True, CREME)

        tela.blit(titulo, titulo.get_rect(center=(self.largura // 2, 65)))

        # centralizar foto
        posicao = self.foto.get_rect(midtop=(self.largura // 2, int(self.altura * 0.16)))
        tela.blit(self.foto, posicao)

        # moldura
        pygame.draw.rect(tela, CREME, posicao.inflate(6, 6), 3)

        texto = self.fonte_texto.render("Desenvolvido por:", True, CREME)

        tela.blit(texto, texto.get_rect(center=(self.largura // 2, int(self.altura * 0.66))))

        integrantes = [
            ("Ana Helena Notaro", 0.25, 0.715),
            ("Ana Júlia Andrade", 0.50, 0.715),
            ("Melina Dias", 0.75, 0.715),
            ("Micaellen Fantinny", 0.37, 0.76),
            ("Vicente Scripnick", 0.63, 0.76)
        ]

        for nome, x, y in integrantes:
            texto_nome = self.fonte_nomes.render(nome, True, CREME)

            tela.blit(texto_nome, texto_nome.get_rect(center=(int(self.largura * x), int(self.altura * y))))

        disciplina = self.fonte_menor.render("Introdução à Programação - 2026.2 | CIn - UFPE", True, CREME)
        
        tela.blit(disciplina, disciplina.get_rect(center=(self.largura // 2, int(self.altura * 0.825))))

        self.voltar.bordas_caixa(tela)