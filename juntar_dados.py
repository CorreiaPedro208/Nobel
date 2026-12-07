import pandas as pd

# Tabela do Nobel (uma linha por premiação) e tabela do OpenAlex (uma por laureado)
vencedores = pd.read_csv("nobel_vencedores.csv")
openalex = pd.read_csv("openalex_final.csv")

# Do OpenAlex, pega só as colunas novas. nome, ano_premio e categoria já
# estão em vencedores e, repetidas, viriam com sufixos _x e _y
colunas_openalex = ["id", "openalex_id", "nome_openalex", "nome_igual",
                    "citacoes_total", "artigos_total", "artigos_ate_premio"]
openalex = openalex[colunas_openalex]

# how="left" mantém todas as premiações, mesmo sem dados do OpenAlex.
# Quem ganhou dois prêmios recebe os mesmos dados do OpenAlex nas duas linhas
base = vencedores.merge(openalex, on="id", how="left")

base.to_csv("base_analise.csv", index=False, encoding="utf-8")

print("Linhas em nobel_vencedores.csv:", len(vencedores))
print("Linhas em base_analise.csv:", len(base))

# Contagem por laureado (id), não por premiação
sem_dados = base[base["citacoes_total"].isna()]
organizacoes = sem_dados["genero"].isna()
print("\nLaureados sem dados do OpenAlex:", sem_dados["id"].nunique())
print("  organizações (não foram buscadas):", sem_dados.loc[organizacoes, "id"].nunique())
print("  pessoas (sem resultado ou homônimo):", sem_dados.loc[~organizacoes, "id"].nunique())
