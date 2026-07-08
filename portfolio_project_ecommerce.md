# Projeto: Ecommerce — Contexto Interno

Documento de contexto técnico/de negócio deste projeto. Complementa o [portfolio_master.md](../portfolio_master.md) do portfólio geral. Este arquivo não é o README público — é o registro de decisões, estado e próximos passos usado para dar continuidade ao trabalho entre sessões.

## Contexto de negócio

Simulação de análise para um marketplace de ecommerce (baseado no Olist, marketplace brasileiro real). O objetivo é atuar como analista de dados apoiando decisões em três frentes:

1. **Vendas e performance comercial** — quais categorias, regiões e sazonalidades geram mais receita; ticket médio; tendências.
2. **Logística e operações** — tempo de entrega real vs. estimado, atrasos por região/transportadora, impacto do atraso na satisfação.
3. **Experiência e retenção do cliente** — satisfação (reviews), risco de churn, valor do cliente ao longo do tempo (CLV).

## Dataset

**Olist Brazilian E-Commerce Public Dataset** (Kaggle: `olistbr/brazilian-ecommerce`).
- ~100k pedidos entre 2016-2018, marketplace real brasileiro.
- 9 tabelas relacionais: `orders`, `order_items`, `order_payments`, `order_reviews`, `customers`, `sellers`, `products`, `product_category_name_translation`, `geolocation`.
- Licença permite uso educacional/portfólio.
- Download: via Kaggle (`kaggle datasets download -d olistbr/brazilian-ecommerce`) — requer conta/API key do Kaggle. Os arquivos brutos (CSV) não são versionados no git (ver `.gitignore`); apenas amostras pequenas e os scripts de download/tratamento.

## Escopo técnico

- **Python**: tratamento e limpeza dos dados relacionais, EDA (análise exploratória), engenharia de features.
- **Machine Learning**: candidatos a modelo — previsão de atraso na entrega (classificação) e/ou previsão de satisfação do cliente / risco de review negativo, e/ou segmentação de clientes (RFM + clustering) com estimativa de CLV.
- **Dashboard BI**: painel executivo com KPIs de vendas, logística e satisfação (ferramenta a definir: Power BI, Tableau Public ou Streamlit — decisão pendente, ver "Decisões em aberto").

## Estrutura de pastas

```
portfolio-ecommerce/
├── data/
│   ├── raw/          # CSVs originais do Olist (não versionado)
│   └── processed/    # dados tratados/agregados (versionado se pequeno)
├── notebooks/         # EDA e prototipagem
├── src/                # scripts de ETL, features e modelagem
├── dashboard/          # artefatos do dashboard de BI
├── reports/figures/    # gráficos exportados para o README/relatório
├── README.md            # apresentação pública do projeto
└── portfolio_project_ecommerce.md  # este arquivo
```

## Estado atual

- [x] Estrutura de pastas e repositório GitHub criados.
- [x] Download e ingestão do dataset bruto (via mirror público no GitHub, ver nota abaixo — sem necessidade de conta Kaggle).
- [x] Ambiente Python configurado (`.venv` local + `requirements.txt`).
- [x] Limpeza e modelagem relacional (EDA inicial) — `notebooks/01_eda.ipynb`.
- [ ] Definição final do(s) modelo(s) de ML a construir.
- [ ] Definição da ferramenta de dashboard.
- [ ] Construção do dashboard.
- [ ] Relatório final / README com principais insights e visuais.

### Nota sobre a fonte dos dados

O usuário optou por não criar conta/token da API do Kaggle. Os 9 CSVs originais do Olist foram obtidos de um mirror público no GitHub (`Ganesh7699/Brazilian-E-Commerce-OList`), cujo conteúdo foi validado batendo exatamente os tamanhos de arquivo do dataset oficial do Kaggle antes do uso. Licença original do dataset (Olist, CC BY-NC-SA 4.0) permite esse uso não comercial/educacional. Os arquivos brutos ficam em `data/raw/` (não versionados, ver `.gitignore`) — para reproduzir, baixar os CSVs e colocá-los nessa pasta.

### Principais achados da EDA inicial (`notebooks/01_eda.ipynb`)

- Base tratada: 96.478 pedidos com status `delivered` (de 99.441 totais), 25 colunas após merges (orders + customers + items + payments + products + reviews).
- Qualidade dos dados: nulos residuais baixos (~2-3%) em datas de entrega/postagem; resto das colunas-chave completas.
- **Logística**: apenas 6,8% dos pedidos entregues chegam com atraso frente ao prazo estimado. Prazo estimado médio é de ~23,4 dias, mas a entrega real leva em média ~12 dias — a Olist historicamente superestima bastante o prazo (boa folga, poucos atrasos).
- **Satisfação vs. atraso**: nota média de avaliação cai de **4,29** (pedidos no prazo) para **2,27** (pedidos atrasados) — o atraso é o fator isolado com maior impacto visível na satisfação, forte candidato a variável-alvo/preditora para o modelo de ML.
- Gráficos gerados em `reports/figures/`: receita mensal, top 15 categorias por receita, distribuição do atraso na entrega, satisfação vs. atraso.

## Decisões em aberto

- Ferramenta de dashboard: Power BI/Tableau (arquivo binário, precisa de screenshots/export para aparecer no GitHub) vs. Streamlit (roda em Python, pode ser hospedado e ficar interativo direto do repo). A decidir no início da fase de dashboard.
- Qual(is) modelo(s) de ML priorizar — a decidir após a EDA, com base em quais variáveis mostrarem sinal mais forte.

## Log de decisões

- **2026-07-08**: Projeto iniciado. Dataset definido como Olist Brazilian E-Commerce. Escopo definido como Python + ML + Dashboard BI.
- **2026-07-08**: Usuário optou por não usar a API do Kaggle (sem conta). Dados baixados de mirror público no GitHub (ver nota acima). EDA inicial executada com sucesso; achado forte de atraso na entrega vs. satisfação do cliente aponta para esse ser um bom primeiro alvo de modelagem preditiva.
