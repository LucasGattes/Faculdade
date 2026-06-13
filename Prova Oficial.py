nome = input('Nome do aluno')
Ap1 = float(input("Nota Ap1: "))
Ap2 = float(input("Nota Ap2: "))
PO = float(input("Nota PO: "))
AP3 = float(input("Nota AP3: "))
AP4 = float(input("Nota AP4: "))
AP5 = float(input("Nota AP5: "))

msn = (Ap1 + Ap2 + PO + AP3 + AP4 + AP5) / 6

print("\nAluno:", nome)
print(f"Média Final: {msn:.2f}")

if msn >= 6:
    print("Situação: APROVADO")
elif msn >= 4:
    print("Situação: RECUPERAÇÃO")
else:
    print("Situação: REPROVADO")
