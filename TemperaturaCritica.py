import numpy as np
import pandas as pd

df = pd.read_csv("dados_ising.csv")

Tc_C = df.loc[df["calor_especifico"].idxmax(), "temperatura"]
Tc_chi = df.loc[df["susceptibilidade"].idxmax(), "temperatura"]


Tc_teorico = 2 / np.log(1 + np.sqrt(2))

print(f"Tc_C = {Tc_C}; Tc_chi = {Tc_chi}; Tc_teorico = {Tc_teorico}")
