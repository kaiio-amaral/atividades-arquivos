print("\n===== APROVADOS =====")
try:
    with open("aprovados.txt", "r") as ap:
        conteudo = ap.read().strip()
        if conteudo == "":
            print("Nenhum aprovado.")
        else:
            print(conteudo)
except FileNotFoundError:
    print("Nenhum aprovado.")

print("\n===== REPROVADOS =====")
try:
    with open("reprovados.txt", "r") as rep:
        conteudo = rep.read().strip()
        if conteudo == "":
            print("Nenhum reprovado.")
        else:
            print(conteudo)
except FileNotFoundError:
    print("Nenhum reprovado.")