import random
inicio = int(input("Deseja jogar? 1-sim 2-não "))
if inicio == 1:
   inicio_sim=True
else:
   print("jogo encerrado")
pontos_jogador = 0
pontos_comp =0
while inicio_sim:
    jogada = int(input("EScolha: 1-Pedra 2-Papel 3-Tesoura"))
    comp = random.randint(1,3)
    #jogada invalida
    if jogada>3:
        print("Jogada inválida!")
        jogada = int(input("EScolha: 1-Pedra 2-Papel 3-Tesoura"))
    # jogador Pedra 
    elif jogada == 1:
        if comp==3:
         print("Voce ganhou! computador jogou tesoura")
         pontos_jogador+=1
        else:
            if comp==2:
              print("Voce perdeu! computador jogou papel")
              pontos_comp+=1
            else:
              print("Impate! computador tambem jogou pedra")
    #jogador papel 
    elif jogada ==2:
        if comp ==1:
          print("Voce ganhou! computador jogou pedra")
          pontos_jogador+=1
        elif comp ==3:
           print("Voce perdeu! computador jogou tesoura")
           pontos_comp+=1
        else:
           print("Impate! o computador tambem jogou papel")
    #jogador tesoura
    else:
        if comp ==2:
          ("Voce ganhou! o computador jogou papel")
          pontos_jogador+=1
        elif comp==1:
           ("Voce perdeu! o computador jogou pedra")
           pontos_comp+=1
        else:
           print("Impate! o computador tambem jogou tesoura")
    print(f"Seus pontos:{pontos_jogador}")
    print(f"Pontos computador:{pontos_comp}")
    inicio = int(input("Deseja jogar? 1-sim 2-não"))
    if inicio == 1:
        inicio_sim=True
    else:
        print("jogo encerrado")
        break
