alunos = []      
while True:
    nome = input("Digite o nome do aluno (ou 'fim' para encerrar): ").strip()
    if nome.lower() == "fim":
        break
    if nome == "":
        print("Nome vazio! Tente novamente.")
        continue
    try:
        nota = float(input(f"Digite a nota de {nome} (0 a 10): "))
        if nota < 0 or nota > 10:
            print("Nota inválida! Deve estar entre 0 e 10.")
            continue
    except ValueError:
        print("Valor digitado não é um número. Tente novamente.")
        continue
    alunos.append([nome, nota])
print("\n===== RESULTADOS =====")
if not alunos:
    print("Nenhum aluno registrado.")
else:
    quantidade = len(alunos)
    media = sum(nota for _, nota in alunos) / quantidade
    # Melhor e pior aluno
    melhor = max(alunos, key=lambda x: x[1])  # baseado na nota
    pior = min(alunos, key=lambda x: x[1])
    print(f"Quantidade de alunos: {quantidade}")
    print(f"Média da turma: {media:.2f}")
    print(f"Melhor aluno: {melhor[0]} (nota {melhor[1]})")
    print(f"Pior aluno: {pior[0]} (nota {pior[1]})")