from flask import Flask, render_template, request, redirect, url_for
import random

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def inicio():

    tabuleiro = jogo["tabuleiro"]
    player = jogo["player"]
    resultado = jogo["resultado"]
    mensagem = ""

    if request.method == "POST" and resultado is None:

        ind = int(request.form["casa"])

        repetir_jogada = False

        if player == 1:
            deposito_adv = [13]
            casa_escolhida = ind + 1
        elif player == 2:
            deposito_adv = [6]
            casa_escolhida = 13 - ind

        jogada_valida = validacao_jogada(tabuleiro, player, ind)

        if jogada_valida:

            jogo["historico"].append({
            "jogador": player,
            "casa": casa_escolhida,
            "captura": 0,
            "jogada_extra": False
            })

            jogo["movimentos"]+=1

            ind = distribuicao_sementes(tabuleiro, ind, deposito_adv)

            sementes_capturadas = captura(tabuleiro, player, ind)

            jogo["historico"][-1]["captura"] = sementes_capturadas

            if sementes_capturadas > 0:
                if player == 1:
                    jogo["capturas_p1"] += 1
                elif player == 2:
                    jogo["capturas_p2"] += 1

            resultado = processar_fim_jogo(tabuleiro)

            if resultado:
                jogo["resultado"] = resultado

            else:
                repetir_jogada = jogada_extra(player, ind)
                if repetir_jogada:
                    jogo["historico"][-1]["jogada_extra"] = True

                    if player == 1:
                        jogo["jogadas_extras_p1"] += 1
                    elif player == 2:
                        jogo["jogadas_extras_p2"] += 1
                
                jogo["player"] = troca_jogador(player, repetir_jogada)
        
        else:
            mensagem = "Jogada inválida! Escolha outra casa." 
    
    pontuacao_p1 = tabuleiro[6]
    pontuacao_p2 = tabuleiro[13]

    if jogo["movimentos"] == 0:
        lider = None

    elif pontuacao_p1 > pontuacao_p2:
        lider = 1

    elif pontuacao_p2 > pontuacao_p1:
        lider = 2

    else:
        lider = 0

    casas_p1, casas_p2 = numeracao_casas()
    casas_validas = casas_disponiveis(tabuleiro, jogo["player"])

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
   
    casas_p1 = list(range(1, 7))
    casas_p2 = list(range(1, 7))

    return casas_p1, casas_p2

def validacao_jogada(tabuleiro:list, player: int, ind:int):
    
    jogada_valida=False
    
    if player==1:
            if 0<=ind<=5 and tabuleiro[ind]>0:
                jogada_valida = True       
            
    elif player==2:
        if 7<=ind<=12 and tabuleiro[ind]>0:
            jogada_valida = True 

    return jogada_valida

def casas_disponiveis(tabuleiro: list, player):
    
    casas = []

    if player == 1:
        for i in range (6):
            if validacao_jogada(tabuleiro, player, i):
                casas.append(i)
          
    elif player == 2:
        for i in range (12, 5, -1):
            if validacao_jogada(tabuleiro, player, i):
                casas.append(i)
    
    return casas

def distribuicao_sementes(tabuleiro:list, ind:int, deposito_adv:list):
    
    sementes = tabuleiro[ind]
    tabuleiro[ind] = 0
       
    while sementes > 0:
        ind = ind + 1
    
        if ind>=len(tabuleiro):
            ind = 0
    
        while ind in deposito_adv:
            ind = ind + 1
            if ind>=len(tabuleiro):
                ind = 0
                
        tabuleiro[ind]= tabuleiro[ind] + 1
        sementes = sementes - 1
    return ind

def captura(tabuleiro:list, player:int, ind:int):
   
    ind_oposta = 12 - ind
    casa_oposta = tabuleiro[ind_oposta]
    casa_final = tabuleiro[ind]

    sementes_capturadas = 0

    if player == 1:
        if 0 <= ind <= 5:
            if casa_final == 1 and casa_oposta > 0:
                sementes_capturadas = casa_final + casa_oposta
                tabuleiro[6] += sementes_capturadas
                tabuleiro[ind] = 0
                tabuleiro[ind_oposta] = 0

    elif player == 2:
        if 7 <= ind <= 12:
            if casa_final == 1 and casa_oposta > 0:
                sementes_capturadas = casa_final + casa_oposta
                tabuleiro[13] += sementes_capturadas
                tabuleiro[ind] = 0
                tabuleiro[ind_oposta] = 0

    return sementes_capturadas
    
def jogada_extra(player:int, ind:int):
    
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
   
    if not repetir_jogada:
        if player == 1:
            player = 2
        else:
            player = 1

    return player

def conferir_fim_jogo(tabuleiro: list):
    
    fim_jogo_p1 = True
    fim_jogo_p2 = True
    
    for i in range(0, 6):
        if tabuleiro[i] > 0:
            fim_jogo_p1 = False
    
    for j in range(7, 13):
        if tabuleiro[j] > 0:
            fim_jogo_p2 = False

    return fim_jogo_p1, fim_jogo_p2

def resultado_fim_jogo (tabuleiro: list, fim_jogo_p1: bool, fim_jogo_p2: bool):
    
    fim_jogo = False
    
    if fim_jogo_p1==True or fim_jogo_p2==True:
        fim_jogo=True
        if fim_jogo_p1==True:
            for j in range (7, 13):
                if tabuleiro[j]>0:
                    tabuleiro[13]+=tabuleiro[j]
                    tabuleiro[j]=0
        if fim_jogo_p2==True:
            for i in range (0, 6):
                if tabuleiro[i]>0:
                    tabuleiro[6]+=tabuleiro[i]
                    tabuleiro[i]=0
    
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
    
    fim_jogo_p1, fim_jogo_p2 = conferir_fim_jogo(tabuleiro)

    if fim_jogo_p1 == True or fim_jogo_p2 == True:
        return resultado_fim_jogo(tabuleiro, fim_jogo_p1, fim_jogo_p2)

def reiniciar_jogo(jogo: dict):
    
    jogo["tabuleiro"] = [4, 4, 4, 4, 4, 4, 0,
                         4, 4, 4, 4, 4, 4, 0]

    jogo["player"] = random.choice([1, 2])

    jogo["resultado"] = None

    jogo["historico"] = []

    jogo["movimentos"] = 0

    jogo["capturas_p1"] = 0

    jogo["capturas_p2"] = 0

    jogo["jogadas_extras_p1"] = 0

    jogo["jogadas_extras_p2"] = 0
    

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

@app.route("/reiniciar", methods=["POST"])
def reiniciar():

    reiniciar_jogo(jogo)

    return redirect(url_for("inicio"))


if __name__ == "__main__":
    app.run(debug=True)