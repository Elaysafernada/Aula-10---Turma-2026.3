#Como utilizar

def total_da_pesca(peso):
    Valor_multa = (peso - limite) * multa
    return Valor_multa

limite = 100
multa = 4.00
peixes = 0
pesos = 0
while True:
    peso = float(input("Digite o peso do peixes em KG (Somente numeros): "))
    pesos = pesos + peso
    peixes = peixes + 1
    #controlador
    controle = input("Digite sair para fechar: ")
    if controle == "sair":
        break
print(f"Quantidade de peixes: {peixes}")
print(f"Total da pesca em KG {pesos}")
if pesos>limite:
    print("Limite excedido!")
    print(f"O valor da multa é: {total_da_pesca(pesos):.2f}")
else:
    print("Tudo certo! Nenhuma multa a pagar.")
    

