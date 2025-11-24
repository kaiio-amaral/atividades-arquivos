#atividade de arquivos 1 part 1 (criar arquivo com nomes)
with open("notas.txt", "w") as arquivo:
    while True:
        nome = input("Insira seu nome: ")
        n1 = float(input("Insira sua nota 1: "))
        n2 = float(input("Insira sua nota 2: "))
        n3 = float(input("Insira sua nota 3: "))
        arquivo.write(f"{nome} - {n1} - {n2} - {n3}\n")
        continuar = input("Deseja continuar? S/N ")
        if continuar.lower() != "s":
            break