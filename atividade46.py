# Sistema de Avaliação Contínua
# Permita que o usuário digite notas enquanto desejar (perguntando se quer continuar).
# Ao final, exiba a média geral e quantas notas foram informadas.

soma= 0
contagem = 0
continuar = "sim"
while continuar == "sim":
    notas = float(input("Digite sua nota: "))
    contagem += 1
    soma += notas
    continuar = str(input("Deseja continuar?(sim/não): "))
print(f"Ao todo foram {contagem} notas informadas e a média geral foi: {soma/contagem:.2f}")   