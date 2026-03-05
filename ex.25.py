estoque = [20, 20, 30, 5, 7]

print("Controle de estoque")
print("1 - Vender produto")
print("2 - Repor produto")
print("3 - Exibir estoque")
print("4 - Sair")
opcao = int(input("Digite uma opção"))

while True:
    if opcao == 1:
        produto = int(input("Selecione um produto (0-4)"))
        qtd = int(input("Digite a quantidade"))
        if 0 <= produto < len(estoque):
            if qtd <= estoque[produto]:
                estoque[produto] -= qtd
                print("Venda feita com sucesso")
            else:
                print("A quantidade do estoque é insuficiente")
        else:
            print("o numero do produto é invalido")

    elif opcao == 2:
        produto = int(input("Selecione um produto (0-4)"))
        qtd = int(input("Digite a quantidade"))
        if 0 <= produto < len(estoque):
            if qtd <= estoque[produto]:
                estoque[produto] += qtd
                print("Reposição feita com sucesso")
            else:
                print("A quantidade do estoque é insuficiente")
        else:
            print("o numero do produto é invalido")

    elif opcao == 3:
        print("Estoque")
        for i in range(len(estoque)):
            print(f"o Produto {i} - {estoque[i]}")

    elif opcao == 4:
        print("Saindo...")
        break

    else:
        print("Digite um numero correto")
