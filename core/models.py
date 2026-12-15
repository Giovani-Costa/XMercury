from django.db import models
from django.contrib.postgres.fields import ArrayField
from django.contrib.auth.models import User


def formatar_imagem(instance, filename):
    return f"assets/full_images/{instance.apelido}.png".lower().replace(" ", "_")

def formatar_token(instance, filename):
    return f"assets/tokens/{instance.apelido}_token.png".lower().replace(" ", "_")

def formatar_banner(instance, filename):
    return f"assets/banners/{instance.nome}.png".lower().replace(" ", "_")

class Execucao(models.TextChoices):
    ACAO = "acao", "Ação"
    ACAO_BONUS = "acao_bonus", "Ação Bônus"
    ACAO_LIVRE = "acao_livre", "Ação Livre"
    REACAO = "reacao", "Reação"
    MODIFICADOR = "modificador", "Modificador"
    ULTIMATE = "ultimate", "Ultimate"

class Custo(models.TextChoices):
    PE = "pe", "Ponto de Energia"
    PV = "pv", "Ponto de Vida"
    PS = "ps", "Ponto de Sombra"
    PC = "pc", "Ponto de Catarse"

class Atributo(models.TextChoices):
    BONUS_DE_PROFICIENCIA = "PRO", "Bônus de Proficiência"
    FORCA = "FOR", "Força"
    DESTREZA = "DES", "Destreza"
    CONSTITUICAO = "CON", "Constituição"
    INTELIGENCIA = "INT", "Inteligência"
    SABEDORIA = "SAB", "Sabedoria"
    CARISMA = "CAR", "Carisma"

class HpTipo(models.TextChoices):
    PONTOS = "hp", "Pontos de Vida"
    CARGA = "carga", "Cargas de Vida"

class DescritorTipo(models.TextChoices):
    EQUIPAMENTO = "Descritor de Equipamento", "Descritor de Equipamento"
    ORIGEM = "Descritor de Origem", "Descritor de Origem"
    DANO = "Descritor de Dano", "Descritor de Dano"
    CATEGORIA = "Descritor de Categoria", "Descritor de Categoria"
    DIVERSO = "Descritor Diverso", "Descritor Diverso"

class Descritor(models.Model):
    nome = models.CharField(max_length=30, unique=True)
    tipo = models.CharField(max_length=24, choices=DescritorTipo.choices)
    descricao = models.TextField()

    def __str__(self):
        return self.nome

class Condicao(models.Model):
    nome = models.CharField(max_length=30, unique=True)
    descricao = models.TextField()

    def __str__(self):
        return self.nome

class Pericia(models.Model):
    nome = models.CharField(max_length=70)
    descricao = models.TextField()
    e_vantagem = models.BooleanField(default=False)
    e_soma = models.BooleanField(default=False)
    somar = ArrayField(models.CharField(max_length=3, choices=Atributo.choices), null=True, blank=True, default=list) 

    def __str__(self):
        return self.nome

class Modificador(models.Model):
    nome = models.CharField(max_length=20, null=True, blank=True)
    descricao = models.TextField()
    execucao = models.CharField(max_length=11, choices=Execucao.choices) # tamanho do maior valor, "modificador"
    tipo = models.CharField(max_length=30)
    custo = models.IntegerField()
    custo_tipo = models.CharField(max_length=2, choices=Custo.choices)

    def __str__(self):
        return self.nome

class Passiva(models.Model):
    nome = models.CharField(max_length=70)
    descricao = models.TextField()

    def __str__(self):
        return self.nome

class Talento(models.Model):
    nome = models.CharField(max_length=70)
    descricao = models.TextField()

    def __str__(self):
        return self.nome

class Item(models.Model):
    nome = models.CharField(max_length=60)
    descricao = models.TextField()
    volume = models.IntegerField(default=0)
    preco = models.IntegerField(default=0)

    def __str__(self):
        return self.nome

class Skill(models.Model):
    nome = models.CharField(max_length=70)
    custo = models.IntegerField(default=0)
    custo_tipo = models.CharField(max_length=2, choices=Custo.choices, default=Custo.PE)
    execucao = models.CharField(max_length=11, choices=Execucao.choices, default=Execucao.ACAO)
    alcance = models.CharField(max_length=40, null=True, blank=True)
    duracao = models.CharField(max_length=100, null=True, blank=True)
    ataque = models.CharField(max_length=50, null=True, blank=True)
    acerto = models.CharField(max_length=150, null=True, blank=True)
    erro = models.CharField(max_length=300, null=True, blank=True)
    efeito = models.TextField(null=True, blank=True)
    especial = models.CharField(max_length=400, null=True, blank=True)
    gatilho = models.CharField(max_length=400, null=True, blank=True)
    alvo = models.CharField(max_length=100, null=True, blank=True)
    modificadores = models.ManyToManyField(Modificador, blank=True)
    descritores = models.ManyToManyField(Descritor, blank=True)

    def __str__(self):
        return self.nome

class Personagem(models.Model):
    nome = models.CharField(max_length=40)
    apelido = models.CharField(max_length=20)
    level = models.IntegerField(default=1)
    legado = models.CharField(max_length=20, null=True, blank=True)
    classe = models.CharField(max_length=20, null=True, blank=True)
    trilha = models.CharField(max_length=30, null=True, blank=True)
    heranca = models.CharField(max_length=40, null=True, blank=True)
    melancolia = models.CharField(max_length=500, null=True, blank=True)
    catarse = models.IntegerField(default=0)
    pe = models.IntegerField(default=1)
    pe_atual = models.IntegerField(default=1)
    hp = models.IntegerField(default=1)
    hp_atual = models.IntegerField(default=1)
    hp_tipo = models.CharField(max_length=5, choices=HpTipo.choices, default=HpTipo.PONTOS)
    reducao_de_dano = models.IntegerField(default=0)
    bonus_de_proficiencia = models.IntegerField(default=2)
    pontos_de_sombra = models.IntegerField(default=5)
    protecao_forca = models.IntegerField(default=10)
    bonus_forca = models.IntegerField(default=0)
    protecao_destreza = models.IntegerField(default=10)
    bonus_destreza = models.IntegerField(default=0)
    protecao_constituicao = models.IntegerField(default=10)
    bonus_constituicao = models.IntegerField(default=0)
    protecao_inteligencia = models.IntegerField(default=10)
    bonus_inteligencia = models.IntegerField(default=0)
    protecao_sabedoria = models.IntegerField(default=10)
    bonus_sabedoria = models.IntegerField(default=0)
    protecao_carisma = models.IntegerField(default=10)
    bonus_carisma = models.IntegerField(default=0)
    volume_atual = models.IntegerField(default=0)
    limite_volume = models.IntegerField(default=20)
    saldo = models.IntegerField(default=100)
    imagem = models.ImageField(upload_to=formatar_imagem, null=True, blank=True)
    token = models.ImageField(upload_to=formatar_token, null=True, blank=True)
    passivas = models.ManyToManyField(Passiva, blank=True)
    talentos = models.ManyToManyField(Talento, blank=True)
    skills = models.ManyToManyField(Skill, through="PersonagemSkill", blank=True)
    itens = models.ManyToManyField(Item, through="Inventario", blank=True)
    resistencias = models.ManyToManyField(Descritor, related_name="PersonagemResistencia", blank=True)
    imunidades = models.ManyToManyField(Descritor, related_name="PersonagemImunidade", blank=True)
    vulnerabilidades = models.ManyToManyField(Descritor, related_name="PersonagemVulnerabilidade", blank=True)
    condicoes = models.ManyToManyField(Condicao, related_name="PersonagemCondicao", blank=True)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, default=1, null=True, blank=True)

    def __str__(self):
        return self.nome

    def calc_limite_volume(self, forca: int) -> int:
        base = 16

        if forca <= 0:
            return base - (forca * 2)
        elif forca >= 1:
            return base + (forca * 3)


    def calc_hp(self, constituicao: int, classe: int, level: int) -> int:
        if classe == 0:
            base = 10
        elif classe == 1:
            base = 8
        elif classe == 2:
            base = 6
        return int(base + constituicao + ((level - 1) * (constituicao + base // 1.5)))


class Inventario(models.Model):
    personagem = models.ForeignKey(
        Personagem,
        on_delete=models.CASCADE
    )
    item = models.ForeignKey(
        Item,
        on_delete=models.CASCADE
    )
    quantidade = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.quantidade}x - {self.item.nome} - {self.personagem.nome}"


class PersonagemPericia(models.Model):
    personagem = models.ForeignKey(
        Personagem,
        on_delete=models.CASCADE
    )
    pericia = models.ForeignKey(
        Pericia,
        on_delete=models.CASCADE
    )
    nivel = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.nivel} - {self.pericia.nome} - {self.personagem.nome}"

class PersonagemSkill(models.Model):
    personagem = models.ForeignKey(
        Personagem,
        on_delete=models.CASCADE
    )
    skill = models.ForeignKey(
        Skill,
        on_delete=models.CASCADE
    )
    carga = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return f"{self.skill.nome} - {self.personagem.nome}"

class Campanha(models.Model):
    nome = models.CharField(max_length=40)
    descricao = models.TextField()
    banner = models.ImageField(upload_to=formatar_banner, null=True, blank=True)

    def __str__(self):
        return self.nome

class PersonagemCampanhaUsuario(models.Model):
    personagem = models.ForeignKey(
        Personagem,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
    )
    campanha = models.ForeignKey(
        Campanha,
        on_delete=models.CASCADE
    )
    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
    )
    mestre = models.BooleanField(default=False)

    def __str__(self):
        if self.personagem: 
            personagem = self.personagem.nome
        else: 
            personagem = "Sem personagem"
        usuario = self.usuario.username if self.usuario else "Sem usuário"
        return f"{personagem} - {self.campanha.nome} - {usuario}"
