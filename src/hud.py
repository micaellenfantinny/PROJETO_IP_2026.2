import pygame 
from configuracoes import LARGURA
from coleta import coletavel
# biblioteca para rodar o jogo 

# classe principal 

class HUD:
    def ___init___(self, LARGURA):
        self.largura = LARGURA
        self.tempomax = 150
        self.fonte = pygame.font.SysFont('timesnewroman', 25, True, False)
        self.lasttime = pygame.time.get_ticks() 

    def atualizar_tempo(self):
        now = pygame.time.get_ticks()
        dt = (now - self.lasttime) / 1000.0
        self.lasttime = now 

        coletavel.tempo -= dt 

        if coletavel.tempo < 0:
            coletavel.tempo = 0 
        if coletavel.tempo > self.tempomax:
            coletavel.tempo = self.tempomax 

    def desenhotexto(self, tela, texto, cor, x, y):
        texto_oficial = self.fonte.render(str(texto), True, cor)
        tela.blit(texto_oficial, (x, y)) 

    def pontuacoes(self, tela):

        # ENERGIA 
        self.desenhotexto(tela, f"Energia: {coletavel.energia}", (255, 255, 255), 20, 20)

        # CRACHA 
        quant_cracha = 0
        if coletavel.temcracha:
            quant_cracha = 1

        self.desenhotexto(tela, f"Cracha: {quant_cracha}", (150, 150, 150), 200, 20) 

        # RELOGIO 

        self.desenhotexto(tela, f"Timer: {coletavel.tempo}s", (100, 100, 100), 400, 20)

        # LIVROS 

        self.desenhotexto(tela, f"Livros: {coletavel.livros}", (200, 200, 200), 600, 20)
