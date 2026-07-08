# 🛒 Portfolio Project: Ecommerce

Análise de dados de um marketplace de ecommerce (dataset [Olist Brazilian E-Commerce](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)), cobrindo vendas, logística e experiência do cliente — do tratamento de dados em Python até um dashboard de BI e modelos de Machine Learning.

> Projeto em construção. Este README será atualizado com os principais achados, visuais do dashboard e resultados dos modelos à medida que o projeto avança.

## Principais achados (EDA inicial)

- Base tratada: **96.478 pedidos entregues**, cruzando pedidos, clientes, itens, pagamentos, produtos e avaliações.
- Apenas **6,8% dos pedidos** chegam com atraso frente ao prazo estimado — a Olist tende a superestimar o prazo de entrega (~23 dias estimados vs. ~12 dias reais em média).
- A nota média de avaliação despenca de **4,29 para 2,27** em pedidos atrasados — o atraso na entrega é o fator com maior impacto visível na satisfação do cliente, e um forte candidato a variável-alvo para modelagem preditiva.

| Receita mensal | Top categorias por receita |
|---|---|
| ![Receita mensal](reports/figures/monthly_revenue.png) | ![Top categorias](reports/figures/top_categories.png) |

| Distribuição do atraso na entrega | Satisfação vs. atraso |
|---|---|
| ![Atraso na entrega](reports/figures/delay_distribution.png) | ![Satisfação vs atraso](reports/figures/review_vs_delay.png) |

Análise completa em [`notebooks/01_eda.ipynb`](notebooks/01_eda.ipynb).

## Perguntas de negócio

- Quais categorias, regiões e períodos concentram mais receita?
- Como o tempo de entrega (real vs. estimado) varia por região/transportadora e como isso afeta a satisfação do cliente?
- É possível prever atraso na entrega ou risco de avaliação negativa antes que aconteça?
- Como segmentar clientes por valor e comportamento (RFM / CLV)?

## Dataset

[Olist Brazilian E-Commerce Public Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) — ~100 mil pedidos reais de um marketplace brasileiro (2016-2018), com dados de pedidos, pagamentos, avaliações, produtos, vendedores e geolocalização.

## Stack

- **Python** (pandas, numpy) — tratamento e análise exploratória
- **Machine Learning** (scikit-learn) — modelos preditivos/segmentação
- **Dashboard de BI** — painel executivo de KPIs (ferramenta a definir)

## Estrutura do repositório

```
data/          # dados brutos e tratados
notebooks/     # análise exploratória
src/           # scripts de ETL, features e modelos
dashboard/     # artefatos do dashboard de BI
reports/       # gráficos e relatório final
```

## Como reproduzir

```
python -m venv .venv
.venv/Scripts/activate  # Windows
pip install -r requirements.txt
```

Baixe os 9 CSVs do [dataset Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) e coloque em `data/raw/` (não versionados neste repositório). Depois é só rodar `notebooks/01_eda.ipynb`.

## Status

🚧 EDA inicial concluída — próximos passos: modelagem preditiva (ML) e dashboard de BI. Ver [portfolio_project_ecommerce.md](portfolio_project_ecommerce.md) para o detalhamento do progresso.

---
Parte do [portfólio de análise de dados de Rodrigo Ary](https://github.com/rodary-code/rodary-code).
