# while continuar (continuar = tru)
#if
#else (se nao)
#elif (saida)
#for 
estoque = {}
print (f"Bem Vindo, ao sistema de gestão de estoque, desenvolvido por Emília ")
while True:
    operacao = input ("deseja registrar a entrada ou saida de produto (digite 'entrada' ou 'saída') ou 'sair' ").lower()

    
    if operacao not in ['entrada', 'saída', 'sair']:
      print("operacao inválida.")
      continue

    if operacao == 'sair':
        break 
    produto = input ("nome do produto: ").strip()
    qtd = int (input("quantidade de produtos "))

    if operacao == 'entrada':
        estoque[produto] = estoque.get(produto,0) + qtd
    elif operacao =='saída':
        if estoque.get(produto,0) >= qtd:
            estoque[produto] -= qtd 
        else:
            print("Produto inexistente ou estoque insuficiente")

print ("/n ---Estoque final---")
for p, q in estoque.items():
    print (f"{p}: {q}")

#O código implementa um sistema simples de controle de estoque. Ele armazena produtoss e quantidade, permitindo registrar entradas e saídas.O programa verifica se a operação é válida e, no caso de saída, confere se há quantidade suficiente antes de retirar.Ao final, exibe estoque atualizado.