import os

import pandas as pd

# Arquivo com o resultado da coleta (gerado por coletar_openalex.py)
autores = pd.read_csv("openalex_autores.csv")

# 1. Contagens: quem voltou sem resultado e quem tem nome diferente
sem_resultado = autores["openalex_id"].isna()
nome_diferente = autores["openalex_id"].notna() & (autores["nome_igual"] == False)

print("Total de laureados:", len(autores))
print("Sem resultado no OpenAlex:", sem_resultado.sum())
print("Com nome diferente (nome_igual == False):", nome_diferente.sum())

# 2. Lista para conferir à mão
# Se o arquivo já existe, não sobrescreve, para não apagar as marcações feitas
ARQUIVO_CONFERIR = "openalex_para_conferir.csv"

if not os.path.exists(ARQUIVO_CONFERIR):
    conferir = autores[sem_resultado | nome_diferente]
    conferir = conferir[["id", "nome", "nome_openalex", "categoria", "ano_premio", "citacoes_total"]]
    # Os mais citados primeiro, porque um erro neles pesa mais na análise
    conferir = conferir.sort_values("citacoes_total", ascending=False)
    # Coluna para marcar com "x" quem é outra pessoa (homônimo)
    conferir["errado"] = ""
    # utf-8-sig faz o Excel mostrar os acentos certos
    conferir.to_csv(ARQUIVO_CONFERIR, index=False, encoding="utf-8-sig")
    print(f"\nCriado {ARQUIVO_CONFERIR} com {len(conferir)} linhas para revisar")
else:
    print(f"\n{ARQUIVO_CONFERIR} já existe: usando as marcações dele")

# 3. Os 10 mais citados, para procurar homônimos óbvios
print("\n10 laureados com mais citações:")
top10 = autores.sort_values("citacoes_total", ascending=False).head(10)
print(top10[["nome", "nome_openalex", "categoria", "citacoes_total"]].to_string(index=False))

# 4. Tabela final: apaga os números de quem foi marcado como errado
# sep=None descobre sozinho se o arquivo usa vírgula ou ponto e vírgula (Excel)
try:
    conferido = pd.read_csv(ARQUIVO_CONFERIR, sep=None, engine="python", encoding="utf-8-sig")
except UnicodeDecodeError:
    # O Excel às vezes salva em outra codificação
    conferido = pd.read_csv(ARQUIVO_CONFERIR, sep=None, engine="python", encoding="latin-1")

marcados = conferido["errado"].astype(str).str.strip().str.lower() == "x"
ids_errados = conferido.loc[marcados, "id"]

final = autores.copy()
errados = final["id"].isin(ids_errados)
# As linhas continuam na tabela, só os números ficam vazios (NaN)
final.loc[errados, ["citacoes_total", "artigos_total", "artigos_ate_premio"]] = None
final.to_csv("openalex_final.csv", index=False, encoding="utf-8")

print(f"\nMarcados como errados: {errados.sum()}")
print("Criado openalex_final.csv com", len(final), "linhas")
