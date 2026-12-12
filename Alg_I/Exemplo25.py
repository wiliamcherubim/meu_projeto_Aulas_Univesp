"""t = [[4, 7, 2, 5], [5, 1, 9, 2], [8, 3, 6, 6]]
s = [[0, 1, 2, 0], [0, 1, 1, 1], [0, 1, 0, 0]]
soma2D = (t,s)
    for linha in t:
        print(linha)"""

lista1 = [[4, 7, 2, 5], [5, 1, 9, 2], [8, 3, 6, 6]]
lista2 = [[0, 1, 2, 0], [0, 1, 1, 1], [0, 1, 0, 0]]
def soma2D(l1, l2):
    for i in range(len(lista1)):
        for j in range(len(lista1[0])):
            lista1[i][j] += lista2[i][j]

soma2D(lista1, lista2)

print(lista1)

