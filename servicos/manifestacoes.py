from banco import operacoesbd as bd
from config import configuracoes as cfg


def linhaParaDicionario(linha):
    return {
        "codigo": linha[0],
        "tipo": linha[1],
        "autor": linha[2],
        "descricao": linha[3],
        "status": linha[4],
    }


def linhasParaLista(linhas):
    lista = []
    for linha in linhas:
        lista.append(linhaParaDicionario(linha))
    return lista


def listarTodas(conexao):
    sql = "select codigo, tipo, autor, descricao, status from manifestacoes"
    linhas = bd.listarDoBanco(conexao, sql)
    return linhasParaLista(linhas)


def listarPorTipo(conexao, tipo):
    sql = "select codigo, tipo, autor, descricao, status from manifestacoes where tipo = %s"
    linhas = bd.listarDoBanco(conexao, sql, (tipo,))
    return linhasParaLista(linhas)


def buscarPorCodigo(conexao, codigo):
    sql = "select codigo, tipo, autor, descricao, status from manifestacoes where codigo = %s"
    linhas = bd.listarDoBanco(conexao, sql, (codigo,))
    if not linhas:
        return None
    return linhaParaDicionario(linhas[0])


def contarTotal(conexao):
    resultado = bd.listarDoBanco(conexao, "select count(*) from manifestacoes")
    return resultado[0][0]


def contarPorTipo(conexao):
    contagem = {}
    for tipo in cfg.tipos_manifestacao:
        sql = "select count(*) from manifestacoes where tipo = %s"
        resultado = bd.listarDoBanco(conexao, sql, (tipo,))
        contagem[tipo] = resultado[0][0]
    return contagem


def criar(conexao, tipo, autor, descricao):
    sql = "insert into manifestacoes (tipo, autor, descricao, status) values (%s, %s, %s, %s)"
    return bd.inserirNoBanco(conexao, sql, (tipo, autor, descricao, cfg.status_inicial))


def alterar(conexao, codigo, descricao, status):
    sql = "update manifestacoes set descricao = %s, status = %s where codigo = %s"
    return bd.atualizarNoBanco(conexao, sql, (descricao, status, codigo))


def excluir(conexao, codigo):
    sql = "delete from manifestacoes where codigo = %s"
    return bd.excluirDoBanco(conexao, sql, (codigo,))