# Clima Costeiro — Espírito Santo (Estação INMET A622)

Pipeline reproduzível em Python para limpeza, análise estatística e visualização direcional de dados meteorológicos horários do INMET, com foco exploratório em potencial eólico e contexto costeiro/offshore em **Presidente Kennedy (ES)**.

## Principais resultados (2025)

* **Frequência acima de 4,0 m/s:** **35,0%** das horas válidas do ano.
* **Direção predominante:** **Nordeste (NE, ~45°)**, concentrando **19,8%** dos registros válidos.
* **Distribuição de velocidade:** assimétrica à direita, com concentração principal em torno de 2 m/s e cauda estendendo-se até ~12–14 m/s.

## Visualizações geradas

| Série mensal | Histograma de velocidade | Rosa dos ventos |
| :---: | :---: | :---: |
| ![Vento mensal](vento_mensal.png) | ![Histograma do vento](vento_histograma.png) | ![Rosa dos ventos](rosa_dos_ventos.png) |

## Estrutura do repositório

```text
clima-costeiro-es/
├── 01_limpeza.py          # Saneamento e padronização da série horária do INMET
├── 02_analise.py          # Estatísticas mensais, limiar de 4,0 m/s e gráficos de velocidade
├── 03_rosa_dos_ventos.py  # Distribuição direcional em 16 setores por faixa de velocidade
├── requirements.txt       # Dependências do ambiente
├── .gitignore             # Exclusão de ambiente virtual, cache e arquivos de dados
└── README.md
