# 10. Calcule IMC e classifique (IMC = peso/(altura^2): <18.5 baixo peso, <25 normal, <30 sobrepeso, >=30 obesidade).

peso = float(input("Digite o peso (kg): "))
altura = float(input("Digite a altura (m): "))

imc = peso / (altura ** 2)

if (imc < 18.5):
    classificacao = "Baixo peso"
elif (imc < 25):
    classificacao = "Normal"
elif (imc < 30):
    classificacao = "Sobrepeso"
else:
    classificacao = "Obesidade"

print(f"IMC: {imc:.2f} - {classificacao}")

