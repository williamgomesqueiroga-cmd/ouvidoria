opcoes_menu = [
    "Listar todas as manifestações",
    "Listar manifestações por tipo",
    "Criar nova manifestação",
    "Exibir quantidade de manifestações",
    "Pesquisar manifestação por código",
    "Alterar manifestação",
    "Excluir manifestação por código",
    "Exportar relatório",
    "Sair",
]


def exibirMenu():
    print("\n===== OUVIDORIA =====")
    numero = 1
    for texto in opcoes_menu:
        print("%d) %s" % (numero, texto))
        numero = numero + 1


def exibirLista(manifestacoes):
    if not manifestacoes:
        print("Nenhuma manifestação encontrada.")
    for m in manifestacoes:
        print("%d - %s - %s - %s" % (m["codigo"], m["tipo"], m["autor"], m["descricao"]))


def exibirManifestacao(m):
    print("Código: %d" % m["codigo"])
    print("Tipo: %s" % m["tipo"])
    print("Autor: %s" % m["autor"])
    print("Status: %s" % m["status"])
    print("Descrição: %s" % m["descricao"])