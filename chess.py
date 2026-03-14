import os
import pygame
import sys
import math
import random
import copy

# ================= TABULEIRO =================
def criar_tabuleiro():
    return [
        ["r", "n", "b", "q", "k", "b", "n", "r"],
        ["p", "p", "p", "p", "p", "p", "p", "p"],
        [" ", " ", " ", " ", " ", " ", " ", " "],
        [" ", " ", " ", " ", " ", " ", " ", " "],
        [" ", " ", " ", " ", " ", " ", " ", " "],
        [" ", " ", " ", " ", " ", " ", " ", " "],
        ["P", "P", "P", "P", "P", "P", "P", "P"],
        ["R", "N", "B", "Q", "K", "B", "N", "R"],
    ]

# ================= ROQUE =================
rei_moveu = {"w": False, "b": False}
torre_moveu = {
    "w_esq": False,
    "w_dir": False,
    "b_esq": False,
    "b_dir": False
}

# ================= AVALIAÇÃO =================
valores_pecas = {
    "P": 1,
    "N": 3,
    "B": 3,
    "R": 5,
    "Q": 9,
    "K": 1000
}

# ================= TABELAS POSICIONAIS =================
def espelhar_tabela(tabela):
    return [row[::-1] for row in tabela[::-1]]

tabela_peao_branco = [
    [0, 0, 0, 0, 0, 0, 0, 0],
    [50, 50, 50, 50, 50, 50, 50, 50],
    [10, 10, 20, 30, 30, 20, 10, 10],
    [5, 5, 10, 25, 25, 10, 5, 5],
    [0, 0, 0, 20, 20, 0, 0, 0],
    [5, -5, -10, 0, 0, -10, -5, 5],
    [5, 10, 10, -20, -20, 10, 10, 5],
    [0, 0, 0, 0, 0, 0, 0, 0]
]
tabela_peao_preta = espelhar_tabela(tabela_peao_branco)

tabela_cavalo_branco = [
    [-50, -40, -30, -30, -30, -30, -40, -50],
    [-40, -20, 0, 0, 0, 0, -20, -40],
    [-30, 0, 10, 15, 15, 10, 0, -30],
    [-30, 5, 15, 20, 20, 15, 5, -30],
    [-30, 0, 15, 20, 20, 15, 0, -30],
    [-30, 5, 10, 15, 15, 10, 5, -30],
    [-40, -20, 0, 5, 5, 0, -20, -40],
    [-50, -40, -30, -30, -30, -30, -40, -50]
]
tabela_cavalo_preta = espelhar_tabela(tabela_cavalo_branco)

tabela_bispo_branco = [
    [-20, -10, -10, -10, -10, -10, -10, -20],
    [-10, 0, 0, 0, 0, 0, 0, -10],
    [-10, 0, 5, 10, 10, 5, 0, -10],
    [-10, 5, 5, 10, 10, 5, 5, -10],
    [-10, 0, 10, 10, 10, 10, 0, -10],
    [-10, 10, 10, 10, 10, 10, 10, -10],
    [-10, 5, 0, 0, 0, 0, 5, -10],
    [-20, -10, -10, -10, -10, -10, -10, -20]
]
tabela_bispo_preta = espelhar_tabela(tabela_bispo_branco)

tabela_torre_branco = [
    [0, 0, 0, 0, 0, 0, 0, 0],
    [5, 10, 10, 10, 10, 10, 10, 5],
    [-5, 0, 0, 0, 0, 0, 0, -5],
    [-5, 0, 0, 0, 0, 0, 0, -5],
    [-5, 0, 0, 0, 0, 0, 0, -5],
    [-5, 0, 0, 0, 0, 0, 0, -5],
    [-5, 0, 0, 0, 0, 0, 0, -5],
    [0, 0, 0, 5, 5, 0, 0, 0]
]
tabela_torre_preta = espelhar_tabela(tabela_torre_branco)

tabela_rainha_branco = [
    [-20, -10, -10, -5, -5, -10, -10, -20],
    [-10, 0, 0, 0, 0, 0, 0, -10],
    [-10, 0, 5, 5, 5, 5, 0, -10],
    [-5, 0, 5, 5, 5, 5, 0, -5],
    [0, 0, 5, 5, 5, 5, 0, -5],
    [-10, 5, 5, 5, 5, 5, 0, -10],
    [-10, 0, 5, 0, 0, 0, 0, -10],
    [-20, -10, -10, -5, -5, -10, -10, -20]
]
tabela_rainha_preta = espelhar_tabela(tabela_rainha_branco)

tabela_rei_meio_jogo_branco = [
    [-30, -40, -40, -50, -50, -40, -40, -30],
    [-30, -40, -40, -50, -50, -40, -40, -30],
    [-30, -40, -40, -50, -50, -40, -40, -30],
    [-30, -40, -40, -50, -50, -40, -40, -30],
    [-20, -30, -30, -40, -40, -30, -30, -20],
    [-10, -20, -20, -20, -20, -20, -20, -10],
    [20, 20, 0, 0, 0, 0, 20, 20],
    [20, 30, 10, 0, 0, 10, 30, 20]
]
tabela_rei_meio_jogo_preta = espelhar_tabela(tabela_rei_meio_jogo_branco)

tabela_rei_fim_jogo_branco = [
    [-50, -40, -30, -20, -20, -30, -40, -50],
    [-30, -20, -10, 0, 0, -10, -20, -30],
    [-30, -10, 20, 30, 30, 20, -10, -30],
    [-30, -10, 30, 40, 40, 30, -10, -30],
    [-30, -10, 30, 40, 40, 30, -10, -30],
    [-30, -10, 20, 30, 30, 20, -10, -30],
    [-30, -30, 0, 0, 0, 0, -30, -30],
    [-50, -30, -30, -30, -30, -30, -30, -50]
]
tabela_rei_fim_jogo_preta = espelhar_tabela(tabela_rei_fim_jogo_branco)

piece_square_tables = {
    'P': tabela_peao_branco, 'p': tabela_peao_preta,
    'N': tabela_cavalo_branco, 'n': tabela_cavalo_preta,
    'B': tabela_bispo_branco, 'b': tabela_bispo_preta,
    'R': tabela_torre_branco, 'r': tabela_torre_preta,
    'Q': tabela_rainha_branco, 'q': tabela_rainha_preta,
}

# ================= AVALIAÇÃO =================
def avaliar_tabuleiro(tabuleiro):
    pontuacao = 0
    num_pecas_total = 0
    num_rainhas = 0
    for r in range(8):
        for c in range(8):
            peca = tabuleiro[r][c]
            if peca != ' ':
                num_pecas_total += 1
                if peca.upper() == 'Q':
                    num_rainhas += 1

    is_end_game = (num_pecas_total < 10 or num_rainhas < 2)

    for r in range(8):
        for c in range(8):
            peca = tabuleiro[r][c]
            if peca != " ":
                valor_base = valores_pecas[peca.upper()]
                valor_posicional = 0
                if peca.upper() == 'K':
                    if is_end_game:
                        valor_posicional = tabela_rei_fim_jogo_branco[r][c] if peca.isupper() else tabela_rei_fim_jogo_preta[r][c]
                    else:
                        valor_posicional = tabela_rei_meio_jogo_branco[r][c] if peca.isupper() else tabela_rei_meio_jogo_preta[r][c]
                else:
                    valor_posicional = piece_square_tables[peca][r][c]

                if peca.islower():
                    pontuacao += (valor_base + valor_posicional / 100)
                else:
                    pontuacao -= (valor_base + valor_posicional / 100)

    return pontuacao

# ================= FUNÇÕES AUX =================
def encontrar_rei(tabuleiro, cor):
    for r in range(8):
        for c in range(8):
            if (cor == "w" and tabuleiro[r][c] == "K") or \
               (cor == "b" and tabuleiro[r][c] == "k"):
                return (r, c)
    return None

def esta_em_xeque(tabuleiro, cor_rei):
    pos_rei = encontrar_rei(tabuleiro, cor_rei)
    if not pos_rei:
        return False
    lr, cr = pos_rei
    cor_op = "b" if cor_rei == "w" else "w"
    for r in range(8):
        for c in range(8):
            p = tabuleiro[r][c]
            if p == " ":
                continue
            if (cor_op == "w" and not p.isupper()) or \
               (cor_op == "b" and not p.islower()):
                continue
            origem = (r, c)
            destino = (lr, cr)
            t = p.upper()
            if t == "P":
                d = -1 if p.isupper() else 1
                if lr == r + d and abs(cr - c) == 1:
                    return True
            elif t == "N" and movimiento_cavalo(origem, destino):
                return True
            elif t == "R" and movimento_torre(tabuleiro, origem, destino):
                return True
            elif t == "B" and movimento_bispo(tabuleiro, origem, destino):
                return True
            elif t == "Q" and movimento_rainha(tabuleiro, origem, destino):
                return True
            elif t == "K" and max(abs(r - lr), abs(c - cr)) == 1:
                return True
    return False

def xeque_mate(tabuleiro, cor):
    if not esta_em_xeque(tabuleiro, cor):
        return False
    movimentos = gerar_movimentos_validos(tabuleiro, cor)
    if movimentos:
        return False
    return True

def fazer_movimento(tabuleiro, origem, destino):
    novo_tabuleiro = copy.deepcopy(tabuleiro)
    lo, co = origem
    ld, cd = destino
    peca_movida_original = novo_tabuleiro[lo][co]
    peca_resultante = peca_movida_original
    novo_tabuleiro[ld][cd] = peca_movida_original
    novo_tabuleiro[lo][co] = " "
    if peca_movida_original.upper() == "K" and abs(co - cd) == 2:
        if cd == 6:
            novo_tabuleiro[ld][5] = novo_tabuleiro[ld][7]
            novo_tabuleiro[ld][7] = " "
        elif cd == 2:
            novo_tabuleiro[ld][3] = novo_tabuleiro[ld][0]
            novo_tabuleiro[ld][0] = " "
    if peca_movida_original.upper() == "P" and (ld == 0 or ld == 7):
        if peca_movida_original.isupper():
            novo_tabuleiro[ld][cd] = "Q"
            peca_resultante = "Q"
        else:
            novo_tabuleiro[ld][cd] = "q"
            peca_resultante = "q"
    return novo_tabuleiro, peca_resultante

# ================= MOVIMENTOS =================
def movimento_valido(tabuleiro, origem, destino, cor_do_jogador_que_move):
    linha_o, coluna_o = origem
    linha_d, coluna_d = destino
    peca = tabuleiro[linha_o][coluna_o]
    if peca == " ":
        return False
    if origem == destino:
        return False
    destino_peca = tabuleiro[linha_d][coluna_d]
    if destino_peca != " ":
        if (peca.isupper() and destino_peca.isupper()) or \
           (peca.islower() and destino_peca.islower()):
            return False
    is_valid_piece_move = False
    if peca.upper() == "P":
        is_valid_piece_move = movimento_peao(tabuleiro, origem, destino)
    elif peca.upper() == "R":
        is_valid_piece_move = movimento_torre(tabuleiro, origem, destino)
    elif peca.upper() == "N":
        is_valid_piece_move = movimiento_cavalo(origem, destino)
    elif peca.upper() == "B":
        is_valid_piece_move = movimento_bispo(tabuleiro, origem, destino)
    elif peca.upper() == "Q":
        is_valid_piece_move = movimento_rainha(tabuleiro, origem, destino)
    elif peca.upper() == "K":
        is_valid_piece_move = movimento_rei(tabuleiro, origem, destino)
    if not is_valid_piece_move:
        return False
    tabuleiro_apos_movimento, _ = fazer_movimento(tabuleiro, origem, destino)
    if esta_em_xeque(tabuleiro_apos_movimento, cor_do_jogador_que_move):
        return False
    return True

def movimento_peao(tabuleiro, origem, destino):
    linha_o, coluna_o = origem
    linha_d, coluna_d = destino
    peca = tabuleiro[linha_o][coluna_o]
    direcao = -1 if peca.isupper() else 1
    linha_inicial = 6 if peca.isupper() else 1
    if coluna_o == coluna_d:
        if tabuleiro[linha_d][coluna_d] == " ":
            if linha_d == linha_o + direcao:
                return True
            if linha_o == linha_inicial and linha_d == linha_o + 2 * direcao:
                if tabuleiro[linha_o + direcao][coluna_o] == " ":
                    return True
    if abs(coluna_d - coluna_o) == 1 and linha_d == linha_o + direcao:
        if tabuleiro[linha_d][coluna_d] != " ":
            return True
    return False

def movimento_torre(tabuleiro, origem, destino):
    linha_o, coluna_o = origem
    linha_d, coluna_d = destino
    if linha_o != linha_d and coluna_o != coluna_d:
        return False
    passo_linha = 0 if linha_o == linha_d else (1 if linha_d > linha_o else -1)
    passo_coluna = 0 if coluna_o == coluna_d else (1 if coluna_d > coluna_o else -1)
    linha_atual, coluna_atual = linha_o + passo_linha, coluna_o + passo_coluna
    while (linha_atual, coluna_atual) != (linha_d, coluna_d):
        if tabuleiro[linha_atual][coluna_atual] != " ":
            return False
        linha_atual += passo_linha
        coluna_atual += passo_coluna
    return True

def movimiento_cavalo(origem, destino):
    linha_o, coluna_o = origem
    linha_d, coluna_d = destino
    return (abs(linha_o - linha_d), abs(coluna_o - coluna_d)) in [(2, 1), (1, 2)]

def movimento_bispo(tabuleiro, origem, destino):
    linha_o, coluna_o = origem
    linha_d, coluna_d = destino
    if abs(linha_o - linha_d) != abs(coluna_o - coluna_d):
        return False
    passo_linha = 1 if linha_d > linha_o else -1
    passo_coluna = 1 if coluna_d > coluna_o else -1
    linha_atual, coluna_atual = linha_o + passo_linha, coluna_o + passo_coluna
    while (linha_atual, coluna_atual) != (linha_d, coluna_d):
        if tabuleiro[linha_atual][coluna_atual] != " ":
            return False
        linha_atual += passo_linha
        coluna_atual += passo_coluna
    return True

def movimento_rainha(tabuleiro, origem, destino):
    return movimento_torre(tabuleiro, origem, destino) or \
           movimento_bispo(tabuleiro, origem, destino)

def movimento_rei(tabuleiro, origem, destino):
    linha_o, coluna_o = origem
    linha_d, coluna_d = destino
    peca = tabuleiro[linha_o][coluna_o]
    cor = "w" if peca.isupper() else "b"
    if max(abs(linha_o - linha_d), abs(coluna_o - coluna_d)) == 1:
        return True
    if linha_o == linha_d and abs(coluna_d - coluna_o) == 2:
        return pode_rocar(tabuleiro, origem, destino, cor)
    return False

def pode_rocar(tabuleiro, origem, destino, cor):
    linha_o, coluna_o = origem
    linha_d, coluna_d = destino
    if rei_moveu[cor]:
        return False
    if esta_em_xeque(tabuleiro, cor):
        return False
    if coluna_d == 2:
        if torre_moveu[f"{cor}_esq"]:
            return False
        if tabuleiro[linha_o][1] != " " or \
           tabuleiro[linha_o][2] != " " or \
           tabuleiro[linha_o][3] != " ":
            return False
        return True
    elif coluna_d == 6:
        if torre_moveu[f"{cor}_dir"]:
            return False
        if tabuleiro[linha_o][5] != " " or \
           tabuleiro[linha_o][6] != " ":
            return False
        return True
    return False

def gerar_movimentos_validos(tabuleiro, cor):
    movimentos = []
    for linha_o in range(8):
        for coluna_o in range(8):
            peca = tabuleiro[linha_o][coluna_o]
            if peca == " ":
                continue
            if (cor == "w" and peca.isupper()) or \
               (cor == "b" and peca.islower()):
                for linha_d in range(8):
                    for coluna_d in range(8):
                        if movimento_valido(tabuleiro, (linha_o, coluna_o), (linha_d, coluna_d), cor):
                            movimentos.append(((linha_o, coluna_o), (linha_d, coluna_d)))
    return movimentos

# ================= IA COM MINIMAX =================
def minimax(tabuleiro, profundidade, alfa, beta, maximizando_jogador, cor_ia):
    if profundidade == 0:
        return avaliar_tabuleiro(tabuleiro)
    cor_atual = cor_ia if maximizando_jogador else ("w" if cor_ia == "b" else "b")
    movimentos_possiveis = gerar_movimentos_validos(tabuleiro, cor_atual)
    if not movimentos_possiveis:
        return avaliar_tabuleiro(tabuleiro)
    if maximizando_jogador:
        melhor_valor = -math.inf
        for origem, destino in movimentos_possiveis:
            novo_tabuleiro, _ = fazer_movimento(tabuleiro, origem, destino)
            valor = minimax(novo_tabuleiro, profundidade - 1, alfa, beta, False, cor_ia)
            melhor_valor = max(melhor_valor, valor)
            alfa = max(alfa, melhor_valor)
            if beta <= alfa:
                break
        return melhor_valor
    else:
        melhor_valor = math.inf
        for origem, destino in movimentos_possiveis:
            novo_tabuleiro, _ = fazer_movimento(tabuleiro, origem, destino)
            valor = minimax(novo_tabuleiro, profundidade - 1, alfa, beta, True, cor_ia)
            melhor_valor = min(melhor_valor, valor)
            beta = min(beta, melhor_valor)
            if beta <= alfa:
                break
        return melhor_valor

def jogada_ia_minimax(tabuleiro, profundidade, cor_ia):
    melhor_movimento = None
    melhor_pontuacao = -math.inf
    movimentos_validos_ia = gerar_movimentos_validos(tabuleiro, cor_ia)
    for origem, destino in movimentos_validos_ia:
        novo_tabuleiro, _ = fazer_movimento(tabuleiro, origem, destino)
        pontuacao = minimax(novo_tabuleiro, profundidade - 1, -math.inf, math.inf, False, cor_ia)
        if pontuacao > melhor_pontuacao:
            melhor_pontuacao = pontuacao
            melhor_movimento = (origem, destino)
    return melhor_movimento

# ================= PYGAME =================
pygame.init()

LARGURA = 640
ALTURA = 640
TAMANHO_QUADRADO = LARGURA // 8

# CORES
COR_CASA_CLARA = (240, 217, 181)
COR_CASA_ESCURA = (181, 136, 99)
PRETO = (10, 10, 10)
CINZA_ESCURO = (30, 30, 30)
CINZA = (70, 70, 70)
BRANCO = (230, 230, 230)
DOURADO = (200, 170, 80)
COR_FUNDO_TELA_CHEIA = (50, 50, 50)

TELA = pygame.display.set_mode((LARGURA, ALTURA))
clock = pygame.time.Clock()

fonte_titulo = pygame.font.SysFont("timesnewroman", 72, bold=True)
fonte_menu = pygame.font.SysFont("timesnewroman", 40)
FONTE_FIM = pygame.font.SysFont(None, 64)

GAME_SURFACE = pygame.Surface((LARGURA, ALTURA))

imagens = {}
animando = False
peca_animando = None
origem_anim = None
destino_anim = None
progresso_anim = 0
velocidade_anim = 0.15
peca_selecionada = None

# ================= FUNÇÕES DE DESENHO =================
def desenhar_fundo_xadrez():
    for linha in range(8):
        for coluna in range(8):
            cor = CINZA_ESCURO if (linha + coluna) % 2 == 0 else PRETO
            pygame.draw.rect(
                TELA, cor,
                (coluna * TAMANHO_QUADRADO, linha * TAMANHO_QUADRADO,
                 TAMANHO_QUADRADO, TAMANHO_QUADRADO)
            )

def desenhar_tabuleiro():
    for linha in range(8):
        for coluna in range(8):
            cor = COR_CASA_CLARA if (linha + coluna) % 2 == 0 else COR_CASA_ESCURA
            pygame.draw.rect(GAME_SURFACE, cor,
                             (coluna * TAMANHO_QUADRADO,
                              linha * TAMANHO_QUADRADO,
                              TAMANHO_QUADRADO,
                              TAMANHO_QUADRADO))

def desenhar_pecas(tabuleiro):
    # Destaque da peça selecionada
    if peca_selecionada:
        l, c = peca_selecionada
        pygame.draw.rect(GAME_SURFACE, (255, 220, 0),
                         (c * TAMANHO_QUADRADO, l * TAMANHO_QUADRADO,
                          TAMANHO_QUADRADO, TAMANHO_QUADRADO))

    for linha in range(8):
        for coluna in range(8):
            peca = tabuleiro[linha][coluna]
            if peca != " ":
                if animando and (linha, coluna) == origem_anim:
                    continue  # Nao desenha na origem durante animacao
                cor = "w" if peca.isupper() else "b"
                nome = cor + peca.lower()
                if nome in imagens:
                    GAME_SURFACE.blit(imagens[nome],
                                      (coluna * TAMANHO_QUADRADO,
                                       linha * TAMANHO_QUADRADO))
                else:
                    print(f"ERRO: Imagem '{nome}' nao encontrada.")

    # Desenha a peca animada por cima
    if animando and peca_animando:
        cor = "w" if peca_animando.isupper() else "b"
        nome_anim = cor + peca_animando.lower()
        if nome_anim in imagens:
            ease = 1 - math.cos(progresso_anim * math.pi / 2)
            x0 = origem_anim[1] * TAMANHO_QUADRADO
            y0 = origem_anim[0] * TAMANHO_QUADRADO
            x1 = destino_anim[1] * TAMANHO_QUADRADO
            y1 = destino_anim[0] * TAMANHO_QUADRADO
            x = x0 + (x1 - x0) * ease
            y = y0 + (y1 - y0) * ease
            GAME_SURFACE.blit(imagens[nome_anim], (x, y))

def desenhar_indicador_turno(turno, modo_jogo):
    """Mostra de quem e o turno no topo do tabuleiro (apenas PvP)."""
    if modo_jogo != "pvp":
        return
    fonte_turno = pygame.font.SysFont("timesnewroman", 22, bold=True)
    if turno == "w":
        texto = "Vez das BRANCAS"
        cor_texto = (255, 255, 200)
    else:
        texto = "Vez das PRETAS"
        cor_texto = (200, 220, 255)
    surf = fonte_turno.render(texto, True, cor_texto)
    # Fundo semi-transparente na parte inferior
    barra = pygame.Surface((LARGURA, 30))
    barra.set_alpha(160)
    barra.fill((0, 0, 0))
    GAME_SURFACE.blit(barra, (0, ALTURA - 30))
    GAME_SURFACE.blit(surf, (LARGURA // 2 - surf.get_width() // 2, ALTURA - 26))

def desenhar_mensagem_fim(fim_de_jogo, mensagem_fim):
    if not fim_de_jogo:
        return
    overlay = pygame.Surface((LARGURA, ALTURA))
    overlay.set_alpha(180)
    overlay.fill((0, 0, 0))
    GAME_SURFACE.blit(overlay, (0, 0))
    texto = FONTE_FIM.render(mensagem_fim, True, (255, 255, 255))
    rect = texto.get_rect(center=(LARGURA // 2, ALTURA // 2))
    GAME_SURFACE.blit(texto, rect)
    subtitulo = pygame.font.SysFont(None, 32).render(
        "Feche a janela para sair", True, (200, 200, 200)
    )
    GAME_SURFACE.blit(
        subtitulo,
        subtitulo.get_rect(center=(LARGURA // 2, ALTURA // 2 + 50))
    )

def carregar_imagens():
    base = os.path.dirname(__file__)
    pasta = os.path.join(base, "assets", "pieces")
    pecas = ["wp", "wr", "wn", "wb", "wq", "wk",
             "bp", "br", "bn", "bb", "bq", "bk"]
    for p in pecas:
        caminho = os.path.join(pasta, f"{p}.png")
        imagens[p] = pygame.transform.scale(
            pygame.image.load(caminho),
            (TAMANHO_QUADRADO, TAMANHO_QUADRADO)
        )

# ================= MENU =================
def menu():
    # -----------------------------------------------------------------
    # ALTERACAO: adicionada opcao "Jogar vs Jogador"
    # -----------------------------------------------------------------
    opcoes = ["Jogar vs IA", "Jogar vs Jogador", "Sair"]
    selecionado = 0

    while True:
        clock.tick(60)
        desenhar_fundo_xadrez()

        titulo = fonte_titulo.render("XADREZ", True, DOURADO)
        TELA.blit(titulo, (LARGURA // 2 - titulo.get_width() // 2, 80))

        for i, texto in enumerate(opcoes):
            cor = DOURADO if i == selecionado else BRANCO
            surf = fonte_menu.render(texto, True, cor)
            x = LARGURA // 2 - surf.get_width() // 2
            y = 240 + i * 70
            rect = pygame.Rect(x - 20, y - 10,
                               surf.get_width() + 40,
                               surf.get_height() + 20)
            if i == selecionado:
                pygame.draw.rect(TELA, CINZA, rect, border_radius=8)
            TELA.blit(surf, (x, y))

        pygame.display.flip()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_UP:
                    selecionado = (selecionado - 1) % len(opcoes)
                if evento.key == pygame.K_DOWN:
                    selecionado = (selecionado + 1) % len(opcoes)
                if evento.key == pygame.K_RETURN:
                    return opcoes[selecionado]
            if evento.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()
                for i, texto in enumerate(opcoes):
                    surf = fonte_menu.render(texto, True, BRANCO)
                    x = LARGURA // 2 - surf.get_width() // 2
                    y = 240 + i * 70
                    rect = pygame.Rect(x - 20, y - 10,
                                       surf.get_width() + 40,
                                       surf.get_height() + 20)
                    if rect.collidepoint(mx, my):
                        return opcoes[i]

# ================= INICIALIZACAO =================
escolha = menu()
if escolha == "Sair":
    pygame.quit()
    sys.exit()

# -----------------------------------------------------------------
# ALTERACAO: define o modo de jogo com base na escolha do menu
# "vs_ia"  -> jogador branco vs IA preta
# "pvp"    -> jogador branco vs jogador preto (mesmo teclado/mouse)
# -----------------------------------------------------------------
modo_jogo = "vs_ia" if escolha == "Jogar vs IA" else "pvp"

pygame.display.set_caption("Xadrez")
carregar_imagens()

tabuleiro = criar_tabuleiro()
rei_moveu = {"w": False, "b": False}
torre_moveu = {"w_esq": False, "w_dir": False, "b_esq": False, "b_dir": False}

fim_de_jogo = False
mensagem_fim = ""
turno = "w"
tela_cheia_ativa = False

# ================= FUNCAO AUXILIAR: PROCESSAR CLIQUE DO JOGADOR =================
def processar_clique_jogador(mouse_x, mouse_y, cor_jogador):
    """
    Processa o clique do mouse para o jogador da cor indicada.
    Retorna True se um movimento foi realizado.
    """
    global tabuleiro, peca_selecionada, animando, peca_animando
    global origem_anim, destino_anim, progresso_anim
    global fim_de_jogo, mensagem_fim

    coluna = mouse_x // TAMANHO_QUADRADO
    linha = mouse_y // TAMANHO_QUADRADO

    if not (0 <= linha < 8 and 0 <= coluna < 8):
        peca_selecionada = None
        return False

    peca_no_clique = tabuleiro[linha][coluna]

    # --- Selecionar peca ---
    if peca_selecionada is None:
        # Seleciona apenas pecas da cor correta
        if cor_jogador == "w" and peca_no_clique != " " and peca_no_clique.isupper():
            peca_selecionada = (linha, coluna)
        elif cor_jogador == "b" and peca_no_clique != " " and peca_no_clique.islower():
            peca_selecionada = (linha, coluna)
        return False

    # --- Mover peca selecionada ---
    origem = peca_selecionada
    destino = (linha, coluna)

    # Clicou na propria peca novamente: deseleciona
    if origem == destino:
        peca_selecionada = None
        return False

    # Clicou em outra peca da mesma cor: troca selecao
    peca_destino = tabuleiro[linha][coluna]
    if cor_jogador == "w" and peca_destino != " " and peca_destino.isupper():
        peca_selecionada = (linha, coluna)
        return False
    if cor_jogador == "b" and peca_destino != " " and peca_destino.islower():
        peca_selecionada = (linha, coluna)
        return False

    movimento_feito = False
    if movimento_valido(tabuleiro, origem, destino, cor_jogador):
        lo, co = origem
        peca_movida_original = tabuleiro[lo][co]

        tabuleiro, peca_pos_promocao = fazer_movimento(tabuleiro, origem, destino)
        if peca_pos_promocao is None:
            peca_pos_promocao = peca_movida_original

        animando = True
        peca_animando = peca_pos_promocao
        origem_anim = origem
        destino_anim = destino
        progresso_anim = 0

        # Verifica xeque-mate para o oponente
        cor_op = "b" if cor_jogador == "w" else "w"
        if xeque_mate(tabuleiro, cor_op):
            fim_de_jogo = True
            if cor_jogador == "w":
                mensagem_fim = "XEQUE-MATE! BRANCAS VENCEM"
            else:
                mensagem_fim = "XEQUE-MATE! PRETAS VENCEM"

        # Atualiza estado de roque
        if peca_movida_original.upper() == "K":
            rei_moveu[cor_jogador] = True
        elif peca_movida_original.upper() == "R":
            if cor_jogador == "w":
                if lo == 7 and co == 0:
                    torre_moveu["w_esq"] = True
                elif lo == 7 and co == 7:
                    torre_moveu["w_dir"] = True
            else:
                if lo == 0 and co == 0:
                    torre_moveu["b_esq"] = True
                elif lo == 0 and co == 7:
                    torre_moveu["b_dir"] = True

        movimento_feito = True

    peca_selecionada = None
    return movimento_feito

# ================= LOOP PRINCIPAL =================
rodando = True
while rodando:
    clock.tick(60)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_f:
                tela_cheia_ativa = not tela_cheia_ativa
                if tela_cheia_ativa:
                    info = pygame.display.Info()
                    TELA = pygame.display.set_mode(
                        (info.current_w, info.current_h), pygame.FULLSCREEN
                    )
                else:
                    TELA = pygame.display.set_mode((LARGURA, ALTURA))

        # -----------------------------------------------------------------
        # ALTERACAO: trata cliques para ambos os jogadores no modo PvP,
        # e apenas para brancas no modo vs IA
        # -----------------------------------------------------------------
        if evento.type == pygame.MOUSEBUTTONDOWN and not animando and not fim_de_jogo:
            mouse_x, mouse_y = pygame.mouse.get_pos()

            if tela_cheia_ativa:
                screen_width, screen_height = TELA.get_size()
                offset_x = (screen_width - LARGURA) // 2
                offset_y = (screen_height - ALTURA) // 2
                mouse_x -= offset_x
                mouse_y -= offset_y

            if modo_jogo == "vs_ia":
                # Somente brancas jogam via mouse
                if turno == "w":
                    processar_clique_jogador(mouse_x, mouse_y, "w")

            elif modo_jogo == "pvp":
                # Ambos os jogadores jogam via mouse
                processar_clique_jogador(mouse_x, mouse_y, turno)

    # -----------------------------------------------------------------
    # ALTERACAO: IA so e chamada no modo "vs_ia"
    # -----------------------------------------------------------------
    if modo_jogo == "vs_ia" and turno == "b" and not animando and not fim_de_jogo:
        jogada = jogada_ia_minimax(tabuleiro, profundidade=3, cor_ia="b")
        if jogada:
            origem, destino = jogada
            lo, co = origem
            peca_movida_original = tabuleiro[lo][co]

            tabuleiro, peca_pos_promocao = fazer_movimento(tabuleiro, origem, destino)

            if xeque_mate(tabuleiro, "w"):
                fim_de_jogo = True
                mensagem_fim = "XEQUE-MATE! PRETAS VENCEM"

            animando = True
            peca_animando = peca_pos_promocao
            origem_anim = origem
            destino_anim = destino
            progresso_anim = 0

            if peca_movida_original == "k":
                rei_moveu["b"] = True
            elif peca_movida_original == "r":
                if lo == 0 and co == 0:
                    torre_moveu["b_esq"] = True
                elif lo == 0 and co == 7:
                    torre_moveu["b_dir"] = True
        else:
            print("IA nao encontrou movimentos validos.")

    # Logica de animacao
    if animando:
        progresso_anim += velocidade_anim
        if progresso_anim >= 1:
            progresso_anim = 1
            animando = False
            turno = "b" if turno == "w" else "w"

    # Desenho
    desenhar_tabuleiro()
    desenhar_pecas(tabuleiro)
    desenhar_indicador_turno(turno, modo_jogo)
    desenhar_mensagem_fim(fim_de_jogo, mensagem_fim)

    TELA.fill(COR_FUNDO_TELA_CHEIA)
    screen_width, screen_height = TELA.get_size()
    offset_x = (screen_width - LARGURA) // 2
    offset_y = (screen_height - ALTURA) // 2
    TELA.blit(GAME_SURFACE, (offset_x, offset_y))

    pygame.display.flip()

pygame.quit()
sys.exit()
