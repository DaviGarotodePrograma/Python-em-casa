a = int(input("Digite numeró: "))
b = int(input("Digité numero: "))
c = int(input("Digite número: "))
condicao1 = (a + b) != c
condicao2 = (a - b) < (2*c)
condicao3 = (a % 5 == 0) or (b % 5 == 0) or (c % 5 == 0)
condicao4 = a != b and a !=c and b!=c
print(condicao1 and condicao2 and condicao3 and condicao4)
#senha certa: 10, 3, 4
#exemplo errada: 5, 5, 10.