def escolherDaLista(titulo, opcoes):
    print("\n%s" % titulo)
    numero = 0
    for opcao in opcoes:
        numero = numero + 1
        print("  %d) %s" % (numero, opcao))

    escolha = 0
    while escolha < 1 or escolha > numero:
        try:
            escolha = int(input("Opção: "))
            if escolha < 1 or escolha > numero:
                print("  [!] Escolha um número de 1 a %d." % numero)
        except ValueError:
            print("  [!] Digite apenas números.")
    return opcoes[escolha - 1]


def confirmar(mensagem):
    resposta = input("%s (Sim/Não): " % mensagem).strip().upper()
    while resposta not in ["SIM", "NÃO", "NAO", "S", "N"]:
        print("  [!] Responda Sim ou Não.")
        resposta = input("%s (Sim/Não): " % mensagem).strip().upper()
    return resposta in ["SIM", "S"]