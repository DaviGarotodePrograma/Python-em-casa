import random

jogada_pc = random.choice(["pedra", "papel", "tesoura"])
jogada_eu = input("Escolha pedra, papel ou tesoura: ")

if jogada_eu == jogada_pc:
    print("Empate!")
else:
    if jogada_eu == "pedra":
        if jogada_pc == "tesoura":
            print("Você ganhou!")
        else:
            print("Você perdeu!")
    
    elif jogada_eu == "tesoura":
        if jogada_pc == "papel":
            print("Você ganhou!")
        else:
            print("Você perdeu!")
    
    elif jogada_eu == "papel":
        if jogada_pc == "pedra":
            print("Você ganhou!")
        else:
            print("Você perdeu!")

print("PC escolheu:", jogada_pc)