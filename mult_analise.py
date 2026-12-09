import matplotlib.pyplot as plt
import numpy as np
import nucleo

print("Iniciando Análise de Múltiplas Temperaturas")

temperaturas = [1.00, 1.50, 2.00, 2.27, 2.50, 3.00, 3.50]
numero_sweeps = 300

print(f"Vamos rodar {numero_sweeps} sweeps para cada uma das {len(temperaturas)} temperaturas.")
print("Isso pode levar alguns segundos. Calculando...\n")

# Grid de gráficos

# Cria uma janela com 2 linhas e 4 colunas
fig, axes = plt.subplots(2, 4, figsize=(14, 7))

# 'flatten()' transforma a grade 2x4 numa lista simples (8)
# Usar 'for' para preencher
espacos_graficos = axes.flatten()

# LOOP de Simulação (Physics part)
# vamos passar por cada temperatura da nossa lista:
for i, temp in enumerate(temperaturas):
    print(f"-> Simulando o sistema para T = {temp:.2f}...")

    # Ajusta a temperatura no nucleo apenas para esta rodada
    nucleo.T = temp

    # cria uma rede nova e misturada para esta temperatura
    rede = nucleo.criaRedeSpins()

    # deixa o sistema evoluir e procurar o equilibrio
    for _ in range(numero_sweeps):
        nucleo.sweep(rede)

    # calcula magnetização (|M|), que é a soma de todos os spins dividida pelo total.
    magnetizacao = abs(np.sum(rede)) / nucleo.L2

    # pega o espaço gráfico correto e desenha a rede nele
    ax = espacos_graficos[i]
    ax.imshow(rede, cmap="Spectral", vmin=-1, vmax=1)

    # coloca o T e o |M| no titulo de cada quadrado
    ax.set_title(f"T = {temp:.2f}\n|M| = {magnetizacao:.2f}", fontsize=10)

    # remove os numeros dos eixos para focar só na imagem
    ax.tick_params(left=False, bottom=False, labelleft=False, labelbottom=False)

# apaga o 8º quadro sobrando
espacos_graficos[7].axis("off")
plt.tight_layout()
plt.show()