jogadores = {}
for i in range(5):
    nome = input("Digite o nome do jogador: ")
    pontos = int(input("Digite os pontos iniciais: "))
    jogadores[nome] = pontos

print("\nTabela Inicial de Pontos:")
for jogador, pontos in jogadores.items():
    print(f"{jogador} : {pontos}")

nome = input("\nDigite o nome do jogador: ")
pontos = int(input("Digite a quantidade de pontos conquistados: "))

if nome in jogadores:
    jogadores[nome] = jogadores[nome] + pontos
    print("Pontuação atualizada com sucesso!")
else:
    print("Jogador não encontrado!")

print("\nTabela Atualizada:")
for jogador, pontos in jogadores.items():
    print(f"{jogador} | {pontos}")


