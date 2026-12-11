import mysql.connector


def criarConexao(endereco, usuario, senha, bancodedados):
    try:
        return mysql.connector.connect(
            host=endereco,
            user=usuario,
            password=senha,
            database=bancodedados
        )
    except mysql.connector.Error as err:
        print(f"Erro ao conectar ao banco de dados: {err}")
        return None


def encerrarConexao(conexao):
    if conexao is not None:
        conexao.close()


def inserirNoBanco(conexao, sql, dados):
    cursor = conexao.cursor()
    cursor.execute(sql, dados)
    conexao.commit()
    codigo = cursor.lastrowid
    cursor.close()
    return codigo


def listarDoBanco(conexao, sql, dados=None):
    cursor = conexao.cursor()
    if dados is None:
        cursor.execute(sql)
    else:
        cursor.execute(sql, dados)
    resultado = cursor.fetchall()
    cursor.close()
    return resultado


def atualizarNoBanco(conexao, sql, dados):
    cursor = conexao.cursor()
    cursor.execute(sql, dados)
    conexao.commit()
    linhasAfetadas = cursor.rowcount
    cursor.close()
    return linhasAfetadas


def excluirDoBanco(conexao, sql, dados):
    cursor = conexao.cursor()
    cursor.execute(sql, dados)
    conexao.commit()
    linhasAfetadas = cursor.rowcount
    cursor.close()
    return linhasAfetadas