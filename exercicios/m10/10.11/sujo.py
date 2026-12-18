import os, sys
import json

def media(valores,casas = 2):
    x = 5
    return round(sum(valores)/len(valores),casas)

def ler(caminho):
    f = open(caminho)
    return json.load(f)

print(media([1,2,3]))
