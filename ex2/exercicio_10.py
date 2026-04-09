# 10. Leia o ano de nascimento e calcule a idade

from datetime import datetime

ano_nascimento = int(input("Digite o ano de nascimento: "))

ano_atual = datetime.now().year

idade = ano_atual - ano_nascimento

print(f"Sua idade é: {idade} anos")
