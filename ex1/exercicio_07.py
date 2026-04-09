# 7. Leia salário e aplique desconto: >5000 (10%), senão (5%).

salario = float(input("Digite o salário: "))

if (salario > 5000):
    desconto = salario * 0.10
else:
    desconto = salario * 0.05

novo_salario = salario - desconto
print(f"Salário com desconto: R$ {novo_salario:.2f}")

