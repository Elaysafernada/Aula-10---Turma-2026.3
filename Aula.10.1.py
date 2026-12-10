#chamada da função com os parametros (valores  que virão do código principal)
def somar_numeros(num1, num2):
    resultado = num1 + num2
    #retorno do valor para o codigo principal poder utilizar
    return resultado

#chamada da função passando os valores para os parametros (OBRIGATORIO quando a função possui parametros)
total = somar_numeros(float(input("Digite o primeiro valor: ")), float(input("Digite o segundo valor: ")))

print(f"O valor da soma dos valores é: {total}")