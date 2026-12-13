# scrap-car-analise

Análise Exploratória de Dados (AED) sobre anúncios de veículos coletados do portal OLX Brasil pelo projeto `scrap-car-back`. Gera um relatório HTML interativo com estatísticas descritivas, boxplots e matrizes de correlação.

## Stack

- Python 3.14
- Pandas
- Plotly
- Scikit-learn (LabelEncoder)
- SQLAlchemy

## Modelos pré-treinados

Os arquivos `.pkl` não são versionados por excederem 100 MB. Baixe-os do Google Drive e coloque-os na pasta `modelos/` do `scrap-car-back`:

| Arquivo | Descrição | Link |
|---------|-----------|------|
| `gb_modelo.pkl` | Modelo Geral (~396 MB) | [Download](https://drive.google.com/file/d/13tVjhvj8C2CEPrSceNQ4uyWR3fkKr5Ds/view?usp=sharing) |
| `gb_modelo_popular.pkl` | Modelo Popular (~371 MB) | [Download](https://drive.google.com/file/d/1m6zCZdHB_ubcb7D6hcqa7lTZ629ENqCf/view?usp=sharing) |
| `gb_encoder.pkl` | Encoder Modelo Geral | [Download](https://drive.google.com/file/d/1czEk5h6x3vvngOWAFgZucg2lydqItvxL/view?usp=sharing) |
| `gb_encoder_popular.pkl` | Encoder Modelo Popular | [Download](https://drive.google.com/file/d/1XUDdjH8lUw7RyY-zzJhWs7bTJVMexsAE/view?usp=sharing) |

## Pré-requisitos

- Python 3.14 instalado
- Banco PostgreSQL do `scrap-car-back` rodando em `localhost:7777`
- Dependências instaladas:

```bash
pip install -r requirements.txt
```

## Executando

```bash
py -3.14 gerar_relatorio.py
```

Gera o arquivo `relatorio.html` e abre automaticamente no navegador.

## Estrutura

```
scrap-car-analise/
├── gerar_relatorio.py      ← ponto de entrada: monta e abre o relatório
├── database.py             ← conecta ao PostgreSQL e carrega os dados
├── descritiva.py           ← estatísticas descritivas (df.describe)
├── graficos.py             ← boxplots de preço/km e matrizes de correlação
├── graficos_categoricos.py ← boxplots por marca, modelo e demais categorias
└── builder.py              ← monta os cards HTML e o template da página
```

## Análises geradas

- **Estatísticas descritivas** — média, mediana, desvio padrão, percentis
- **Boxplot de preços brutos** — distribuição completa, sem remover outliers

> Antes de qualquer análise, `database.py` descarta valores impossíveis (erros de coleta): preço abaixo de R$ 1.000 e quilometragem a partir de 999.999 km. Os limites ficam em `PRECO_MINIMO` e `KM_PLACEHOLDER_MIN`.
- **Boxplot por marca** — todas as marcas, ordenadas pela mediana
- **Boxplot por modelo** — distribuição por modelo para 8 marcas selecionadas
- **Boxplot por combustível, câmbio, tipo de veículo e direção**
- **Boxplot de quilometragem** — bruta e sem outliers (IQR)
- **Matrizes de correlação** — dados brutos, quilometragem sem outliers e método misto (Pearson + Eta + Cramér's V)
