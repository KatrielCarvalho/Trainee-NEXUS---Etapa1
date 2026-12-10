import numpy as np

# >PARÂMETROS
J: float = 1
h: float = 0
T: float = 2.0

# *TAMANHO
L: int = 30
L2: int = L*L


def criaRedeSpins() -> list[list[int]]:
    redeSpins = np.random.randint(0, 2, size=(L, L)) * 2 - 1
    return redeSpins


def probabilidadeInverte(redeSpins: list[list[int]]) -> None:
    si = np.random.randint(0, L2)
    somj = 0

    somj += redeSpins.flat[(si + 1) % L2]
    somj += redeSpins.flat[(si - 1) % L2]
    somj += redeSpins.flat[(si + L) % L2]
    somj += redeSpins.flat[(si - L) % L2]

    deltE = (2 * J * redeSpins.flat[si] * somj) + (2 * h * redeSpins.flat[si])
    P = min(1, np.exp(-deltE/T))

    if np.random.uniform(0.0, 1.0) <= P:
        redeSpins.flat[si] *= -1


def sweep(redeSpins: list[list[int]]) -> None:

    for i in range(L2):
        probabilidadeInverte(redeSpins)

def geraConfiguracoes(temperaturas, nAmostras: int, termalizacao: int = 500, intervalo: int = 10):
    global T
    redeSpins = criaRedeSpins()
    configs = np.empty((len(temperaturas) * nAmostras, L2), dtype=np.int8)
    temps = np.empty(len(temperaturas) * nAmostras)
    k = 0

    for t in temperaturas:
        T = t
        for _ in range(termalizacao):
            sweep(redeSpins)
        for _ in range(nAmostras):
            for _ in range(intervalo):
                sweep(redeSpins)
            configs[k] = redeSpins.ravel()
            temps[k] = t
            k += 1

    return configs, temps


def salvaConfiguracoes(configs, temps, caminho: str = "configs_ising.npz") -> None:
    np.savez_compressed(caminho, configs=configs, temps=temps, L=L)


def carregaConfiguracoes(caminho: str = "configs_ising.npz"):
    dados = np.load(caminho)
    return dados["configs"], dados["temps"], int(dados["L"])
