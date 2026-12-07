import pandas as pd

vencedores = pd.read_csv("nobel_vencedores.csv")
openalex = pd.read_csv("openalex_final.csv")

colunas_openalex = ["id", "openalex_id", "nome_openalex", "nome_igual",
                    "citacoes_total", "artigos_total", "artigos_ate_premio"]
openalex = openalex[colunas_openalex]

base = vencedores.merge(openalex, on="id", how="left")

base.to_csv("base_analise.csv", index=False, encoding="utf-8")

print("Linhas em nobel_vencedores.csv:", len(vencedores))
print("Linhas em base_analise.csv:", len(base))

sem_dados = base[base["citacoes_total"].isna()]
organizacoes = sem_dados["genero"].isna()
print("\nLaureados sem dados do OpenAlex:", sem_dados["id"].nunique())
print("  organizações (não foram buscadas):", sem_dados.loc[organizacoes, "id"].nunique())
print("  pessoas (sem resultado ou homônimo):", sem_dados.loc[~organizacoes, "id"].nunique())
