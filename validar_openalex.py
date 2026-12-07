import os

import pandas as pd

autores = pd.read_csv("openalex_autores.csv")

sem_resultado = autores["openalex_id"].isna()
nome_diferente = autores["openalex_id"].notna() & (autores["nome_igual"] == False)

print("Total de laureados:", len(autores))
print("Sem resultado no OpenAlex:", sem_resultado.sum())
print("Com nome diferente (nome_igual == False):", nome_diferente.sum())

ARQUIVO_CONFERIR = "openalex_para_conferir.csv"

if not os.path.exists(ARQUIVO_CONFERIR):
    conferir = autores[sem_resultado | nome_diferente]
    conferir = conferir[["id", "nome", "nome_openalex", "categoria", "ano_premio", "citacoes_total"]]
    conferir = conferir.sort_values("citacoes_total", ascending=False)
    conferir["errado"] = ""
    conferir.to_csv(ARQUIVO_CONFERIR, index=False, encoding="utf-8-sig")
    print(f"\nCriado {ARQUIVO_CONFERIR} com {len(conferir)} linhas para revisar")
else:
    print(f"\n{ARQUIVO_CONFERIR} já existe: usando as marcações dele")

print("\n10 laureados com mais citações:")
top10 = autores.sort_values("citacoes_total", ascending=False).head(10)
print(top10[["nome", "nome_openalex", "categoria", "citacoes_total"]].to_string(index=False))

try:
    conferido = pd.read_csv(ARQUIVO_CONFERIR, sep=None, engine="python", encoding="utf-8-sig")
except UnicodeDecodeError:
    conferido = pd.read_csv(ARQUIVO_CONFERIR, sep=None, engine="python", encoding="latin-1")

marcados = conferido["errado"].astype(str).str.strip().str.lower() == "x"
ids_errados = conferido.loc[marcados, "id"]

final = autores.copy()
errados = final["id"].isin(ids_errados)
final.loc[errados, ["citacoes_total", "artigos_total", "artigos_ate_premio"]] = None
final.to_csv("openalex_final.csv", index=False, encoding="utf-8")

print(f"\nMarcados como errados: {errados.sum()}")
print("Criado openalex_final.csv com", len(final), "linhas")
