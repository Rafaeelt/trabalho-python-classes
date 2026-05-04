import json
import os
from models.jogo import Jogo

CAMINHO = 'data/jogos.json'

def carregar_jogos():
    if not os.path.exists(CAMINHO):
        return []
    
    try:
        with open(CAMINHO, 'r', encoding='utf-8') as f:
            dados_json = json.load(f)
            lista = []
            for item in dados_json:
                lista.append(Jogo.de_dict(item))
            return lista
    except:
        # Se o arquivo estiver vazio ou der erro, retorna lista vazia
        return []

def salvar_jogos(lista_jogos):
    dados = []
    for j in lista_jogos:
        dados.append(j.para_dict())
        
    with open(CAMINHO, 'w', encoding='utf-8') as f:
        json.dump(dados, f, indent=4)