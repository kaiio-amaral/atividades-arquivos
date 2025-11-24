#atividade de arquivos parte 2
with open("notas.txt", "r") as arquivo:
    linhas = arquivo.readlines()

for linha in linhas:
    dados = linha.strip().split("-")
    
    nome = dados[0]
    nota1 = float(dados[1])
    nota2 = float(dados[2])
    nota3 = float(dados[3])

    media = (nota1 + nota2 + nota3) / 3

    if media >= 7:
        with open("aprovados.txt", "a") as ap:
            ap.write(f"{nome} - Média: {media:.2f} - Aprovado\n")

    elif media >= 5:
        with open("exame.txt", "a") as ex:
            ex.write(f"{nome} - Média: {media:.2f} - Exame\n")

    else:
        with open("reprovados.txt", "a") as rep:
            rep.write(f"{nome} - Média: {media:.2f} - Reprovado\n")

                             
       

        
             