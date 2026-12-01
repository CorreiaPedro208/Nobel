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

### `nobelPrizes.json` e `nobelPrizes_resumo.json`

Arquivos brutos da API, sem tratamento.

- `nobelPrizes.json`: lista `laureates`, em que cada laureado traz seus dados pessoais, afiliações e a lista `nobelPrizes`.
- `nobelPrizes_resumo.json`: lista `nobelPrizes`, em que cada prêmio traz `awardYear`, `category`, `categoryFullName`, `dateAwarded`, `prizeAmount`, `prizeAmountAdjusted` e a lista de `laureates`.

---

## 📁 Estrutura do projeto

```
Nobel/
├── Atividade.py              # gera nobel_vencedores.csv a partir de nobelPrizes.json
├── laureats.ipynb            # coleta na API e gera laureados.csv e premiacoes.csv
├── nobelPrizes.json          # dados brutos dos laureados
├── nobelPrizes_resumo.json   # dados brutos dos prêmios
├── laureados.csv             # tabela de laureados
├── premiacoes.csv            # tabela de premiações
├── nobel_vencedores.csv      # tabela final enxuta
├── requirements.txt          # dependências do Python
└── README.md
```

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

---

## 🔗 Fonte dos dados

[Nobel Prize API](https://www.nobelprize.org/about/developer-zone-2/), do Nobelprize.org. Os termos de uso estão em [nobelprize.org](https://www.nobelprize.org/about/terms-of-use-for-api-nobelprize-org-and-data-nobelprize-org/).
