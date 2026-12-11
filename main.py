from config import configuracoes as cfg
from banco import operacoesbd as bd
from interface import tela
from interface import acoes

conexao = bd.criarConexao(cfg.endereco, cfg.usuario, cfg.senha, cfg.bancodedados)

if conexao is None:
    print("Não foi possível conectar ao banco de dados.")
else:
    opcao = 0
    while opcao != 9:
        tela.exibirMenu()
        try:
            opcao = int(input("Escolha uma opção: "))
        except ValueError:
            print("Digite apenas números.")
            continue

        if opcao == 1:
            acoes.listarTodas(conexao)
        elif opcao == 2:
            acoes.listarPorTipo(conexao)
        elif opcao == 3:
            acoes.criarManifestacao(conexao)
        elif opcao == 4:
            acoes.exibirQuantidade(conexao)
        elif opcao == 5:
            acoes.pesquisarPorCodigo(conexao)
        elif opcao == 6:
            acoes.alterarManifestacao(conexao)
        elif opcao == 7:
            acoes.excluirManifestacao(conexao)
        elif opcao == 8:
            acoes.exportarRelatorio(conexao)
        elif opcao == 9:
            print("Saindo... Obrigado por usar a Ouvidoria!")
        else:
            print("Opção inválida. Escolha de 1 a 9.")

    bd.encerrarConexao(conexao)