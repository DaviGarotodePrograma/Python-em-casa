hora_prova = int(input("Hora da prova: "))
min_prova = int(input("Minuto da prova: "))

hora_chegada = int(input("Hora de chegada: "))
min_chegada = int(input("Minuto de chegada: "))

prova_total = hora_prova * 60 + min_prova
chegada_total = hora_chegada * 60 + min_chegada

if chegada_total > prova_total:
    print("Tarde demais")
else:
    diferenca = prova_total - chegada_total
    
    if diferenca > 30:
        print("Cedo demais")
    else:
        print("No horário")