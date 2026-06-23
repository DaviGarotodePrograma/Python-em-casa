usuario_correto = "davi"
senha_correta = "12345678"

usuario = input("Usuário: ")
senha = input("Senha: ")

if usuario != usuario_correto:
    print("Usuário não encontrado")
else:
    if senha == senha_correta:
        print("Login bem sucedido")
    else:
        print("Senha incorreta")