import os
import time

import pandas as pd
import requests

# A chave fica em chave.txt, que está no .gitignore e nunca vai para o GitHub
API_KEY = open("chave.txt").read().strip()

# Quantos laureados buscar. Use 10 para testar e None para rodar todos
LIMITE = None

# Pausa entre chamadas, para não passar do limite da API (erro 429)
PAUSA = 0.5

URL_AUTORES = "https://api.openalex.org/authors"
URL_ARTIGOS = "https://api.openalex.org/works"


def chamar_api(url, parametros):
    """Faz uma chamada à API e devolve o JSON (ou None se der erro)."""
    parametros["api_key"] = API_KEY
    # Tenta até 3 vezes, porque às vezes a API recusa por excesso de chamadas
    for tentativa in range(3):
        try:
            resposta = requests.get(url, params=parametros, timeout=30)
        except requests.exceptions.RequestException:
            # A conexão caiu no meio (falha de rede): espera e tenta de novo
            print("Conexão caiu. Esperando 10 segundos...")
            time.sleep(10)
            continue
        if resposta.status_code == 200:
            return resposta.json()
        if resposta.status_code in (401, 403):
            # Chave errada ou sem permissão: não adianta continuar
            raise SystemExit(f"Erro {resposta.status_code}: confira a chave em chave.txt")
        if resposta.status_code == 429:
            print("Erro 429 (muitas chamadas). Esperando 5 segundos...")
            time.sleep(5)
        else:
            print(f"Erro {resposta.status_code} em {url}")
            return None
    return None


# Lê a tabela de premiações
vencedores = pd.read_csv("nobel_vencedores.csv")

# Organizações não têm gênero, e não publicam artigos como autores
pessoas = vencedores[vencedores["genero"].notna()]

# Quem ganhou mais de um prêmio aparece duas vezes: fica só o primeiro prêmio
pessoas = pessoas.sort_values("ano_premio").drop_duplicates("id", keep="first")

if LIMITE is not None:
    pessoas = pessoas.head(LIMITE)

# Se uma execução anterior caiu no meio, continua de onde parou
resultados = []
if LIMITE is None and os.path.exists("openalex_autores.csv"):
    ja_feitos = pd.read_csv("openalex_autores.csv")
    # Quem ficou sem resultado pode ter falhado por erro 429: busca de novo
    ja_feitos = ja_feitos[ja_feitos["openalex_id"].notna()]
    resultados = ja_feitos.to_dict("records")
    pessoas = pessoas[~pessoas["id"].isin(ja_feitos["id"])]
    print(f"Continuando: {len(ja_feitos)} já coletados")

total = len(pessoas)

for numero, (_, linha) in enumerate(pessoas.iterrows(), start=1):
    nome = linha["nome"]
    ano_premio = int(linha["ano_premio"])

    # Busca o autor pelo nome. O primeiro resultado é o mais relevante
    dados = chamar_api(URL_AUTORES, {"search": nome, "per-page": 1})
    time.sleep(PAUSA)

    if dados is None or len(dados["results"]) == 0:
        # Sem resultado: guarda a linha com os campos vazios
        resultados.append({
            "id": linha["id"],
            "nome": nome,
            "ano_premio": ano_premio,
            "categoria": linha["categoria"],
            "openalex_id": None,
            "nome_openalex": None,
            "nome_igual": False,
            "citacoes_total": None,
            "artigos_total": None,
            "artigos_ate_premio": None,
        })
    else:
        autor = dados["results"][0]
        # O id vem como link (https://openalex.org/A123); fica só o final
        openalex_id = autor["id"].split("/")[-1]

        # Conta os artigos publicados até o ano do prêmio (inclusive)
        filtro = f"author.id:{openalex_id},publication_year:<{ano_premio + 1}"
        artigos = chamar_api(URL_ARTIGOS, {"filter": filtro, "per-page": 1})
        time.sleep(PAUSA)
        artigos_ate_premio = artigos["meta"]["count"] if artigos else None

        resultados.append({
            "id": linha["id"],
            "nome": nome,
            "ano_premio": ano_premio,
            "categoria": linha["categoria"],
            "openalex_id": openalex_id,
            "nome_openalex": autor["display_name"],
            # Compara sem diferenciar maiúsculas, para achar possíveis homônimos
            "nome_igual": nome.lower().strip() == autor["display_name"].lower().strip(),
            "citacoes_total": autor["cited_by_count"],
            "artigos_total": autor["works_count"],
            "artigos_ate_premio": artigos_ate_premio,
        })

    print(f"{numero}/{total} - {nome}")

    # Grava a cada 100 laureados, para não perder tudo se a execução cair
    if numero % 100 == 0:
        pd.DataFrame(resultados).to_csv("openalex_autores.csv", index=False, encoding="utf-8")
        print("(progresso salvo)")

tabela = pd.DataFrame(resultados)
tabela.to_csv("openalex_autores.csv", index=False, encoding="utf-8")
print(f"Pronto: {len(tabela)} laureados salvos em openalex_autores.csv")
