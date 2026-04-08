import streamlit as st
import pandas as pd
import plotly.express as px

# Carregar o dataset já tratado
df = pd.read_csv('student_performance_tratado.csv')

st.title('Dashboard de Desempenho Estudantil')
st.markdown('''
Este dashboard permite explorar o desempenho dos alunos com diferentes visualizações e filtros interativos.
''')

# Filtros interativos
col1, col2 = st.columns(2)
escolas = df['escola'].unique()
sexos = df['sexo'].unique()

escola_sel = col1.selectbox('Filtrar por escola:', ['Todas'] + list(escolas))
sexo_sel = col2.selectbox('Filtrar por sexo:', ['Todos'] + list(sexos))

df_filt = df.copy()
if escola_sel != 'Todas':
    df_filt = df_filt[df_filt['escola'] == escola_sel]
if sexo_sel != 'Todos':
    df_filt = df_filt[df_filt['sexo'] == sexo_sel]

# Seletor de visualização
tipo_grafico = st.radio('Escolha o tipo de visualização:', [
    'Gráfico de Barras', 'Histograma', 'Dispersão', 'Mapa de Calor'
    'Profissão dos Pais x Nota'
])

if tipo_grafico == 'Gráfico de Barras':
    col_bar = st.selectbox('Escolha a variável categórica:', ['escola', 'sexo', 'tam_familia', 'pais_juntos', 'trab_mae', 'trab_pai'])
    df_bar = df_filt[col_bar].value_counts().reset_index()
    df_bar.columns = [col_bar, 'contagem']
    fig = px.bar(df_bar, x=col_bar, y='contagem',
                 labels={col_bar: col_bar, 'contagem': 'Contagem'}, title=f'Distribuição de {col_bar}')
    st.plotly_chart(fig, use_container_width=True)

elif tipo_grafico == 'Histograma':
    col_hist = st.selectbox('Escolha a variável numérica:', ['idade', 'nota_final', 'faltas'])
    fig = px.histogram(df_filt, x=col_hist, nbins=20, title=f'Histograma de {col_hist}')
    st.plotly_chart(fig, use_container_width=True)

elif tipo_grafico == 'Dispersão':
    col_x = st.selectbox('Eixo X:', ['idade', 'nota_final', 'faltas'])
    col_y = st.selectbox('Eixo Y:', ['nota_final', 'idade', 'faltas'])
    fig = px.scatter(df_filt, x=col_x, y=col_y, color='sexo', title=f'Dispersão: {col_x} vs {col_y}')
    st.plotly_chart(fig, use_container_width=True)

elif tipo_grafico == 'Mapa de Calor':
    st.markdown('Correlação entre variáveis numéricas')
    corr = df_filt[['idade', 'nota_final', 'faltas']].corr()
    fig = px.imshow(corr, text_auto=True, color_continuous_scale='RdBu', title='Mapa de Calor das Correlações')
    st.plotly_chart(fig, use_container_width=True)
    
elif tipo_grafico == 'Profissão dos Pais x Nota':
    st.markdown('Distribuição da nota final conforme a profissão dos pais')
    col_prof = st.selectbox('Escolha o responsável:', ['trab_mae', 'trab_pai'])
    tipo_box = st.radio('Tipo de gráfico:', ['Boxplot', 'Violino'], horizontal=True)
    if tipo_box == 'Boxplot':
        fig = px.box(df_filt, x=col_prof, y='nota_final', points='all',
                     labels={col_prof: 'Profissão', 'nota_final': 'Nota Final'},
                     title='Nota final por profissão do responsável')
    else:
        fig = px.violin(df_filt, x=col_prof, y='nota_final', box=True, points='all',
                        labels={col_prof: 'Profissão', 'nota_final': 'Nota Final'},
                        title='Nota final por profissão do responsável')
    st.plotly_chart(fig, use_container_width=True)

st.markdown('---')
st.header('Heatmap: Profissão da Mãe x Profissão do Pai vs. Média da Nota Final')
prof_mae_col = 'trab_mae' if 'trab_mae' in df.columns else 'mae_profissao' if 'mae_profissao' in df.columns else None
prof_pai_col = 'trab_pai' if 'trab_pai' in df.columns else 'pai_profissao' if 'pai_profissao' in df.columns else None
nota_col = 'nota_final' if 'nota_final' in df.columns else 'Nota_Final'
if prof_mae_col and prof_pai_col:
    heatmap_data = df.pivot_table(index=prof_mae_col, columns=prof_pai_col, values=nota_col, aggfunc='mean')
    fig_heatmap = px.imshow(
        heatmap_data,
        labels=dict(x='Profissão do Pai', y='Profissão da Mãe', color='Média Nota Final'),
        x=heatmap_data.columns,
        y=heatmap_data.index,
        color_continuous_scale='Viridis',
        aspect='auto',
    )
    st.plotly_chart(fig_heatmap, use_container_width=True)
else:
    st.info('Colunas de profissão dos pais não encontradas.')

st.header('Insights: Características dos Alunos com Melhores Notas')

# Relação Nota Final x Distância da Escola
st.subheader('Relação Nota Final x Distância da Escola')
dist_col = 'tempo_viagem' if 'tempo_viagem' in df.columns else None
if dist_col:
    fig = px.box(df, x=dist_col, y=nota_col, points='all',
                 labels={dist_col: 'Tempo de Viagem até a Escola', nota_col: 'Nota Final'},
                 title='Nota final por tempo de viagem até a escola')
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info('Coluna tempo_viagem não encontrada.')

# Relação Nota Final x Tamanho da Família
st.subheader('Relação Nota Final x Tamanho da Família')
fam_col = None
for c in ['tam_familia', 'tam_família', 'tam_fam', 'Tamanho_Familia', 'Tamanho_Família']:
    if c in df.columns:
        fam_col = c
        break
if fam_col:
    fig = px.box(df, x=fam_col, y=nota_col, points='all',
                 labels={fam_col: 'Tamanho da Família', nota_col: 'Nota Final'},
                 title='Nota final por tamanho da família')
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info('Coluna de tamanho da família não encontrada.')

# Relação Nota Final x Atividades Extracurriculares
st.subheader('Relação Nota Final x Atividades Extracurriculares')
extra_col = 'atividades' if 'atividades' in df.columns else None
if extra_col:
    fig = px.strip(df, x=extra_col, y=nota_col, color=extra_col,
                  labels={extra_col: 'Faz Atividade Extracurricular', nota_col: 'Nota Final'},
                  title='Nota final por atividade extracurricular')
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info('Coluna atividades não encontrada.')

# Relação Nota Final x Escolaridade dos Pais
st.subheader('Relação Nota Final x Escolaridade dos Pais')
esc_mae_col = None
esc_pai_col = None
for c in ['escolaridade_mae', 'Escolaridade_Mae', 'esc_mae', 'Esc_Mae']:
    if c in df.columns:
        esc_mae_col = c
        break
for c in ['escolaridade_pai', 'Escolaridade_Pai', 'esc_pai', 'Esc_Pai']:
    if c in df.columns:
        esc_pai_col = c
        break
if esc_mae_col:
    fig = px.violin(df, x=esc_mae_col, y=nota_col, box=True, points='all',
                   labels={esc_mae_col: 'Escolaridade da Mãe', nota_col: 'Nota Final'},
                   title='Nota final por escolaridade da mãe')
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info('Coluna de escolaridade da mãe não encontrada.')
if esc_pai_col:
    fig = px.violin(df, x=esc_pai_col, y=nota_col, box=True, points='all',
                   labels={esc_pai_col: 'Escolaridade do Pai', nota_col: 'Nota Final'},
                   title='Nota final por escolaridade do pai')
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info('Coluna de escolaridade do pai não encontrada.')

# Consumo de álcool por semana
st.subheader('Distribuição do Consumo de Álcool por Semana')
alcool_col = 'alcool_semana' if 'alcool_semana' in df.columns else None
if alcool_col:
    alcool_counts = df[alcool_col].value_counts().sort_index()
    fig = px.pie(values=alcool_counts.values, names=alcool_counts.index,
                 title='Consumo de álcool por semana (distribuição)',
                 labels={"label": "Consumo de Álcool"})
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info('Coluna alcool_semana não encontrada.')

# Relação Consumo de Álcool x Nota Final
st.subheader('Relação Consumo de Álcool x Nota Final')
if alcool_col:
    fig = px.box(df, x=alcool_col, y=nota_col, points='all',
                 labels={alcool_col: 'Consumo de Álcool por Semana', nota_col: 'Nota Final'},
                 title='Nota final por consumo de álcool por semana')
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info('Coluna alcool_semana não encontrada.')

# Relação Nota Final x Internet
st.subheader('Relação Nota Final x Internet')
internet_col = 'internet' if 'internet' in df.columns else None
if internet_col:
    mean_grades = df.groupby(internet_col)[nota_col].mean().reset_index()
    fig = px.bar(mean_grades, x=internet_col, y=nota_col,
                labels={internet_col: 'Acesso à Internet', nota_col: 'Média da Nota Final'},
                title='Média da nota final por acesso à internet')
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info('Coluna internet não encontrada.')
st.subheader('Relação Nota Final x Faltas')
faltas_col = 'faltas' if 'faltas' in df.columns else None
if faltas_col:
    fig = px.density_heatmap(df, x=faltas_col, y=nota_col,
        nbinsx=20, nbinsy=20,
        color_continuous_scale='Viridis',
        labels={faltas_col: 'Faltas', nota_col: 'Nota Final'},
        title='Distribuição de alunos por faltas e nota final')
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info('Coluna faltas não encontrada.')

st.caption('Feito com Streamlit e Plotly')