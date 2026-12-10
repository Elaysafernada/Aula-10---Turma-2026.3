def total_da_pesca(peso):
    Valor_multa = (peso - limite) * multa
    return Valor_multa

limite = 100
multa = 4.00

peso = float(input("Digite o peso do peixe em KG (Somente numeros): "))

if peso>limite:
    print("Limite excedido!")
    print(f"O valor da multa é: {total_da_pesca(peso):.2f}")
else:
    print("Tudo certo! Nenhuma multa a pagar.")
    