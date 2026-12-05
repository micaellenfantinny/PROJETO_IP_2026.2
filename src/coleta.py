import pygame 
# Biblioteca para rodar o jogo e para inserir as imagens

# classe base de todos coletaveis
class coletavel(pygame.sprite.Sprite):

    energia = 100
    energiamax = 100
    tempo = 150
    livros = 0
    temcracha = False
    
    def ___init___(self):
        super().__init__()
        self.sprites = []
        self.atual = 0
        self.velocidade = 0.2
        self.frames = 1
        self.arquivo = ''
        self.tamanho = (32, 32)
        self.inicio = (0, 0)

# funcao que busca e carrega imagens e animacoes
    def carregarimagens(self):
        self.img = pygame.image.load(self.arquivo).convert_alpha()

        largura = self.img.get_width() // self.frames
        altura = self.img.get_height()

        for i in range(self.frames):
            base = self.img.subsurface((i * largura, 0), (largura, altura))
            self.sprites.append(pygame.transform.scale(base, self.tamanho))

        self.original = self.sprites[0]
        self.rect = self.original.get_rect(center=self.inicio)

# funcao para atualizar as sprites
    def update(self):
        self.rect.x -= 5
        if len(self.sprites) > 1:
            self.atual = (self.atual + self.velocidade) % len(self.sprites)
            self.original = self.sprites[int(self.atual)]
        if self.rect.right < 0:
            self.kill()

    def efeito(self):
        pass

# classe cracha com posicao, sprite e funcao
class Cracha(coletavel):
    def ___init___(self):
        super().___init___()
        self.arquivo = 'assets/sprites/coletaveis/cracha.png'
        self.inicio = (1500, 300)
        self.carregarimagens()

    def efeito(self):
        coletavel.temcracha = True

# classe relogio 

class Relogio(coletavel):
    def ___init___(self):
        super().___init__()
        self.arquivo = 'assets/sprites/coletaveis/relógio_spritesheet.png'
        self.frames = 4
        self.inicio = (900, 250)
        self.carregarimagens()

    def efeito(self):
        coletavel.tempo += 30

# classe para livros
class Livro(coletavel):
    def ___init___(self):
        super().___init___()
        self.arquivo = 'assets/sprites/coletaveis/livro_spritesheet.png'
        self.frames = 2
        self.inicio = (500, 300)
        self.carregarimagens()

    def efeito(self):
        coletavel.livros += 1

# classes energeticos 

class Energetico(coletavel):
    def ___init___(self):
        super().___init___()
        self.recarga = 10

    def efeito(self):
        coletavel.energia = min(coletavel.energia + self.recarga, coletavel.energiamax)

class verde(Energetico):
    def ___init___(self):
        super().___init___()
        self.arquivo = 'assets/sprites/coletaveis/energetico_verde.png'
        self.inicio = (700, 300)
        self.carregarimagens()

class vermelho(Energetico):
    def ___init___(self):
        super().___init___()
        self.arquivo = 'assets/sprites/coletaveis/energetico_vermelho.png'
        self.inicio = (1100, 400)
        self.carregarimagens()

class laranja(Energetico):
    def ___init___(self):
        super().___init___()
        self.arquivo = 'assets/sprites/coletaveis/energetico_laranja.png'
        self.inicio = (1100, 300)
        self.carregarimagens()
        

        
