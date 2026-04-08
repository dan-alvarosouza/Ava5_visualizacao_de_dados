from ucimlrepo import fetch_ucirepo
import pandas as pd
from helper import traduzir_colunas, limpar_dataframe, tratar_valores

# Buscar o dataset
student_performance = fetch_ucirepo(id=320)

# Features e target como DataFrames
X = student_performance.data.features
y = student_performance.data.targets


# Junta features e target em um único DataFrame
df = pd.concat([X, y], axis=1)


# Limpa o DataFrame (coloca target no final)
df_limpo = limpar_dataframe(df)

# Traduz as colunas usando helper
df_trad = traduzir_colunas(df_limpo)

# Trata os valores das colunas conforme regras do projeto
# (ver helper.py para detalhes de cada transformação)
df_tratado = tratar_valores(df_trad)

# Salva o DataFrame tratado em CSV com encoding UTF-8
df_tratado.to_csv('student_performance_tratado.csv', index=False, encoding='utf-8')

# Mostra as primeiras linhas para conferência
print(df_tratado.head())
print(f"\nArquivo salvo como student_performance_tratado.csv com {df_tratado.shape[0]} linhas e {df_tratado.shape[1]} colunas.")
