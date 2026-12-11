from config import configuracoes as cfg
from servicos import manifestacoes as servico
from servicos import relatorio
from interface import tela
from interface.entradas import escolherDaLista, confirmar


def listarTodas(conexao):
    print("\n--- Todas as manifestações ---")
    lista = servico.listarTodas(conexao)
    tela.exibirLista(lista)


def listarPorTipo(conexao):
    tipo = escolherDaLista("Qual tipo deseja listar?", cfg.tipos_manifestacao)
    print("\n--- Manifestações do tipo %s ---" % tipo)
    lista = servico.listarPorTipo(conexao, tipo)
    tela.exibirLista(lista)


def criarManifestacao(conexao):
    tipo = escolherDaLista("Tipo da manifestação:", cfg.tipos_manifestacao)

    if tipo == "Elogio":
        artigo = "seu"
    else:
        artigo = "sua"
    nomeTipo = tipo.lower()

    autor = input("Seu nome (ENTER para anônimo): ").strip()
    if autor == "":
        autor = "Anônimo"
    autor = autor[:cfg.tamanho_max_autor]

    descricao = input("Descreva %s %s: " % (artigo, nomeTipo)).strip()
    while descricao == "":
        print("A descrição é obrigatória.")
        descricao = input("Descreva %s %s: " % (artigo, nomeTipo)).strip()

    codigo = servico.criar(conexao, tipo, autor, descricao)

    if autor == "Anônimo":
        print("\nObrigado por entrar em contato com a Ouvidoria!")
    else:
        print("\nObrigado, %s, por entrar em contato com a Ouvidoria!" % autor)
    print("Recebemos %s %s." % (artigo, nomeTipo))
    print("Seu número de protocolo é %d. Guarde-o para acompanhar sua manifestação." % codigo)


def exibirQuantidade(conexao):
    total = servico.contarTotal(conexao)
    print("\nTotal de manifestações: %d" % total)

    porTipo = servico.contarPorTipo(conexao)
    for tipo in porTipo:
        print("%s: %d" % (tipo, porTipo[tipo]))


def pesquisarPorCodigo(conexao):
    try:
        codigo = int(input("Código da manifestação: "))
    except ValueError:
        print("Digite apenas números.")
        return

    m = servico.buscarPorCodigo(conexao, codigo)
    if m is None:
        print("Não existe manifestação com o código %d." % codigo)
    else:
        tela.exibirManifestacao(m)


def alterarManifestacao(conexao):
    try:
        codigo = int(input("Código da manifestação: "))
    except ValueError:
        print("Digite apenas números.")
        return

    m = servico.buscarPorCodigo(conexao, codigo)
    if m is None:
        print("Não existe manifestação com o código %d." % codigo)
        return

    tela.exibirManifestacao(m)

    novaDescricao = input("Nova descrição (ENTER para manter): ").strip()
    if novaDescricao == "":
        novaDescricao = m["descricao"]

    novoStatus = escolherDaLista("Novo status:", cfg.status_manifestacao)

    servico.alterar(conexao, codigo, novaDescricao, novoStatus)
    print("Manifestação alterada com sucesso!")


def excluirManifestacao(conexao):
    try:
        codigo = int(input("Código da manifestação: "))
    except ValueError:
        print("Digite apenas números.")
        return

    m = servico.buscarPorCodigo(conexao, codigo)
    if m is None:
        print("Não existe manifestação com o código %d." % codigo)
        return

    tela.exibirManifestacao(m)

    if confirmar("Tem certeza que deseja excluir?"):
        servico.excluir(conexao, codigo)
        print("Manifestação excluída com sucesso!")
    else:
        print("Exclusão cancelada.")


def exportarRelatorio(conexao):
    lista = servico.listarTodas(conexao)
    total = servico.contarTotal(conexao)
    porTipo = servico.contarPorTipo(conexao)

    caminho = relatorio.gerarRelatorio(lista, total, porTipo, cfg.pasta_relatorios)
    print("Relatório salvo em: %s" % caminho)