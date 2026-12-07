# 🏅 Análise de dados sobre os laureados do Prêmio Nobel

Este projeto, desenvolvido na disciplina de Introdução à Ciência de Dados (UFPB), analisa os dados do Prêmio Nobel (1901–2026) para descobrir quais áreas do conhecimento são mais premiadas e como isso varia conforme a nacionalidade, o gênero e a idade dos laureados.

## 👥 Participantes

- Pedro Henrique Correia Virgulino Rangel
- Felipe de Oliveira Dias

---

## ❓ Pergunta central

*Quais áreas do conhecimento (categorias do Nobel) são mais premiadas, e como isso varia por nacionalidade, gênero e idade dos laureados?*

A partir dela, vamos comparar:

- Categorias com mais prêmios por país e continente de nascimento;
- Categorias com mais prêmios por gênero;
- Idade aproximada dos laureados na época da premiação, por categoria.

---

## 🎲 Conjunto de dados

Os dados vêm da **API do Nobelprize.org** (`https://api.nobelprize.org/2.1/laureates`), que reúne informações sobre todos os laureados e seus prêmios. Os dados foram baixados em JSON e transformados em tabelas CSV com Python e Pandas.

**Link dos dados:** [Pasta no Google Drive](https://drive.google.com/drive/folders/1Wp7mD3RE0-za_UKX_k-j_T5Kje8V8pJO)

| Arquivo | Fonte | Linhas | Descrição |
|---|---|---|---|
| `nobelPrizes.json` | API Nobelprize.org (`/laureates`) | 1.028 laureados | Dados brutos, com os prêmios aninhados dentro de cada laureado |
| `nobelPrizes_resumo.json` | API Nobelprize.org (`/nobelPrizes`) | 688 prêmios | Dados brutos por prêmio, com a lista de laureados de cada um |
| `laureados.csv` | Gerado no notebook `laureats.ipynb` | 1.028 laureados | Uma linha por laureado, sem os dados do prêmio |
| `premiacoes.csv` | Gerado no notebook `laureats.ipynb` | 1.036 premiações | Uma linha por premiação, com os dados do laureado e a idade aproximada |
| `nobel_vencedores.csv` | Gerado por `Atividade.py` | 1.036 premiações | Uma linha por premiação, só com as colunas usadas na análise |
| `openalex_autores.csv` | API do OpenAlex, via `coletar_openalex.py` | 1.000 laureados | Artigos e citações de cada laureado (pessoas), resultado bruto da busca |
| `openalex_para_conferir.csv` | Gerado por `validar_openalex.py` | 460 laureados | Casos suspeitos (sem resultado ou com nome diferente), com a marcação manual dos homônimos |
| `openalex_final.csv` | Gerado por `validar_openalex.py` | 1.000 laureados | Igual a `openalex_autores.csv`, mas sem os números dos homônimos |
| `base_analise.csv` | Gerado por `juntar_dados.py` | 1.036 premiações | `nobel_vencedores.csv` com as colunas do OpenAlex |

> Um laureado pode ter mais de um prêmio, por isso há mais premiações (1.036) do que laureados (1.028).

---

## 📡 Processo de coleta

1. Baixar a lista de laureados em JSON (`nobelPrizes.json`) abrindo a URL da API do Nobelprize.org no navegador e salvando o arquivo manualmente, porque a chamada pelo Python retornou erro 403 Forbidden.
2. Baixar também pelo navegador a lista de prêmios (`nobelPrizes_resumo.json`).
3. Ler o JSON com **Python** e **Pandas** e achatar a estrutura com `pd.json_normalize`.
4. Selecionar as colunas relevantes e renomeá-las para português.
5. Usar o nome da organização quando o laureado não é uma pessoa e criar a coluna `tipo` (`Pessoa` ou `Organização`).
6. Separar cada prêmio de um laureado em uma linha própria (`explode`).
7. Converter anos e datas para os tipos corretos e calcular a idade aproximada (`ano_premio - ano_nascimento`), deixando vazio para organizações.
8. Salvar os resultados em CSV (`laureados.csv`, `premiacoes.csv` e `nobel_vencedores.csv`).

### Influência acadêmica (OpenAlex)

9. Para cada laureado pessoa (organizações ficam de fora), usando só o primeiro prêmio de quem ganhou mais de um, buscar o nome na API do [OpenAlex](https://openalex.org/) (`/authors?search=`) e ficar com o primeiro resultado, que é o autor mais relevante segundo a API (`coletar_openalex.py`).
10. Guardar o total de citações e de artigos do autor e contar os artigos publicados até o ano do prêmio, inclusive (`/works` com filtro por autor e ano).
11. Conferir à mão os casos suspeitos: 95 laureados sem resultado e 365 com nome diferente do OpenAlex (`validar_openalex.py` gera a lista `openalex_para_conferir.csv`). A maioria era a pessoa certa com o nome escrito de outro jeito (iniciais, acentos, hífen); 47 eram homônimos (outra pessoa) e foram marcados com `x`.
12. Gerar `openalex_final.csv`, com citações e artigos vazios para os homônimos (as linhas são mantidas).
13. Juntar com `nobel_vencedores.csv` pelo `id`, sem perder nenhuma premiação (`juntar_dados.py` → `base_analise.csv`).

---

## 📋 Dicionário de dados

### `nobel_vencedores.csv`

Gerado por `Atividade.py`. Uma linha por premiação (1.036 linhas).

| Coluna | Descrição | Exemplo |
|---|---|---|
| `id` | Identificador do laureado na API | 745 |
| `genero` | Gênero do laureado (vazio para organizações) | male |
| `data_nascimento` | Data de nascimento | 1943-11-07 |
| `ano_nascimento` | Ano de nascimento | 1943 |
| `pais_nascimento` | País de nascimento na época | USA |
| `pais_nascimento_atual` | País atual do local de nascimento | USA |
| `continente_nascimento` | Continente de nascimento | North America |
| `ano_premio` | Ano em que o prêmio foi concedido | 2001 |
| `categoria` | Categoria do prêmio | Economic Sciences |
| `motivacao` | Motivo da premiação (em inglês) | for their analyses of markets with asymmetric information |
| `parcela_premio` | Fração do prêmio recebida (1, 1/2, 1/3 ou 1/4) | 1/3 |
| `status_premio` | Situação do prêmio (`received`, `declined` ou `restricted`) | received |
| `nome` | Nome da pessoa ou da organização | A. Michael Spence |
| `afiliacao` | Primeira instituição de afiliação do laureado | Stanford University |
| `pais_afiliacao` | País da afiliação | USA |

> Valores vazios: 31 premiações são de organizações (sem gênero nem data de nascimento) e 270 não têm afiliação registrada.

### `laureados.csv`

Uma linha por laureado (1.028 linhas).

| Coluna | Descrição | Exemplo |
|---|---|---|
| `id` | Identificador do laureado na API | 102 |
| `nome` | Nome da pessoa ou da organização | Aage Niels Bohr |
| `genero` | Gênero do laureado (vazio para organizações) | male |
| `nascimento` | Data de nascimento | 1922-06-19 |
| `ano_nascimento` | Ano de nascimento | 1922 |
| `cidade` | Cidade de nascimento | Copenhagen |
| `pais_nascimento` | País de nascimento na época | Denmark |
| `pais_atual` | País atual do local de nascimento | Denmark |
| `continente` | Continente de nascimento | Europe |
| `falecimento` | Data de falecimento | 2009-09-08 |
| `fundacao` | Data de fundação (só organizações) | |
| `pais_organizacao` | País atual da organização (só organizações) | |
| `wikidata_id` | Identificador no Wikidata | Q103854 |
| `wikipedia` | Link da página na Wikipedia | https://en.wikipedia.org/wiki/Aage_Bohr |
| `tipo` | `Pessoa` ou `Organização` | Pessoa |

### `premiacoes.csv`

Uma linha por premiação (1.036 linhas). Tem todas as colunas de `laureados.csv` e mais as de abaixo.

| Coluna | Descrição | Exemplo |
|---|---|---|
| `ano_premio` | Ano em que o prêmio foi concedido | 1975 |
| `categoria` | Categoria do prêmio | Physics |
| `motivacao` | Motivo da premiação (em inglês) | for the discovery of the connection between collective motion and particle motion in atomic nuclei... |
| `parcela_premio` | Fração do prêmio recebida | 1/3 |
| `idadde_aproximada` | Idade aproximada na premiação (`ano_premio - ano_nascimento`), vazia para organizações | 53 |
| `idade_aproximada` | Mesma ideia, mas totalmente vazia (veja a nota abaixo) | |

> **Atenção:** o nome da coluna de idade foi escrito errado (`idadde_aproximada`) e a coluna com o nome certo (`idade_aproximada`) ficou vazia. Use `idadde_aproximada` até a correção.

### `openalex_autores.csv` e `openalex_final.csv`

Gerados por `coletar_openalex.py` e `validar_openalex.py`. Uma linha por laureado pessoa (1.000 linhas), com o primeiro prêmio de cada um. Os dois arquivos têm as mesmas colunas; em `openalex_final.csv`, `citacoes_total`, `artigos_total` e `artigos_ate_premio` ficam vazios para os 47 homônimos.

| Coluna | Descrição | Exemplo |
|---|---|---|
| `id` | Identificador do laureado na API do Nobel | 1038 |
| `nome` | Nome do laureado no Nobel | Geoffrey Hinton |
| `ano_premio` | Ano do (primeiro) prêmio | 2024 |
| `categoria` | Categoria do prêmio | Physics |
| `openalex_id` | Identificador do autor no OpenAlex (vazio se não foi encontrado) | A5108093963 |
| `nome_openalex` | Nome do autor encontrado no OpenAlex | Geoffrey E. Hinton |
| `nome_igual` | `True` se `nome` e `nome_openalex` são iguais (sem diferenciar maiúsculas) | False |
| `citacoes_total` | Total de citações do autor hoje | 694918 |
| `artigos_total` | Total de trabalhos publicados do autor | 516 |
| `artigos_ate_premio` | Trabalhos publicados até o ano do prêmio, inclusive | 395 |

`openalex_para_conferir.csv` tem `id`, `nome`, `nome_openalex`, `categoria`, `ano_premio`, `citacoes_total` e `errado` (`x` quando o autor encontrado é outra pessoa).

### `base_analise.csv`

Gerado por `juntar_dados.py`. Uma linha por premiação (1.036 linhas): todas as colunas de `nobel_vencedores.csv` e mais `openalex_id`, `nome_openalex`, `nome_igual`, `citacoes_total`, `artigos_total` e `artigos_ate_premio` (veja acima). Quem ganhou dois prêmios tem os mesmos dados do OpenAlex nas duas linhas.

### `nobelPrizes.json` e `nobelPrizes_resumo.json`

Arquivos brutos da API, sem tratamento.

- `nobelPrizes.json`: lista `laureates`, em que cada laureado traz seus dados pessoais, afiliações e a lista `nobelPrizes`.
- `nobelPrizes_resumo.json`: lista `nobelPrizes`, em que cada prêmio traz `awardYear`, `category`, `categoryFullName`, `dateAwarded`, `prizeAmount`, `prizeAmountAdjusted` e a lista de `laureates`.

---

## 📁 Estrutura do projeto

```
Nobel/
├── Atividade.py                # gera nobel_vencedores.csv a partir de nobelPrizes.json
├── laureats.ipynb              # coleta na API e gera laureados.csv e premiacoes.csv
├── coletar_openalex.py         # busca artigos e citações no OpenAlex → openalex_autores.csv
├── validar_openalex.py         # lista casos para conferir e gera openalex_final.csv
├── juntar_dados.py             # junta Nobel + OpenAlex → base_analise.csv
├── analise.ipynb               # análise e gráficos (responde à pergunta central)
├── relatorio-final.ipynb       # relatório final do projeto, com as 7 perguntas
├── nobelPrizes.json            # dados brutos dos laureados
├── nobelPrizes_resumo.json     # dados brutos dos prêmios
├── laureados.csv               # tabela de laureados
├── premiacoes.csv              # tabela de premiações
├── nobel_vencedores.csv        # tabela final enxuta
├── openalex_autores.csv        # resultado bruto do OpenAlex
├── openalex_para_conferir.csv  # conferência manual dos homônimos
├── openalex_final.csv          # dados do OpenAlex já conferidos
├── base_analise.csv            # base usada na análise
├── requirements.txt            # dependências do Python
└── README.md
```

`chave.txt` (a chave da API do OpenAlex) fica só no computador de cada um: está no `.gitignore` e não vai para o GitHub.

## ▶️ Como executar

1. Clone o repositório:

   ```bash
   git clone https://github.com/CorreiaPedro208/Nobel.git
   cd Nobel
   ```

2. Crie e ative um ambiente virtual e instale as dependências:

   ```bash
   python -m venv .venv
   .venv\Scripts\Activate.ps1   # Windows (PowerShell)
   source .venv/bin/activate    # Linux/Mac
   pip install -r requirements.txt
   ```

3. Gere o `nobel_vencedores.csv`:

   ```bash
   python Atividade.py
   ```

4. Para refazer a coleta na API e gerar `laureados.csv` e `premiacoes.csv`, abra e execute o notebook `laureats.ipynb`.

5. Crie uma chave gratuita em https://openalex.org/settings/api e salve só a chave em um arquivo `chave.txt` na pasta do projeto. Depois colete os dados do OpenAlex (leva cerca de 20 minutos; se cair no meio, rode de novo que ele continua de onde parou):

   ```bash
   python coletar_openalex.py
   ```

6. Gere a lista de conferência e a tabela final. Na primeira vez, abra `openalex_para_conferir.csv`, marque com `x` na coluna `errado` os homônimos e rode de novo:

   ```bash
   python validar_openalex.py
   ```

7. Junte as tabelas:

   ```bash
   python juntar_dados.py
   ```

8. Abra e execute o notebook `analise.ipynb`.

9. Abra e execute o notebook `relatorio-final.ipynb`, o relatório final do projeto. Nas perguntas 5 e 7 ele usa `openalex_final.csv`, com os 858 perfis do OpenAlex que sobraram depois da conferência dos homônimos.

Ordem completa: `Atividade.py` → `coletar_openalex.py` → `validar_openalex.py` → `juntar_dados.py` → `analise.ipynb` → `relatorio-final.ipynb`.

---

## 📊 Resultados principais

- **Categorias:** Medicina (235 premiações), Física (231) e Química (202) são as mais premiadas, em parte porque nas ciências o prêmio é dividido entre até três pessoas. Economia tem menos (101) porque só existe desde 1969; por ano com prêmio, fica parecida com as outras ciências.
- **Nacionalidade:** os EUA têm 302 premiações (cerca de 29%), e Europa e América do Norte somam mais de 80%. Os EUA dominam Economia e as ciências, a Europa lidera Literatura e as premiações da África estão principalmente na Paz.
- **Gênero:** só 7% das premiações a pessoas foram para mulheres, com mais na Paz (18,6%) e na Literatura (15,4%) e menos na Física (2,2%). A proporção vem crescendo e chega a 19,5% nos anos 2020.
- **Idade:** a idade mediana no prêmio é 61 anos. Física tem os laureados mais jovens (56) e Economia e Literatura os mais velhos (67). A idade média subiu de cerca de 55 anos no começo do século XX para quase 70 hoje.
- **Influência acadêmica:** entre as ciências, Economia tem a maior mediana de citações e Química a maior produção até o prêmio. Quem recebe o prêmio mais velho publicou mais (correlação 0,32), mas isso se mistura com a época, então não dá para dizer que a idade, sozinha, explica a produção.

---

## ⚠️ Limitações

- `citacoes_total` e `artigos_total` são os números **de hoje**, não de antes do prêmio. Quem ganhou há mais tempo teve mais tempo para ser citado, e o próprio prêmio atrai citações.
- Laureados antigos têm poucos dados no OpenAlex: entre os premiados até 1949, 28% ficaram sem dados (contra 8% desde 2000).
- Literatura e Paz têm pouca produção acadêmica por natureza (escritores e ativistas não publicam artigos científicos), por isso não são comparadas diretamente com as categorias de ciências.
- A busca no OpenAlex foi pelo nome. Os 47 homônimos encontrados na conferência manual ficaram sem dados, mas algum erro pode ter passado.
- `artigos_ate_premio` foi contado até o primeiro prêmio; por isso a análise do OpenAlex usa uma linha por laureado.
- A idade no prêmio é aproximada (`ano_premio - ano_nascimento`), sem considerar o mês de nascimento.

---

## 🔗 Fonte dos dados

[Nobel Prize API](https://www.nobelprize.org/about/developer-zone-2/), do Nobelprize.org. Os termos de uso estão em [nobelprize.org](https://www.nobelprize.org/about/terms-of-use-for-api-nobelprize-org-and-data-nobelprize-org/).

[OpenAlex](https://openalex.org/), base aberta de publicações científicas, usada para artigos e citações dos laureados.
