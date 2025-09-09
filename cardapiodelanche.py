# Programa de Lanchonete em Python

print("=== Bem-vindo à Lanchonete ===")
print("Cardápio:")
print("1 - Hambúrguer .......... R$ 12.00")
print("2 - X-Salada ............ R$ 15.00")
print("3 - Refrigerante ........ R$ 6.00")
print("4 - Suco Natural ........ R$ 8.00")

# Dicionário com os preços
cardapio = {
    1: ("Hambúrguer", 12.00),
    2: ("X-Salada", 15.00),
    3: ("Refrigerante", 6.00),
    4: ("Suco Natural", 8.00)
}

total = 0
pedido = []

while True:
    opcao = int(input("Digite o número do item (0 para finalizar): "))
    
    if opcao == 0:
        break
    elif opcao in cardapio:
        nome, preco = cardapio[opcao]
        pedido.append(nome)
        total += preco
        print(f"{nome} adicionado ao pedido. Subtotal: R$ {total:.2f}")
    else:
        print("Opção inválida! Tente novamente.")

print("\n=== Pedido Finalizado ===")
print("Itens pedidos:")
for item in pedido:
    print("-", item)

print(f"Total a pagar: R$ {total:.2f}")
print("Obrigado pela preferência!")
