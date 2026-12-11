def gerarRelatorio(manifestacoes, total, porTipo, pasta):
    caminho = pasta + "/relatorio.txt"

    arquivo = open(caminho, "w", encoding="utf-8")
    arquivo.write("RELATÓRIO DA OUVIDORIA\n\n")
    arquivo.write("Total de manifestações: %d\n\n" % total)

    arquivo.write("Quantidade por tipo:\n")
    for tipo in porTipo:
        arquivo.write("- %s: %d\n" % (tipo, porTipo[tipo]))

    arquivo.write("\nLista de manifestações:\n")
    for m in manifestacoes:
        arquivo.write("%d - %s - %s - %s - %s\n" % (m["codigo"], m["tipo"], m["autor"],
                                                   m["status"], m["descricao"]))

    arquivo.close()
    return caminho