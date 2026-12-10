import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix
import nucleo

TC = 2 / np.log(1 + np.sqrt(2))


def rotula(temps, tc: float = TC):
    return (temps > tc).astype(int)


def separaTreinoTeste(temps, tc: float = TC, janela: float = 0.3,
                      fracTreino: float = 0.8, seed: int = 0):
    rng = np.random.default_rng(seed)
    foraJanela = np.abs(temps - tc) > janela
    sorteio = rng.random(len(temps)) < fracTreino
    treino = foraJanela & sorteio
    teste = ~treino
    return treino, teste


def treinaClassificador(configs, rotulos):
    return LogisticRegression(max_iter=2000).fit(configs, rotulos)


def avalia(modelo, configs, rotulos):
    pred = modelo.predict(configs)
    return accuracy_score(rotulos, pred), confusion_matrix(rotulos, pred)


def classifica(modelo, configs):
    return modelo.predict(configs)

opc = str(input("Deseja gerar novas configurações? Y/n\n"))

if opc == 'n':
    print("Carregando Nucleo")
    configs, temps, L= nucleo.carregaConfiguracoes("configs_ising.npz")
else:
    print("Gerando configurações...")
    configs, temps = nucleo.geraConfiguracoes(np.linspace(1.5, 3.5, 21), nAmostras=500)
    nucleo.salvaConfiguracoes(configs, temps, "configs_ising.npz")

print("Criando Rótulos...")
rotulos = rotula(temps)

print("Treinando Modelo...")
treino, teste = separaTreinoTeste(temps)
modelo = treinaClassificador(configs[treino], rotulos[treino])

acc, cm = avalia(modelo, configs[teste], rotulos[teste])
print(f"\nAcuracia: {acc}")

print("\n Matriz de Confusão")
print(cm)

print("Classificações")
print(classifica(modelo, configs))
