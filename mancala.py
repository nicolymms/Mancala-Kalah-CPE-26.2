
from flask import Flask, render_template, request, redirect, url_for
import random

app = Flask(__name__)


# Rota principal: apresenta o tabuleiro e processa as jogadas dos jogadores.
@app.route("/", methods=["GET", "POST"])
def inicio():

    # Recupera as informações atuais da partida.
    tabuleiro = jogo["tabuleiro"]
    player = jogo["player"]
    resultado = jogo["resultado"]
    mensagem = ""

    # Processa uma jogada somente quando o formulário é enviado
    # e a partida ainda não foi encerrada.
    if request.method == "POST" and resultado is None:

        # Obtém o índice da casa selecionada no formulário HTML.
        ind = int(request.form["casa"])

        repetir_jogada = False

        # Define o depósito adversário e converte o índice interno
        # para a numeração das casas apresentada na interface.
        if player == 1:
            deposito_adv = [13]
            casa_escolhida = ind + 1
        elif player == 2:
            deposito_adv = [6]
            casa_escolhida = 13 - ind

        # Verifica se a casa escolhida pertence ao jogador
        # e se possui sementes disponíveis.
        jogada_valida = validacao_jogada(tabuleiro, player, ind)

        if jogada_valida:

            # Registra os dados iniciais do movimento no histórico.
            jogo["historico"].append({
                "jogador": player,
                "casa": casa_escolhida,
                "captura": 0,
                "jogada_extra": False
            })

            # Atualiza a quantidade total de movimentos realizados.
            jogo["movimentos"]+=1

            # Distribui as sementes e recebe o índice da última casa utilizada.
            ind = distribuicao_sementes(tabuleiro, ind, deposito_adv)

            # Verifica se a última semente distribuída permite uma captura.
            sementes_capturadas = captura(tabuleiro, player, ind)

            # Atualiza o histórico com a quantidade de sementes capturadas.
            jogo["historico"][-1]["captura"] = sementes_capturadas

            # Contabiliza as capturas realizadas por cada jogador.
            if sementes_capturadas > 0:
                if player == 1:
                    jogo["capturas_p1"] += 1
                elif player == 2:
                    jogo["capturas_p2"] += 1

            # Verifica se alguma das fileiras ficou vazia e se a partida terminou.
            resultado = processar_fim_jogo(tabuleiro)

            if resultado:
                jogo["resultado"] = resultado

            else:
                # Verifica se a última semente caiu no depósito do próprio jogador.
                repetir_jogada = jogada_extra(player, ind)

                if repetir_jogada:
                    jogo["historico"][-1]["jogada_extra"] = True

                    # Contabiliza as jogadas extras de cada jogador.
                    if player == 1:
                        jogo["jogadas_extras_p1"] += 1
                    elif player == 2:
                        jogo["jogadas_extras_p2"] += 1

                # Mantém o jogador atual ou passa a vez para o adversário.
                jogo["player"] = troca_jogador(player, repetir_jogada)

        else:
            # Informa ao jogador que a casa selecionada não pode ser utilizada.
            mensagem = "Jogada inválida! Escolha outra casa."

    # Obtém a pontuação atual de cada jogador a partir dos depósitos.
    pontuacao_p1 = tabuleiro[6]
    pontuacao_p2 = tabuleiro[13]

    # Identifica o jogador que possui mais sementes nos depósitos.
    # No início da partida, ainda não existe um líder.
    if jogo["movimentos"] == 0:
        lider = None

    elif pontuacao_p1 > pontuacao_p2:
        lider = 1

    elif pontuacao_p2 > pontuacao_p1:
        lider = 2

    else:
        lider = 0

    # Gera a numeração visual das casas e identifica quais estão disponíveis.
    casas_p1, casas_p2 = numeracao_casas()
    casas_validas = casas_disponiveis(tabuleiro, jogo["player"])

    # Envia as informações da partida para o arquivo HTML,
    # responsável por apresentar o tabuleiro e os dados aos jogadores.
    return render_template(
        "index.html",
        tabuleiro=tabuleiro,
        player=jogo["player"],
        resultado=jogo["resultado"],
        mensagem=mensagem,
        casas_p1=casas_p1,
        casas_p2=casas_p2,
        casas_validas=casas_validas,
        historico=jogo["historico"],
        movimentos=jogo["movimentos"],
        lider=lider,
        capturas_p1=jogo["capturas_p1"],
        capturas_p2=jogo["capturas_p2"],
        jogadas_extras_p1=jogo["jogadas_extras_p1"],
        jogadas_extras_p2=jogo["jogadas_extras_p2"]
    )


def numeracao_casas():

    # Cria a numeração de 1 a 6 para as casas de cada jogador,
    # independentemente dos índices utilizados internamente no tabuleiro.
    casas_p1 = list(range(1, 7))
    casas_p2 = list(range(1, 7))

    return casas_p1, casas_p2


def validacao_jogada(tabuleiro:list, player: int, ind:int):

    jogada_valida=False

    # Verifica se o jogador 1 escolheu uma de suas casas
    # e se ela possui pelo menos uma semente.
    if player==1:
            if 0<=ind<=5 and tabuleiro[ind]>0:
                jogada_valida = True

    # Verifica as mesmas condições para as casas do jogador 2.
    elif player==2:
        if 7<=ind<=12 and tabuleiro[ind]>0:
            jogada_valida = True

    return jogada_valida


def casas_disponiveis(tabuleiro: list, player):

    casas = []

    # Percorre as casas do jogador 1 e armazena os índices
    # das casas que podem ser selecionadas.
    if player == 1:
        for i in range (6):
            if validacao_jogada(tabuleiro, player, i):
                casas.append(i)

    # Percorre as casas do jogador 2 em ordem inversa,
    # identificando aquelas que possuem sementes.
    elif player == 2:
        for i in range (12, 5, -1):
            if validacao_jogada(tabuleiro, player, i):
                casas.append(i)

    return casas


def distribuicao_sementes(tabuleiro:list, ind:int, deposito_adv:list):

    # Retira todas as sementes da casa escolhida pelo jogador.
    sementes = tabuleiro[ind]
    tabuleiro[ind] = 0

    while sementes > 0:
        ind = ind + 1

        # Retorna ao início do tabuleiro quando chega ao seu final.
        if ind>=len(tabuleiro):
            ind = 0

        # Ignora o depósito do adversário durante a distribuição.
        while ind in deposito_adv:
            ind = ind + 1
            if ind>=len(tabuleiro):
                ind = 0

        # Coloca uma semente na casa atual.
        tabuleiro[ind]= tabuleiro[ind] + 1
        sementes = sementes - 1

    # Retorna o índice da última casa que recebeu uma semente.
    return ind


def captura(tabuleiro:list, player:int, ind:int):

    # Identifica a casa oposta à última casa que recebeu uma semente.
    ind_oposta = 12 - ind
    casa_oposta = tabuleiro[ind_oposta]
    casa_final = tabuleiro[ind]

    sementes_capturadas = 0

    # Verifica as condições de captura para o jogador 1.
    if player == 1:
        if 0 <= ind <= 5:

            # A captura ocorre quando a última semente cai em uma casa
            # vazia do próprio jogador e a casa oposta possui sementes.
            if casa_final == 1 and casa_oposta > 0:

                # Soma a semente recém-distribuída às sementes da casa oposta
                # e transfere o total para o depósito do jogador 1.
                sementes_capturadas = casa_final + casa_oposta
                tabuleiro[6] += sementes_capturadas
                tabuleiro[ind] = 0
                tabuleiro[ind_oposta] = 0

    # Verifica as mesmas condições de captura para o jogador 2.
    elif player == 2:
        if 7 <= ind <= 12:

            if casa_final == 1 and casa_oposta > 0:

                # Transfere as sementes capturadas para o depósito do jogador 2.
                sementes_capturadas = casa_final + casa_oposta
                tabuleiro[13] += sementes_capturadas
                tabuleiro[ind] = 0
                tabuleiro[ind_oposta] = 0

    # Retorna a quantidade de sementes capturadas para atualizar as estatísticas.
    return sementes_capturadas


def jogada_extra(player:int, ind:int):

    # Se a última semente cair no depósito do próprio jogador,
    # ele recebe o direito de realizar outra jogada.
    if player == 1:
        if ind == 6:
            repetir_jogada=True
        else:
            repetir_jogada=False

    elif player == 2:
        if ind == 13:
            repetir_jogada=True
        else:
            repetir_jogada=False

    return repetir_jogada


def troca_jogador(player: int, repetir_jogada: bool):

    # Alterna o jogador somente quando não há direito a uma jogada extra.
    if not repetir_jogada:
        if player == 1:
            player = 2
        else:
            player = 1

    return player


def conferir_fim_jogo(tabuleiro: list):

    fim_jogo_p1 = True
    fim_jogo_p2 = True

    # Verifica se ainda existem sementes nas casas do jogador 1.
    # Se encontrar alguma, sua fileira não está vazia.
    for i in range(0, 6):
        if tabuleiro[i] > 0:
            fim_jogo_p1 = False

    # Realiza a mesma verificação nas casas do jogador 2.
    for j in range(7, 13):
        if tabuleiro[j] > 0:
            fim_jogo_p2 = False

    return fim_jogo_p1, fim_jogo_p2


def resultado_fim_jogo (tabuleiro: list, fim_jogo_p1: bool, fim_jogo_p2: bool):

    fim_jogo = False

    # A partida termina quando pelo menos uma das fileiras fica vazia.
    if fim_jogo_p1==True or fim_jogo_p2==True:
        fim_jogo=True

        # Se a fileira do jogador 1 estiver vazia,
        # as sementes restantes do jogador 2 vão para seu depósito.
        if fim_jogo_p1==True:
            for j in range (7, 13):
                if tabuleiro[j]>0:
                    tabuleiro[13]+=tabuleiro[j]
                    tabuleiro[j]=0

        # Se a fileira do jogador 2 estiver vazia,
        # as sementes restantes do jogador 1 vão para seu depósito.
        if fim_jogo_p2==True:
            for i in range (0, 6):
                if tabuleiro[i]>0:
                    tabuleiro[6]+=tabuleiro[i]
                    tabuleiro[i]=0

    # Compara as quantidades nos depósitos para determinar o resultado.
    if fim_jogo==True:
        if tabuleiro[6]>tabuleiro[13]:
            return ("O depósito do jogador 1 tem mais sementes\n"
            "VENCEDOR: JOGADOR 1")
        elif tabuleiro[13]>tabuleiro[6]:
            return ("O depósito do jogador 2 tem mais sementes\n"
            "VENCEDOR: JOGADOR 2")
        elif tabuleiro[6]==tabuleiro[13]:
            return ("Os jogadores 1 e 2 tem o mesmo número de sementes em seus depósitos\n "
            "EMPATE")


def processar_fim_jogo(tabuleiro: list):

    # Reúne as informações sobre as fileiras para verificar
    # se alguma delas está vazia.
    fim_jogo_p1, fim_jogo_p2 = conferir_fim_jogo(tabuleiro)

    # Se uma das fileiras estiver vazia, calcula e retorna o resultado final.
    if fim_jogo_p1 == True or fim_jogo_p2 == True:
        return resultado_fim_jogo(tabuleiro, fim_jogo_p1, fim_jogo_p2)


def reiniciar_jogo(jogo: dict):

    # Restaura o tabuleiro para sua configuração inicial,
    # com quatro sementes em cada casa e depósitos vazios.
    jogo["tabuleiro"] = [4, 4, 4, 4, 4, 4, 0,
                         4, 4, 4, 4, 4, 4, 0]

    # Sorteia um novo jogador para iniciar a partida.
    jogo["player"] = random.choice([1, 2])

    # Limpa o resultado e as informações acumuladas na partida anterior.
    jogo["resultado"] = None
    jogo["historico"] = []
    jogo["movimentos"] = 0
    jogo["capturas_p1"] = 0
    jogo["capturas_p2"] = 0
    jogo["jogadas_extras_p1"] = 0
    jogo["jogadas_extras_p2"] = 0


# Dicionário que armazena o estado atual da partida.
# Reúne o tabuleiro, o jogador da vez, o resultado,
# o histórico de movimentos e as estatísticas.
jogo = {
    "tabuleiro": [4, 4, 4, 4, 4, 4, 0,
                  4, 4, 4, 4, 4, 4, 0],
    "player": random.choice([1, 2]),
    "resultado": None,
    "historico": [],
    "movimentos": 0,
    "capturas_p1": 0,
    "capturas_p2": 0,
    "jogadas_extras_p1": 0,
    "jogadas_extras_p2": 0
}


# Rota responsável por receber a solicitação de reinício da partida.
@app.route("/reiniciar", methods=["POST"])
def reiniciar():

    # Restaura o estado do jogo e retorna à página principal.
    reiniciar_jogo(jogo)

    return redirect(url_for("inicio"))

# Executa o servidor Flask quando este arquivo é iniciado diretamente.
if __name__ == "__main__":
    app.run(debug=True)
