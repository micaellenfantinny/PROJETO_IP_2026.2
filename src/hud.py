import pygame 
# biblioteca para rodar o jogo 

# classe principal 

class HUD:
    def ___init___(self, largura):
        self.largura = largura 
        self.tempomax = 150
        self.fonte = pygame.font.SysFont('timesnewroman', 25, True, False)
        self.lasttime = pygame.time.get_ticks() 

    def atualizar_tempo(self, estado):
        now = pygame.time.get_ticks()
        dt = (now - self.lasttime) / 1000.0
        self.lasttime = now 

        estado.timer -= dt 

        if estado.timer < 0:
            estado.timer = 0 
        if estado.timer > self.tempomax:
            estado.timer = self.tempomax 

    def desenhotexto(self, tela, texto, cor, x, y):
        texto_oficial = self.fonte.render(str(texto), True, cor)
        tela.blit(texto_oficial, (x, y)) 

    def pontuacoes(self, tela, jogador, estado):

        # ENERGIA 
        energia_atual = jogador.energia 
        self.desenhotexto(tela, f"Energia: {energia_atual}", (255, 255, 255), 20, 20)

        # CRACHA 
        quant_cracha = 0
        if estado.temcracha:
            quant_cracha = 1

        self.desenhotexto(tela, f"Cracha: {quant_cracha}", (150, 150, 150), 200, 20) 

        # RELOGIO 

        self.desenhotexto(tela, f"Timer: {estado.timer}s", (100, 100, 100), 400, 20)

        # LIVROS 

        self.desenhotexto(tela, f"Livros: {estado.livros}", (200, 200, 200), 600, 20)
