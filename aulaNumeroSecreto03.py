


import random 

numero_secreto = 33

print("Jogo do Número Secreto!")
print("Tente adivinhar o número (entre 10 e 100)")


while True:
    chute = int(input("Digite seu palpite: "))

    if chute < 10 or chute > 100:
        print("Digite um número entre 10 e 100!")
        continue

    if chute == numero_secreto:
        print("Parabéns! Você acertou!")
        break


    elif chute == numero_secreto - 1:
        print("Está quente! Você está quase lá!")
    elif chute == numero_secreto + 1:
        print("Está muito quente! Você está quase lá!")
    elif chute < numero_secreto:
        print("O número secreto é maior. Tente novamente.")
    else:
        print("O número secreto é menor. Tente novamente.")