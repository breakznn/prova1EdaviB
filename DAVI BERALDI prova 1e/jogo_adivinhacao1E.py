#Davi Beraldi Skrzepszak n° 06
import random
import os

# Sorteia o número
sorteado = random.randrange(0, 100)
print("Número sorteado (debug):", sorteado)

erros = 0
jogador = None  # inicializa para evitar erro

while sorteado != jogador:
    try:
        jogador = int(input("Digite seu número: "))
    except ValueError:
        print("Por favor, digite um número inteiro!")
        continue

    # Limpa a tela (Windows/Linux/Mac)
    os.system('cls' if os.name == 'nt' else 'clear')

    if sorteado > jogador:
        print("ERRO, o número sorteado é maior que o digitado.")
        erros += 1
    elif sorteado < jogador:
        print("ERRO, o número sorteado é menor que o digitado.")
        erros += 1

# Exibe a quantidade de tentativas (incluindo o acerto)
print("Número {}, você acertou em {} tentativas".format(jogador, erros + 1))