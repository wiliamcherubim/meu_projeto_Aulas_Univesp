
print("---Cálculo da nota Univesp---\n")

A1 = input("Digite a nota da atividade 1: ")
nota_1 = eval(A1)

A2 = input("Digite a nota da atividade 2: ")
nota_2 = eval(A2)

A3 = input("Digite a nota da atividade 3: ")
nota_3 = eval(A3)

A4 = input("Digite a nota da atividade 4: ")
nota_4 = eval(A4)

A5 = input("Digite a nota da atividade 5: ")
nota_5 = eval(A5)

A6 = input("Digite a nota da atividade 6: ")
nota_6 = eval(A6)

A7 = input("Digite a nota da atividade 7: ")
nota_7 = eval(A7)

nota_atividades = (((nota_1 + nota_2 + nota_3 + nota_4 + nota_5 + nota_6 + nota_7)/7) * 0.4)

print(f"A nota da soma das atividade é {nota_atividades}")

nota_prova = input("Digite agora a nota final da prova: ")
nota_prova1 = eval(nota_prova)

nota_prova_final = (nota_prova1 * 0.6)

nota_final = (nota_atividades + nota_prova_final)

print(f"A nota final é {nota_final}")

if nota_final > 5:
    print("Aluno aprovado")
else:
    print("Aluno reprovado")










