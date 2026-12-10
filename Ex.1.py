#decalaração da função
def somar_numeros(num1, num2):
    resultado = num1 + num2
    return resultado

#criação da lista para salvar as somas
resultados = []
#repetição FOR para fazer as chamadas da função
for i in range (1, 4):
    #Chamada da função passando seus parametros (valores)
    resultado = somar_numeros(int(input(f"Digite o primeiro valor do {i}º par: ")), float(input(f"Digite o segundo valor do {i}º par: ")))
    #cada resultado é salvo na lista
    resultados.append(resultado)

#repetição FOR para printar cada resultado utilizando a LISTA 
for i in range(3):
    print(f"O valor da soma do {i+1}º par é: {resultados[i]}")