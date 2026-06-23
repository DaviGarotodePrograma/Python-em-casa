nota1 = float(input("Digite sua nota do trimestre!: "))
nota2 = float(input("Digite sua nota do trimestre!: "))
nota3 = float(input("Digite sua nota do trimestre!: "))

media = (nota1 + nota2 + nota3) / 3

print(media >= 60 and nota1 != 0 and nota2 != 0 and nota3 != 0)