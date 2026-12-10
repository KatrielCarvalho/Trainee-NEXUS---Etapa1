import matplotlib.pyplot as plt
import pandas as pd


def TempXMagn():
    df = pd.read_csv("dados_ising.csv")

    fig, axes = plt.subplots(figsize=(14,7))
    axes.plot(df["temperatura"], df["magnetizacao"] , color="black", marker = '.', markersize = 12, mfc = 'dimgray')

    axes.set_xlabel("Temperatura", size = 20)
    axes.set_ylabel("Magnetização", size = 20)

    plt.show()
    plt.savefig("Plots/Magnetizacao.png")

def TempXEnerg():
    df = pd.read_csv("dados_ising.csv")

    fig, axes = plt.subplots(figsize=(14,7))
    axes.plot(df["temperatura"], df["energia"] , color="black", marker = '.', markersize = 12, mfc = 'dimgray')

    axes.set_xlabel("Temperatura", size = 20)
    axes.set_ylabel("Energia", size = 20)

    plt.show()
    plt.savefig("Plots/Energia.png")

def TempXSuscep():
    df = pd.read_csv("dados_ising.csv")

    fig, axes = plt.subplots(figsize=(14,7))
    axes.plot(df["temperatura"], df["susceptibilidade"] , color="black", marker = '.', markersize = 12, mfc = 'dimgray')

    axes.set_xlabel("Temperatura", size = 20)
    axes.set_ylabel("Susceptibilidade", size = 20)

    plt.show()
    plt.savefig("Plots/Susceptibilidade.png")

def TempXCalor():
    df = pd.read_csv("dados_ising.csv")

    fig, axes = plt.subplots(figsize=(14,7))
    axes.plot(df["temperatura"], df["calor_especifico"] , color="black", marker = '.', markersize = 12, mfc = 'dimgray')

    axes.set_xlabel("Temperatura", size = 20)
    axes.set_ylabel("Calor Específico", size = 20)

    plt.show()
    plt.savefig("Plots/Calor.png")

TempXMagn()
TempXEnerg()
TempXSuscep()
TempXCalor()

