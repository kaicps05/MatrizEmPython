import random
import threading

# Criar e preencher matriz 10x10
def criar_matriz():
    return [[random.randint(1, 999) for _ in range(10)] for _ in range(10)]

# Exibir matriz
def exibir_matriz(matriz):
    print("MATRIZ 10x10:")
    for linha in matriz:
        print(" ".join(f"{valor:3d}" for valor in linha))
    print()

# Tarefa A: Diagonal principal com maior valor entre parênteses
def diagonal_principal(matriz):
    diag = [matriz[i][i] for i in range(10)]
    maior = max(diag)
    diag_str = ", ".join(f"({x})" if x == maior else str(x) for x in diag)
    print(f"A. Diagonal Principal: {diag_str}")

# Tarefa B: Soma diagonal secundária
def diagonal_secundaria(matriz):
    soma = sum(matriz[i][9-i] for i in range(10))
    print(f"B. Soma Diagonal Secundária: {soma}")

# Tarefa C: Valores ímpares nas linhas pares
def impares_linhas_pares(matriz):
    impares = [matriz[i][j] for i in range(0, 10, 2) for j in range(10) if matriz[i][j] % 2 != 0]
    print(f"C. Ímpares em linhas pares: {impares}")

# Tarefa D: Valores pares das colunas ímpares
def pares_colunas_impares(matriz):
    pares = [matriz[i][j] for j in range(1, 10, 2) for i in range(10) if matriz[i][j] % 2 == 0]
    print(f"D. Pares em colunas ímpares: {pares}")

# Tarefa E: Maior e menor elemento
def maior_menor(matriz):
    elementos = [val for linha in matriz for val in linha]
    print(f"E. Maior: {max(elementos)}, Menor: {min(elementos)}")

# Executar
matriz = criar_matriz()
exibir_matriz(matriz)

threads = [
    threading.Thread(target=diagonal_principal, args=(matriz,)),
    threading.Thread(target=diagonal_secundaria, args=(matriz,)),
    threading.Thread(target=impares_linhas_pares, args=(matriz,)),
    threading.Thread(target=pares_colunas_impares, args=(matriz,)),
    threading.Thread(target=maior_menor, args=(matriz,))
]

for t in threads:
    t.start()

for t in threads:
    t.join()
import threading

# Criar e preencher matriz 10x10
def criar_matriz():
    return [[random.randint(1, 999) for _ in range(10)] for _ in range(10)]

# Exibir matriz
def exibir_matriz(matriz):
    print("MATRIZ 10x10:")
    for linha in matriz:
        print(" ".join(f"{valor:3d}" for valor in linha))
    print()

# Tarefa A: Diagonal principal com maior valor entre parênteses
def diagonal_principal(matriz):
    diag = [matriz[i][i] for i in range(10)]
    maior = max(diag)
    diag_str = ", ".join(f"({x})" if x == maior else str(x) for x in diag)
    print(f"A. Diagonal Principal: {diag_str}")

# Tarefa B: Soma diagonal secundária
def diagonal_secundaria(matriz):
    soma = sum(matriz[i][9-i] for i in range(10))
    print(f"B. Soma Diagonal Secundária: {soma}")

# Tarefa C: Valores ímpares nas linhas pares
def impares_linhas_pares(matriz):
    impares = [matriz[i][j] for i in range(0, 10, 2) for j in range(10) if matriz[i][j] % 2 != 0]
    print(f"C. Ímpares em linhas pares: {impares}")

# Tarefa D: Valores pares das colunas ímpares
def pares_colunas_impares(matriz):
    pares = [matriz[i][j] for j in range(1, 10, 2) for i in range(10) if matriz[i][j] % 2 == 0]
    print(f"D. Pares em colunas ímpares: {pares}")

# Tarefa E: Maior e menor elemento
def maior_menor(matriz):
    elementos = [val for linha in matriz for val in linha]
    print(f"E. Maior: {max(elementos)}, Menor: {min(elementos)}")

# Executar
matriz = criar_matriz()
exibir_matriz(matriz)

threads = [
    threading.Thread(target=diagonal_principal, args=(matriz,)),
    threading.Thread(target=diagonal_secundaria, args=(matriz,)),
    threading.Thread(target=impares_linhas_pares, args=(matriz,)),
    threading.Thread(target=pares_colunas_impares, args=(matriz,)),
    threading.Thread(target=maior_menor, args=(matriz,))
]

for t in threads:
    t.start()

for t in threads:
    t.join()