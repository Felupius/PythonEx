# 9. Crie uma calculadora (+, -, *, /) usando escolha do usuário.

n1 = float(input("Digite o primeiro número: "))
op = input("Escolha a operação (+, -, *, /): ")
n2 = float(input("Digite o segundo número: "))

if (op == "+"):
    resultado = n1 + n2
elif (op == "-"):
    resultado = n1 - n2
elif (op == "*"):
    resultado = n1 * n2
elif (op == "/"):
    if n2 != 0:
        resultado = n1 / n2
    else:
        resultado = "Erro: divisão por zero!"
else:
    resultado = "Operação inválida!"

print(f"Resultado: {resultado}")

