idade = int(input("Digite sua idade: "))

if idade >= 18:
    carteira = input("Tem carteira? (s/n): ")
    
    if carteira == 's':
        print("Pode dirigir!")
    else:
        print("Não pode dirigir!")
else:
    print("Não pode dirigir!")