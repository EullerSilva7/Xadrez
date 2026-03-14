import os
import pygame
import sys
import math
import random
import copy

#tabuleiro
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

#roque
rei_moveu = {"w": False, "b": False}
torre_moveu = {
    "w_esq": False,
    "w_dir": False,
    "b_esq": False,
    "b_dir": False
}

#sistema de pontuação
valores_pecas = {
    "P": 1,
    "N": 3,
    "B": 3,
    "R": 5,
    "Q": 9,
    "K": 1000 
}

# --- FUNÇÃO AUXILIAR PARA ESPELHAR TABELAS ---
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
    [5, 10, 10, 10, 10, 10, 10, 5], # Fileira de ataque
    [-5, 0, 0, 0, 0, 0, 0, -5],
    [-5, 0, 0, 0, 0, 0, 0, -5],
    [-5, 0, 0, 0, 0, 0, 0, -5],
    [-5, 0, 0, 0, 0, 0, 0, -5],
    [-5, 0, 0, 0, 0, 0, 0, -5],
    [0, 0, 0, 5, 5, 0, 0, 0] # Posições iniciais do lado do rei e rainha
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

tabela_rei_meio_jogo_branco = [ # Rei no meio do jogo deve ficar seguro
    [-30, -40, -40, -50, -50, -40, -40, -30],
    [-30, -40, -40, -50, -50, -40, -40, -30],
    [-30, -40, -40, -50, -50, -40, -40, -30],
    [-30, -40, -40, -50, -50, -40, -40, -30],
    [-20, -30, -30, -40, -40, -30, -30, -20],
    [-10, -20, -20, -20, -20, -20, -20, -10],
    [20, 20, 0, 0, 0, 0, 20, 20],
    [20, 30, 10, 0, 0, 10, 30, 20] # Roque e segurança
]
tabela_rei_meio_jogo_preta = espelhar_tabela(tabela_rei_meio_jogo_branco)

# IMPORTANTE: No final do jogo, a tabela do rei muda para incentivá-lo a se centralizar.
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

# Mapeamento para facilitar o acesso nas funções
piece_square_tables = {
    'P': tabela_peao_branco, 'p': tabela_peao_preta,
    'N': tabela_cavalo_branco, 'n': tabela_cavalo_preta,
    'B': tabela_bispo_branco, 'b': tabela_bispo_preta,
    'R': tabela_torre_branco, 'r': tabela_torre_preta,
    'Q': tabela_rainha_branco, 'q': tabela_rainha_preta,
    # As tabelas do rei são dinâmicas, não as coloque aqui diretamente
}

def avaliar_tabuleiro(tabuleiro):
    pontuacao = 0
    
    # Lógica para determinar se é final de jogo (simplificada, pode ser aprimorada)
    num_pecas_total = 0
    num_rainhas = 0
    for r in range(8):
        for c in range(8):
            peca = tabuleiro[r][c]
            if peca!= ' ':
                num_pecas_total += 1
                if peca.upper() == 'Q':
                    num_rainhas += 1
    
    is_end_game = (num_pecas_total < 10 or num_rainhas < 2)

    for r in range(8):
        for c in range(8):
            peca = tabuleiro[r][c]
            if peca!= " ":
                valor_base = valores_pecas[peca.upper()]
                
                valor_posicional = 0
                # Use a tabela apropriada para o rei dependendo da fase do jogo
                if peca.upper() == 'K':
                    if is_end_game:
                        valor_posicional = tabela_rei_fim_jogo_branco[r][c] if peca.isupper() else tabela_rei_fim_jogo_preta[r][c]
                    else:
                        valor_posicional = tabela_rei_meio_jogo_branco[r][c] if peca.isupper() else tabela_rei_meio_jogo_preta[r][c]
                else:
                    # Para as outras peças, use as tabelas padrão
                    valor_posicional = piece_square_tables[peca][r][c]
                
                # A pontuação posicional é geralmente um valor pequeno, por isso a divisão por 100
                if peca.islower(): # Pretas (IA)
                    pontuacao += (valor_base + valor_posicional / 100)
                else: # Brancas (Jogador)
                    pontuacao -= (valor_base + valor_posicional / 100)
                    


    return pontuacao

# ---------------- FUNÇÕES AUXILIARES PARA MOVIMENTOS E IA ----------------

# ================= IMPORTS =================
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
    """
    Cria uma *nova* cópia do tabuleiro e aplica o movimento.
    Isso é essencial para o Minimax não modificar o tabuleiro original.
    Retorna o novo tabuleiro e a peça resultante (considerando promoção).
    """
    novo_tabuleiro = copy.deepcopy(tabuleiro) # Usa deepcopy para tabuleiros aninhados
    
    lo, co = origem
    ld, cd = destino
    
    peca_movida_original = novo_tabuleiro[lo][co]
    peca_resultante = peca_movida_original # Assume que a peça não muda após o movimento

    # Aplica o movimento
    novo_tabuleiro[ld][cd] = peca_movida_original
    novo_tabuleiro[lo][co] = " "

    # Lógica para Roque (se um rei move 2 casas, move a torre junto)
    if peca_movida_original.upper() == "K" and abs(co - cd) == 2:
        # Roque para a direita (lado do rei)
        if cd == 6: # Para brancas e pretas
            novo_tabuleiro[ld][5] = novo_tabuleiro[ld][7] # Move torre de h para f
            novo_tabuleiro[ld][7] = " "
        # Roque para a esquerda (lado da rainha)
        elif cd == 2: # Para brancas e pretas
            novo_tabuleiro[ld][3] = novo_tabuleiro[ld][0] # Move torre de a para d
            novo_tabuleiro[ld][0] = " "

    # Lógica para Promoção de Peão
    if peca_movida_original.upper() == "P" and (ld == 0 or ld == 7): # Peão alcança a última fileira
        if peca_movida_original.isupper(): # Peão branco
            novo_tabuleiro[ld][cd] = "Q" # Promove para Rainha
            peca_resultante = "Q" # Atualiza a peça resultante para a animação
        else: # Peão preto
            novo_tabuleiro[ld][cd] = "q"
            peca_resultante = "q" # Atualiza a peça resultante para a animação

    return novo_tabuleiro, peca_resultante

# ---------------- MOVIMENTOS ----------------
def movimento_valido(tabuleiro, origem, destino, cor_do_jogador_que_move):
    """
    Verifica se um movimento é válido de acordo com as regras do xadrez,
    incluindo a checagem se o próprio rei ficará em xeque.
    """
    linha_o, coluna_o = origem
    linha_d, coluna_d = destino
    peca = tabuleiro[linha_o][coluna_o]

    if peca == " ":
        return False

    # Verifica se o movimento é para a mesma casa
    if origem == destino:
        return False

    destino_peca = tabuleiro[linha_d][coluna_d]

    # Impede capturar peças da mesma cor
    if destino_peca!= " ":
        if (peca.isupper() and destino_peca.isupper()) or \
           (peca.islower() and destino_peca.islower()):
            return False

    # Checagens específicas de cada peça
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
        # Para o rei, a checagem de roque já está incluída em movimento_rei
        is_valid_piece_move = movimento_rei(tabuleiro, origem, destino)
    
    if not is_valid_piece_move:
        return False


    tabuleiro_apos_movimento, _ = fazer_movimento(tabuleiro, origem, destino)

    # Verifica se o rei do jogador que moveu está em xeque após o movimento
    if esta_em_xeque(tabuleiro_apos_movimento, cor_do_jogador_que_move):
        return False # Movimento é ilegal porque deixa o rei em xeque

    return True

def movimento_peao(tabuleiro, origem, destino):
    linha_o, coluna_o = origem
    linha_d, coluna_d = destino
    peca = tabuleiro[linha_o][coluna_o]

    direcao = -1 if peca.isupper() else 1
    linha_inicial = 6 if peca.isupper() else 1

    # Movimento para frente
    if coluna_o == coluna_d:
        if tabuleiro[linha_d][coluna_d] == " ": # Destino deve estar vazio
            if linha_d == linha_o + direcao: # Um passo
                return True
            if linha_o == linha_inicial and linha_d == linha_o + 2 * direcao: # Dois passos da linha inicial
                if tabuleiro[linha_o + direcao][coluna_o] == " ": # Casa intermediária vazia
                    return True
    
    # Captura
    if abs(coluna_d - coluna_o) == 1 and linha_d == linha_o + direcao:
        if tabuleiro[linha_d][coluna_d]!= " ": # Deve haver uma peça para capturar
            return True
        # TODO: Implementar En Passant aqui

    return False

def movimento_torre(tabuleiro, origem, destino):
    linha_o, coluna_o = origem
    linha_d, coluna_d = destino
    
    # Não pode mover na diagonal
    if linha_o!= linha_d and coluna_o!= coluna_d:
        return False

    passo_linha = 0 if linha_o == linha_d else (1 if linha_d > linha_o else -1)
    passo_coluna = 0 if coluna_o == coluna_d else (1 if coluna_d > coluna_o else -1)

    linha_atual, coluna_atual = linha_o + passo_linha, coluna_o + passo_coluna

    while (linha_atual, coluna_atual)!= (linha_d, coluna_d):
        if tabuleiro[linha_atual][coluna_atual]!= " ":
            return False # Caminho bloqueado
        linha_atual += passo_linha
        coluna_atual += passo_coluna

    return True

def movimiento_cavalo(origem, destino):
    linha_o, coluna_o = origem
    linha_d, coluna_d = destino
    # Movimento em L: 2 casas em uma direção (horizontal/vertical) e 1 casa na outra
    return (abs(linha_o - linha_d), abs(coluna_o - coluna_d)) in [(2,1),(1,2)]

def movimento_bispo(tabuleiro, origem, destino):
    linha_o, coluna_o = origem
    linha_d, coluna_d = destino
    
    # Não pode mover se não for na diagonal
    if abs(linha_o - linha_d)!= abs(coluna_o - coluna_d):
        return False

    passo_linha = 1 if linha_d > linha_o else -1
    passo_coluna = 1 if coluna_d > coluna_o else -1

    linha_atual, coluna_atual = linha_o + passo_linha, coluna_o + passo_coluna

    while (linha_atual, coluna_atual)!= (linha_d, coluna_d):
        if tabuleiro[linha_atual][coluna_atual]!= " ":
            return False # Caminho bloqueado
        linha_atual += passo_linha
        coluna_atual += passo_coluna

    return True

def movimento_rainha(tabuleiro, origem, destino):
    # Rainha combina os movimentos de torre e bispo
    return movimento_torre(tabuleiro, origem, destino) or \
           movimento_bispo(tabuleiro, origem, destino)

def movimento_rei(tabuleiro, origem, destino):
    linha_o, coluna_o = origem
    linha_d, coluna_d = destino
    peca = tabuleiro[linha_o][coluna_o]
    cor = "w" if peca.isupper() else "b"

    # Movimento normal do rei (uma casa em qualquer direção)
    if max(abs(linha_o - linha_d), abs(coluna_o - coluna_d)) == 1:
        return True

    if linha_o == linha_d and abs(coluna_d - coluna_o) == 2:
        return pode_rocar(tabuleiro, origem, destino, cor)

    return False

def pode_rocar(tabuleiro, origem, destino, cor):
    linha_o, coluna_o = origem
    linha_d, coluna_d = destino
    
    # Se o rei já moveu, não pode rocar
    if rei_moveu[cor]:
        return False

    # Não pode rocar se o rei está em xeque no momento
    if esta_em_xeque(tabuleiro, cor): # Depende da implementação de esta_em_xeque
        return False

    # Roque Grande (lado da rainha)
    if coluna_d == 2:
        if torre_moveu[f"{cor}_esq"]: # Torre da esquerda já moveu
            return False
        # Caminho entre rei e torre deve estar vazio
        if tabuleiro[linha_o][1]!= " " or \
           tabuleiro[linha_o][2]!= " " or \
           tabuleiro[linha_o][3]!= " ":
            return False
 
        return True

    # Roque Pequeno (lado do rei)
    elif coluna_d == 6:
        if torre_moveu[f"{cor}_dir"]: # Torre da direita já moveu
            return False
        # Caminho entre rei e torre deve estar vazio
        if tabuleiro[linha_o][5] != " " or \
           tabuleiro[linha_o][6]!= " ":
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

            # Verifica se a peça pertence à cor do jogador atual
            if (cor == "w" and peca.isupper()) or \
               (cor == "b" and peca.islower()):

                for linha_d in range(8):
                    for coluna_d in range(8):
                        if movimento_valido(tabuleiro, (linha_o,coluna_o), (linha_d,coluna_d), cor):
                            movimentos.append(((linha_o,coluna_o),(linha_d,coluna_d)))

    return movimentos

# ---------------- IA COM MINIMAX E ALPHA-BETA ----------------

def minimax(tabuleiro, profundidade, alfa, beta, maximizando_jogador, cor_ia):
    """
    Algoritmo Minimax com poda Alpha-Beta.
    maximizando_jogador = True se for a vez da IA (que quer maximizar a pontuação).
    maximizando_jogador = False se for a vez do oponente (que quer minimizar a pontuação da IA).
    """
    if profundidade == 0: # Base da recursão: avalia o tabuleiro na profundidade máxima
        return avaliar_tabuleiro(tabuleiro)

    cor_atual = cor_ia if maximizando_jogador else ("w" if cor_ia == "b" else "b")
    
    movimentos_possiveis = gerar_movimentos_validos(tabuleiro, cor_atual)

 
    if not movimentos_possiveis:

        return avaliar_tabuleiro(tabuleiro) # Simplificado por enquanto

    if maximizando_jogador: # Vez da IA (preta), tenta maximizar a pontuação
        melhor_valor = -math.inf
        for origem, destino in movimentos_possiveis:
            novo_tabuleiro, _ = fazer_movimento(tabuleiro, origem, destino) # Ignora a peça resultante aqui
            valor = minimax(novo_tabuleiro, profundidade - 1, alfa, beta, False, cor_ia) # Próxima jogada é do oponente (minimizador)
            melhor_valor = max(melhor_valor, valor)
            alfa = max(alfa, melhor_valor)
            if beta <= alfa:
                break # Poda Alpha-Beta
        return melhor_valor
    else: # Vez do oponente (branca), tenta minimizar a pontuação da IA
        melhor_valor = math.inf
        for origem, destino in movimentos_possiveis:
            novo_tabuleiro, _ = fazer_movimento(tabuleiro, origem, destino) # Ignora a peça resultante aqui
            valor = minimax(novo_tabuleiro, profundidade - 1, alfa, beta, True, cor_ia) # Próxima jogada é da IA (maximizador)
            melhor_valor = min(melhor_valor, valor)
            beta = min(beta, melhor_valor)
            if beta <= alfa:
                break # Poda Alpha-Beta
        return melhor_valor

def jogada_ia_minimax(tabuleiro, profundidade, cor_ia):
    """
    Função principal para a IA escolher seu melhor movimento usando Minimax.
    """
    melhor_movimento = None
    melhor_pontuacao = -math.inf # A IA tenta maximizar sua pontuação

    movimentos_validos_ia = gerar_movimentos_validos(tabuleiro, cor_ia)

    for origem, destino in movimentos_validos_ia:
        # Simula o movimento
        novo_tabuleiro, _ = fazer_movimento(tabuleiro, origem, destino) # Ignora a peça resultante aqui

        pontuacao = minimax(novo_tabuleiro, profundidade - 1, -math.inf, math.inf, False, cor_ia) 
        
        if pontuacao > melhor_pontuacao:
            melhor_pontuacao = pontuacao
            melhor_movimento = (origem, destino)
            
    return melhor_movimento

# ---------------- PYGAME ----------------
pygame.init()

LARGURA = 640
ALTURA = 640
TELA = pygame.display.set_mode((LARGURA, ALTURA), pygame.FULLSCREEN)
TAMANHO_QUADRADO = min(LARGURA, ALTURA) // 8

BRANCO = (240, 217, 181)
PRETO = (181, 136, 99)

TELA = pygame.display.set_mode((LARGURA, ALTURA))
clock = pygame.time.Clock()

# CORES (tema escuro clássico)
PRETO = (10, 10, 10)
CINZA_ESCURO = (30, 30, 30)
CINZA = (70, 70, 70)
BRANCO = (230, 230, 230)
DOURADO = (200, 170, 80)

# FONTES
fonte_titulo = pygame.font.SysFont("timesnewroman", 72, bold=True)
fonte_menu = pygame.font.SysFont("timesnewroman", 40)

def desenhar_fundo_xadrez():
    for linha in range(8):
        for coluna in range(8):
            cor = CINZA_ESCURO if (linha + coluna) % 2 == 0 else PRETO
            pygame.draw.rect(
                TELA,
                cor,
                (coluna * TAMANHO_QUADRADO, linha * TAMANHO_QUADRADO, TAMANHO_QUADRADO, TAMANHO_QUADRADO)
            )

def menu():
    opcoes = ["Jogar vs IA", "Sair"]
    selecionado = 0

    while True:
        clock.tick(60)
        desenhar_fundo_xadrez()

        # TÍTULO
        titulo = fonte_titulo.render("XADREZ", True, DOURADO)
        TELA.blit(
            titulo,
            (LARGURA//2 - titulo.get_width()//2, 80)
        )

        # OPÇÕES
        for i, texto in enumerate(opcoes):
            cor = DOURADO if i == selecionado else BRANCO
            surf = fonte_menu.render(texto, True, cor)

            x = LARGURA // 2 - surf.get_width() // 2
            y = 260 + i * 70
            rect = pygame.Rect(x - 20, y - 10,
                               surf.get_width() + 40,
                               surf.get_height() + 20)

            # Destaque do botão
            if i == selecionado:
                pygame.draw.rect(TELA, CINZA, rect, border_radius=8)

            TELA.blit(surf, (x, y))

        pygame.display.flip()

        # EVENTOS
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
                    y = 260 + i * 70
                    rect = pygame.Rect(
                        x - 20, y - 10,
                        surf.get_width() + 40,
                        surf.get_height() + 20
                    )
                    if rect.collidepoint(mx, my):
                        return opcoes[i]
escolha = menu()
if escolha == "Sair":
    pygame.quit(); sys.exit()

# aqui continua o código que inicializa tabuleiro, loop principal etc.

# Defina a cor de fundo desejada para o modo tela cheia
COR_FUNDO_TELA_CHEIA = (50, 50, 50) # Cinza escuro. Mude para a cor que quiser!

# Variáveis para controle de tela cheia
tela_cheia_ativa = False
TELA = pygame.display.set_mode((LARGURA, ALTURA)) # Janela inicial
# Criar uma superfície para o jogo na resolução original (640x640)
GAME_SURFACE = pygame.Surface((LARGURA, ALTURA))

pygame.display.set_caption("Xadrez com IA Inteligente")

# ================= XEQUE-MATE (UI) =================
fim_de_jogo = False
mensagem_fim = ""
FONTE_FIM = pygame.font.SysFont(None, 64)

clock = pygame.time.Clock()
tabuleiro = criar_tabuleiro()

imagens = {}

# Mova estas variáveis para CIMA, antes de carregar_imagens()
animando = False
peca_animando = None
origem_anim = None
destino_anim = None
progresso_anim = 0
velocidade_anim = 0.15 # Velocidade da animação

# --- FUNÇÕES DE DESENHO (MOVIDAS PARA CIMA) ---
def desenhar_tabuleiro():
    for linha in range(8):
        for coluna in range(8):
            cor = BRANCO if (linha + coluna) % 2 == 0 else PRETO
            pygame.draw.rect(GAME_SURFACE, cor, # Desenha na GAME_SURFACE
                             (coluna*TAMANHO_QUADRADO,
                              linha*TAMANHO_QUADRADO,
                              TAMANHO_QUADRADO,
                              TAMANHO_QUADRADO))

    

def desenhar_pecas(tabuleiro):
    for linha in range(8):
        for coluna in range(8):
            peca = tabuleiro[linha][coluna]
            if peca!= " ":
                
       # destaque por cima de tudo
              if peca_selecionada:
                  l, c = peca_selecionada
                  pygame.draw.rect(GAME_SURFACE, (255, 0, 0),
                                   (c*TAMANHO_QUADRADO, l*TAMANHO_QUADRADO,
                                    TAMANHO_QUADRADO, TAMANHO_QUADRADO), 3)
                
                # Não desenha a peça que está sendo animada em sua posição original
            if animando and (linha, coluna) == destino_anim:
                    continue # Já será desenhada na posição animada
            cor = "w" if peca.isupper() else "b"
            nome = cor + peca.lower()
                
                # DEBUG: Verificação para garantir que a imagem existe
            if nome in imagens:
                    GAME_SURFACE.blit(imagens[nome], # Desenha na GAME_SURFACE
                              (coluna*TAMANHO_QUADRADO,
                               linha*TAMANHO_QUADRADO))
            else:
                print(f"ERRO DE DESENHO: Imagem '{nome}' não encontrada para peça '{peca}' na posição ({linha}, {coluna}).")

def desenhar_mensagem_fim():
    if not fim_de_jogo:
        return

    # Fundo semi-transparente
    overlay = pygame.Surface((LARGURA, ALTURA))
    overlay.set_alpha(180)
    overlay.fill((0, 0, 0))
    GAME_SURFACE.blit(overlay, (0, 0))

    # Texto principal
    texto = FONTE_FIM.render(mensagem_fim, True, (255, 255, 255))
    rect = texto.get_rect(center=(LARGURA // 2, ALTURA // 2))
    GAME_SURFACE.blit(texto, rect)

    # Texto auxiliar
    subtitulo = pygame.font.SysFont(None, 32).render(
        "Feche a janela para sair", True, (200, 200, 200)
    )
    GAME_SURFACE.blit(
        subtitulo,
        subtitulo.get_rect(center=(LARGURA // 2, ALTURA // 2 + 50))
    )

    if animando:
        # Desenha a peça animada
        cor = "w" if peca_animando.isupper() else "b"
        nome_da_imagem_a_usar = cor + peca_animando.lower() # Nome que o Pygame tenta buscar

        if nome_da_imagem_a_usar in imagens:
            ease = 1 - math.cos(progresso_anim * math.pi / 2)

            x0 = origem_anim[1] * TAMANHO_QUADRADO
            y0 = origem_anim[0] * TAMANHO_QUADRADO
            x1 = destino_anim[1] * TAMANHO_QUADRADO
            y1 = destino_anim[0] * TAMANHO_QUADRADO

            x = x0 + (x1 - x0) * ease
            y = y0 + (y1 - y0) * ease

            GAME_SURFACE.blit(imagens[nome_da_imagem_a_usar], (x, y)) # Desenha na GAME_SURFACE
        else:
            print(f"ERRO DE ANIMAÇÃO: Imagem '{nome_da_imagem_a_usar}' não encontrada no dicionário 'imagens' para animação de '{peca_animando}'.")

def carregar_imagens():
    base = os.path.dirname(__file__)
    pasta = os.path.join(base, "assets", "pieces")

    pecas = ["wp","wr","wn","wb","wq","wk",
             "bp","br","bn","bb","bq","bk"]

    for p in pecas:
        caminho = os.path.join(pasta, f"{p}.png")
        imagens[p] = pygame.transform.scale(
            pygame.image.load(caminho),
            (TAMANHO_QUADRADO, TAMANHO_QUADRADO)
        )

carregar_imagens()

peca_selecionada = None
turno = "w"

# ---------------- LOOP PRINCIPAL DO JOGO ----------------
rodando = True
while rodando:
    clock.tick(60)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        
        # Lógica para alternar tela cheia
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_f: # Pressionou 'f' para alternar tela cheia
                tela_cheia_ativa = not tela_cheia_ativa
                if tela_cheia_ativa:
                    # Obtém a resolução atual do monitor
                    info = pygame.display.Info()
                    current_w, current_h = info.current_w, info.current_h
                    TELA = pygame.display.set_mode((current_w, current_h), pygame.FULLSCREEN)
                else:
                    TELA = pygame.display.set_mode((LARGURA, ALTURA)) # Volta para modo janela

        if evento.type == pygame.MOUSEBUTTONDOWN and not animando and turno == "w" and not fim_de_jogo:
            mouse_x, mouse_y = pygame.mouse.get_pos()

            if tela_cheia_ativa:
                # Calcula centralização do tabuleiro para mouse em tela cheia
                screen_width, screen_height = TELA.get_size()
                offset_x = (screen_width - LARGURA) // 2
                offset_y = (screen_height - ALTURA) // 2
                mouse_x -= offset_x
                mouse_y -= offset_y

            coluna = mouse_x // TAMANHO_QUADRADO
            linha = mouse_y // TAMANHO_QUADRADO

            if not (0 <= linha < 8 and 0 <= coluna < 8):
                peca_selecionada = None
                continue

            # 1️⃣ SELECIONAR PEÇA
            if peca_selecionada is None:
                if tabuleiro[linha][coluna] != " " and tabuleiro[linha][coluna].isupper():
                    peca_selecionada = (linha, coluna)
            else:
                origem = peca_selecionada
                destino = (linha, coluna)

                peca_pos_promocao = None

                if movimento_valido(tabuleiro, origem, destino, "w"):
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

                    if xeque_mate(tabuleiro, "b"):
                        fim_de_jogo = True
                        mensagem_fim = "XEQUE-MATE! BRANCAS VENCEM"

                peca_selecionada = None
                
                if peca_movida_original == "K":
                    rei_moveu["w"] = True

                elif peca_movida_original == "R":
                    if lo == 7 and co == 0:
                        torre_moveu["w_esq"] = True
                    elif lo == 7 and co == 7:
                        torre_moveu["w_dir"] = True


    # ---------------- Lógica da IA ----------------
    if turno == "b" and not animando:
 
        jogada = jogada_ia_minimax(tabuleiro, profundidade=3, cor_ia="b") # Tente 4 ou 5 se quiser mais inteligência

        if jogada:
            origem, destino = jogada
            lo, co = origem
            linha, coluna = destino

            peca_movida_original = tabuleiro[lo][co] # Peça antes do movimento

            tabuleiro_temp_ia, peca_pos_promocao = fazer_movimento(tabuleiro, origem, destino)
            tabuleiro = tabuleiro_temp_ia # Atualiza o tabuleiro principal com o novo estado
        # Verifica xeque-mate contra as brancas
            if xeque_mate(tabuleiro, "w"):
                fim_de_jogo = True
                mensagem_fim = "XEQUE-MATE! PRETAS VENCEM"    

            animando = True
            peca_animando = peca_pos_promocao
            origem_anim = origem
            destino_anim = destino
            progresso_anim = 0

            # Atualiza o estado de roque para a IA (pretas)
            if peca_movida_original == "k": # Use a peça original para verificar o rei
                rei_moveu["b"] = True
            elif peca_movida_original == "r": # Use a peça original para verificar a torre
                if lo == 0 and co == 0:
                    torre_moveu["b_esq"] = True
                elif lo == 0 and co == 7:
                    torre_moveu["b_dir"] = True
        else:
            print("IA não encontrou movimentos válidos.")

    # ---------------- Lógica de Animação ----------------
    if animando:
        progresso_anim += velocidade_anim
        if progresso_anim >= 1:
            progresso_anim = 1
            animando = False
            turno = "b" if turno == "w" else "w"
 
    desenhar_tabuleiro()
    desenhar_pecas(tabuleiro)

    TELA.fill(COR_FUNDO_TELA_CHEIA) 
    
    screen_width, screen_height = TELA.get_size()
    offset_x = (screen_width - LARGURA) // 2
    offset_y = (screen_height - ALTURA) // 2
    
    TELA.blit(GAME_SURFACE, (offset_x, offset_y))
    
    desenhar_mensagem_fim()

    pygame.display.flip() 

pygame.quit()
sys.exit()