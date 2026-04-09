# 15. Simule um login (usuário: admin, senha: 1234)

for tentativa in range(3):
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    
    if (usuario == "admin" and senha == "1234"):
        print("Login bem-sucedido!")
        break
    else:
        print("Usuário ou senha incorretos. Tentativa", tentativa + 1, "/ 3")
else:
    print("Login bloqueado após 3 tentativas.")
