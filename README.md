# Análise de Desempenho Escolar dos Alunos

## Introdução

A identificação dos fatores que impactam o desempenho escolar dos alunos é fundamental para o desenvolvimento de políticas educacionais mais eficazes e para o apoio direcionado a estudantes em risco. Compreender como variáveis socioeconômicas, familiares e comportamentais influenciam as notas pode ajudar escolas, educadores e famílias a promoverem melhores resultados acadêmicos.

## Justificativa

O dataset utilizado neste projeto foi escolhido por conter informações detalhadas sobre o desempenho de estudantes do ensino médio em Portugal, incluindo notas finais, características familiares, hábitos de estudo, consumo de álcool, entre outros. Essa riqueza de dados permite uma análise abrangente dos múltiplos fatores que podem afetar o rendimento escolar, tornando-o ideal para o objetivo proposto. 

Apesar do recorte regional (Portugal), os insights obtidos não se limitam a esse contexto, pois muitas das variáveis sociais analisadas — como estrutura familiar, hábitos de estudo e fatores socioeconômicos — são comuns e relevantes em diferentes países e realidades. Assim, as conclusões podem ser consideradas globais e úteis para diversas comunidades escolares.

## Metodologia e Ferramentas Utilizadas

- **Linguagem:** Python
- **Principais bibliotecas:** pandas, streamlit, plotly, ucimlrepo
- **Processo ETL:**
    - Extração dos dados via `ucimlrepo`
    - Limpeza dos dados: remoção de inconsistências, padronização de valores e organização das colunas
    - Tradução dos nomes das colunas para português para facilitar a análise
    - Tratamento de valores categóricos e binários para maior clareza
- **Dashboard:** Construído com Streamlit para visualização interativa dos dados e geração de gráficos dinâmicos

## Visualizações Criadas e Interpretações

- **Gráfico de Barras:** Distribuição de variáveis categóricas como escola, sexo, tamanho da família, etc.
- **Histograma:** Distribuição de variáveis numéricas como idade, nota final e faltas.
- **Gráfico de Dispersão:** Relação entre pares de variáveis numéricas, como nota final vs. faltas.
- **Mapa de Calor (Heatmap):** Correlação entre variáveis numéricas e relação entre profissões dos pais e média da nota final.
- **Boxplot e Violino:** Comparação da nota final em função de variáveis como profissão dos pais, tamanho da família, escolaridade dos pais, consumo de álcool, entre outros.
- **Gráfico de Strip:** Distribuição da nota final conforme participação em atividades extracurriculares.
- **Pie Chart:** Distribuição do consumo de álcool por semana.
- **Density Heatmap:** Concentração de alunos por número de faltas e nota final, evitando interpretações enganosas em regiões de baixa amostragem.

Cada gráfico foi acompanhado de interpretações e insights, destacando padrões relevantes, como o impacto do consumo de álcool, da presença dos pais, do acesso à internet e de atividades extracurriculares no desempenho dos alunos.

## Conclusão

A análise permitiu identificar fatores que se correlacionam com o desempenho escolar, como o ambiente familiar, hábitos de estudo, consumo de álcool e frequência escolar. O dashboard interativo facilita a exploração desses fatores, permitindo que educadores e gestores visualizem rapidamente padrões e possíveis pontos de intervenção. O projeto reforça a importância de uma abordagem multidimensional para compreender e melhorar o rendimento dos estudantes.

---

> Projeto desenvolvido em Python, utilizando Streamlit e Plotly para visualização de dados. Para executar, consulte o arquivo `requirements.txt` e siga as instruções de execução no dashboard.
