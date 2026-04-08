def tratar_valores(df):
    """
    Realiza tratamentos específicos nas colunas do DataFrame:
    - escola: GP -> Escola Gabriel Pereira, MS -> Escola Mousinho da Silveira
    - zona: U -> Urbana, R -> Rural
    - tam_familia: GT3 -> 1, LE3 -> 0
    - pais_juntos: T -> 1, A -> 0
    - trab_mae/trab_pai: at_home -> dona de casa, health -> área da saúde, teacher -> professor, services -> funcionário público, other -> outro
    - motivo_escola: course -> cursos, home -> perto de casa, reputation -> reputação
    - responsavel: mother -> mãe, father -> pai
    - Onde for yes -> 1, no -> 0
    """
    df = df.copy()

    # escola
    df['escola'] = df['escola'].replace({'GP': 'Escola Gabriel Pereira', 'MS': 'Escola Mousinho da Silveira'})

    # zona
    df['zona'] = df['zona'].replace({'U': 'Urbana', 'R': 'Rural'})

    # tam_familia
    df['tam_familia'] = df['tam_familia'].replace({'GT3': 1, 'LE3': 0})

    # pais_juntos
    df['pais_juntos'] = df['pais_juntos'].replace({'T': 1, 'A': 0})

    # trab_mae e trab_pai
    trabalho_map = {
        'at_home': 'dona de casa',
        'health': 'area da saude',
        'teacher': 'professor',
        'services': 'funcionario publico',
        'other': 'outro'
    }
    for col in ['trab_mae', 'trab_pai']:
        if col in df.columns:
            df[col] = df[col].replace(trabalho_map)

    # motivo_escola
    motivo_map = {'course': 'cursos', 'home': 'perto de casa', 'reputation': 'reputacao', 'other': 'outro'}
    df['motivo_escola'] = df['motivo_escola'].replace(motivo_map)

    # responsavel
    responsavel_map = {'mother': 'mae', 'father': 'pai'}
    df['responsavel'] = df['responsavel'].replace(responsavel_map)

    # yes/no para 1/0 em todas as colunas
    df = df.replace({'yes': 1, 'no': 0})

    return df
def limpar_dataframe(df):
    """Coloca a coluna alvo (G3 ou nota_final) no final e retorna o DataFrame limpo."""
    # Aceita tanto o nome original quanto traduzido
    target_col = None
    for col in ['G3', 'nota_final']:
        if col in df.columns:
            target_col = col
            break
    if target_col:
        cols = [col for col in df.columns if col != target_col] + [target_col]
        df = df[cols]
    return df
import pandas as pd

def traduzir_colunas(df):
    """Traduz nomes das colunas do DataFrame para português."""
    traducao_colunas = {
        'school': 'escola',
        'sex': 'sexo',
        'age': 'idade',
        'address': 'zona',
        'famsize': 'tam_familia',
        'Pstatus': 'pais_juntos',
        'Medu': 'esc_mae',
        'Fedu': 'esc_pai',
        'Mjob': 'trab_mae',
        'Fjob': 'trab_pai',
        'reason': 'motivo_escola',
        'guardian': 'responsavel',
        'traveltime': 'tempo_viagem',
        'studytime': 'tempo_estudo',
        'failures': 'reprovacoes',
        'schoolsup': 'sup_escola',
        'famsup': 'sup_familia',
        'paid': 'aulas_pagas',
        'activities': 'atividades',
        'nursery': 'creche',
        'higher': 'quer_superior',
        'internet': 'internet',
        'romantic': 'relacionamento',
        'famrel': 'rel_familiar',
        'freetime': 'tempo_livre',
        'goout': 'sai_noite',
        'Dalc': 'alcool_semana',
        'Walc': 'alcool_fds',
        'health': 'saude',
        'absences': 'faltas',
        'G1': 'nota_p1',
        'G2': 'nota_p2',
        'G3': 'nota_final'
    }
    return df.rename(columns=traducao_colunas)
