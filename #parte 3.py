#parte 3
with open("exame.txt", "r") as exame:
    for linha in exame:
        linha = linha.strip()

        if linha == "":
            continue

        partes = linha.split(" - ")

        nome = partes[0]
        media_antiga = float(partes[1])

        print(f"\nAluno em exame: {nome}")
        nota_exame = float(input("Nota do exame: "))

        media_final = (media_antiga + nota_exame) / 2

        if media_final >= 5:
            with open("aprovados.txt", "a") as ap:
                ap.write(f"{nome} - {media_final:.1f} - Aprovado após exame\n")
        else:
            with open("reprovados.txt", "a") as rep:
                rep.write(f"{nome} - {media_final:.1f} - Reprovado após exame\n")