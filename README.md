# 🗽 NY Vehicle Collisions & Crashes — Data Analysis

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/vMigliorini/NY-vehicle-collisions-crashes-data-analisys/blob/main/ProjetoColisoesNY.ipynb)
![PySpark](https://img.shields.io/badge/PySpark-E25A1C?logo=apachespark&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Status](https://img.shields.io/badge/status-em%20andamento-yellow)

Análise exploratória dos acidentes de trânsito em Nova York entre **2012 e 2026**, feita com **PySpark**, cobrindo qualidade e engenharia de dados, 8 perguntas analíticas e um fechamento que cruza os achados do dataset com relatórios oficiais e pesquisas acadêmicas (Vision Zero, câmeras de velocidade, congestion pricing e o efeito do tamanho dos veículos na letalidade de atropelamentos).

## 📑 Sumário

- [Sobre o dataset](#-sobre-o-dataset)
- [Pipeline do notebook](#-pipeline-do-notebook)
- [Limpeza de dados](#-limpeza-de-dados)
- [Principais achados](#-principais-achados)
- [Como rodar](#️-como-rodar)
- [Próximos passos](#-próximos-passos)
- [Referências](#-referências)
- [Autor](#-autor)

## 📊 Sobre o dataset

- **Fonte:** [NYC Open Data — Motor Vehicle Collisions, Crashes](https://data.cityofnewyork.us/Public-Safety/Motor-Vehicle-Collisions-Crashes/h9gi-nx95/about_data)
- **Período:** 2012 até os dias atuais (dataset vivo, atualizado continuamente pela cidade)
- **Volume:** mais de 2 milhões de acidentes registrados
- **Colunas:** data/hora, localização (bairro, CEP, lat/long), número de feridos e mortos por categoria (pedestre, ciclista, motorista), até 5 fatores contribuintes e até 5 tipos de veículo por acidente
- **Download:** feito via API Socrata (`$limit`/`$offset`), paginado, com retomada automática caso a execução seja interrompida no meio do download

## 🧱 Pipeline do notebook

O notebook é organizado em 7 etapas:

| # | Etapa | O que faz |
|---|---|---|
| 1 | **Setup** | Sobe uma `SparkSession` local e instala dependências |
| 2 | **Dados** | Baixa o CSV completo via API, com paginação e retomada |
| 3 | **Qualidade de Dados** | Mede completude, unicidade, validade, consistência lógica e representatividade — sempre comparando o CSV cru com a versão tratada |
| 4 | **Engenharia de Dados** | Limpeza (ver abaixo), conversão para Parquet particionado por ano, benchmark Parquet × CSV |
| 5 | **Análises** | 8 perguntas de negócio, cada uma com gráfico(s) e conclusão em texto |
| 6 | **Conclusões** | Síntese geral, cruzando os achados com relatórios públicos e limitações do dataset |
| 7 | **Referências** | Fontes oficiais e acadêmicas usadas para embasar as conclusões |

### As 8 perguntas respondidas na seção de Análises

1. Como acidentes e feridos evoluíram por ano, e qual foi o efeito de 2020?
2. Como evoluem os acidentes com ciclistas e pedestres?
3. Quais distritos têm mais feridos e quais têm mais mortos por acidente?
4. Em que dia da semana e hora há mais acidentes, e quais são os mais letais?
5. Quais fatores contribuintes são mais comuns e quais levam a mais mortes?
6. Quais tipos de veículo estão associados à maior letalidade?
7. Quais as ruas e cruzamentos mais perigosos para ciclistas/pedestres e em geral?
8. Heatmap geográfico de acidentes, feridos e mortos em NYC

## 🧹 Limpeza de dados

Todo o tratamento vive em [`limpeza_dados.py`](./limpeza_dados.py) e roda 100% com funções nativas do Spark (sem UDF, então escala bem em datasets grandes):

- **Normalização de tipo de veículo:** mais de 80 categorias canônicas (`sedan`, `pick-up truck`, `e-scooter`, `bicycle`, `ambulance`, etc.) agrupando centenas de grafias diferentes encontradas no dataset bruto (`"pk"`, `"p/u"`, `"pick up tr"`, `"pickup"` → todas viram `pick-up truck`)
- **Correção de typos oficiais do dataset**, como `"Illnes"` → `"Illness"`
- **Validação geográfica:** coordenadas restritas ao retângulo de NYC; CEP restrito às faixas reais da cidade; latitude, longitude e `location` são invalidados em conjunto para manter consistência
- **Princípio de tratamento:** valor inválido vira `null`, a linha não é descartada — só o campo problemático é perdido, preservando o restante do registro para outras análises

## 🔍 Principais achados

- O **volume** de acidentes caiu desde 2020, mas a **letalidade por acidente** subiu e se manteve em patamar mais alto — padrão também observado nos EUA como um todo durante e após a pandemia.
- **Câmeras de velocidade 24h (desde 2022)** e a **zona de pedágio (desde 2025)** parecem estar revertendo essa tendência, com ganhos de segurança já documentados por NYC DOT e por estudos independentes.
- **Manhattan** é consistentemente o distrito mais seguro por acidente; **Queens e Staten Island**, apesar de menos acidentes em volume, têm maior letalidade por ocorrência.
- Acidentes de madrugada (3h–4h) são bem mais letais que os do resto do dia, mesmo sendo menos frequentes.
- O tipo de veículo importa: o padrão de letalidade observado é consistente com a literatura internacional sobre veículos maiores/mais altos (SUVs, picapes) serem mais letais para pedestres.
- O heatmap geográfico tende a refletir densidade populacional/tráfego, não necessariamente risco por viagem — uma leitura importante para não confundir "mais acidentes" com "mais perigoso".

*(lista completa de achados, gráficos e a discussão de cada um estão na seção 5 e 6 do notebook)*

## ▶️ Como rodar

1. Abra o notebook no Colab pelo badge no topo deste README.
2. Configure dois secrets em **Colab → Secrets** (ícone de chave):
   - `APP_TOKEN` — token de app do [NYC Open Data](https://data.cityofnewyork.us/profile/edit/developer_settings), usado no download incremental do dataset
   - `CARTO_API_KEY`, `CARTO_TILE_URL`, `CARTO_ATTR` — gerados em [carto.com/basemaps](https://carto.com/basemaps/apikey/), usados só no heatmap (seção 5.8)
3. Rode as células em ordem. O download completo do dataset (2M+ linhas) pode levar alguns minutos; ele retoma sozinho se a execução cair no meio.

## 🔭 Próximos passos

- Analisar como as estações do ano afetam o padrão de acidentes (sazonalidade mensal)
- Revisar a regra de detecção de outliers (hoje usa 3 desvios-padrão, pouco adequado para uma distribuição tão assimétrica)
- Normalizar comparações entre anos/bairros por volume de tráfego (veículos-milha rodados), não só por contagem bruta

## 📚 Referências

Lista completa, organizada por tema, na seção 7 do notebook. Destaques:

- [NYC Open Data — Motor Vehicle Collisions, Crashes](https://data.cityofnewyork.us/Public-Safety/Motor-Vehicle-Collisions-Crashes/h9gi-nx95/about_data)
- [NYC Vision Zero](https://www.nyc.gov/site/visionzero/index.page)
- [NYC DOT — resultados do 1º ano de câmeras 24/7](https://www.nyc.gov/html/dot/html/pr2023/speed-cameras-first-year.shtml)
- [Columbia Mailman School of Public Health — resultados de segurança viária da zona de pedágio](https://www.publichealth.columbia.edu/news/congestion-relief-zone-results-after-year-one-suggest-notable-road-safety-benefits)
- [IIHS — SUVs são mais letais para pedestres do que carros de passeio](https://www.iihs.org/news/detail/new-study-suggests-todays-suvs-are-more-lethal-to-pedestrians-than-cars)
- [AAA Foundation for Traffic Safety — impacto da pandemia na segurança viária (2020–2022)](https://info.oregon.aaa.com/wp-content/uploads/2024/08/FTS-Research-Brief_COVID-Traffic-Safety.pdf)

## 👤 Autor

**Vicente Migliorini**
