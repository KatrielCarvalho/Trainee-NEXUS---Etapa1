import numpy as np
import pandas as pd
import nucleo

# função para calcular a energia média por spin percorrendo a grade
def calcula_energia(rede):
    soma_pares = 0
    
    for i in range(nucleo.L):
        for j in range(nucleo.L):
            spin_atual = rede[i, j]
            
            # Pega apenas o vizinho da direita e o de baixo para não contar repetido
            # O '%' faz a borda dar a volta na rede  -->(condição periódica)
            viz_direita = rede[i, (j + 1) % nucleo.L]
            viz_baixo = rede[(i + 1) % nucleo.L, j]
            
            soma_pares += spin_atual * (viz_direita + viz_baixo)
            
    energia_total = -nucleo.J * soma_pares - nucleo.h * np.sum(rede)
    return energia_total / nucleo.L2


print("Iniciando simulação para gerar os dados...\n")

# 25 temperaturas entre 1.50 e 3.20
temperaturas = np.linspace(1.50, 3.20, 25)

sweeps_equilibrio = 250  # Passos descartados no começo
sweeps_medida = 200      # Passos usados para tirar as médias

# lista vazia para resultado das temperaturas
lista_temp = []
lista_mag = []
lista_erro_mag = []
lista_ene = []
lista_erro_ene = []
lista_susc = []
lista_calor = []

# loop passando por cada temperatura
for temp in temperaturas:
    nucleo.T = temp
    rede = nucleo.criaRedeSpins()

    # deixa o sistema equilibrar antes de medir
    for passo in range(sweeps_equilibrio):
        nucleo.sweep(rede)

    # guarda as medições feitas após o equilíbrio
    amostras_m = []
    amostras_e = []

    for passo in range(sweeps_medida):
        nucleo.sweep(rede)
        
        mag_atual = abs(np.sum(rede)) / nucleo.L2
        ene_atual = calcula_energia(rede)
        
        amostras_m.append(mag_atual)
        amostras_e.append(ene_atual)

    # transformador em array do NumPy para facilitar as contas
    amostras_m = np.array(amostras_m)
    amostras_e = np.array(amostras_e)

    # contas da Magnetização (M) e Susceptibilidade
    media_m = np.mean(amostras_m)
    desvio_m = np.std(amostras_m)
    erro_m = desvio_m / np.sqrt(sweeps_medida)
    
    variancia_m = np.mean(amostras_m ** 2) - (media_m ** 2)
    chi = (nucleo.L2 / temp) * variancia_m

    # contas da Energia e Calor Específico
    media_e = np.mean(amostras_e)
    desvio_e = np.std(amostras_e)
    erro_e = desvio_e / np.sqrt(sweeps_medida)
    
    variancia_e = np.mean(amostras_e ** 2) - (media_e ** 2)
    cv = (nucleo.L2 / (temp ** 2)) * variancia_e

    # salvando os resultados dessa temperatura nas listas
    lista_temp.append(temp)
    lista_mag.append(media_m)
    lista_erro_mag.append(erro_m)
    lista_ene.append(media_e)
    lista_erro_ene.append(erro_e)
    lista_susc.append(chi)
    lista_calor.append(cv)

    print(f"Temperatura T = {temp:.2f} finalizada.")

# todas as listas em uma tabela do Pandas e salva em CSV
tabela = {
    "temperatura": lista_temp,
    "magnetizacao": lista_mag,
    "erro_mag": lista_erro_mag,
    "energia": lista_ene,
    "erro_ene": lista_erro_ene,
    "susceptibilidade": lista_susc,
    "calor_especifico": lista_calor
}

df = pd.DataFrame(tabela)
df.to_csv("dados_ising.csv", index=False)

print("\nPronto! Arquivo 'dados_ising.csv' criado na pasta.")