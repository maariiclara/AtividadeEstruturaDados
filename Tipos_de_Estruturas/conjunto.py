# Conjunto - conjuntos de dados

conjunto_a = {1, 2, 3, 4} # criando um conjunto de números
conjunto_b = {3, 4, 5, 6} 
print("Conjunto A:", conjunto_a)
print("Conjunto B:", conjunto_b)


# união dos conjuntos
print("")
uniao = conjunto_a | conjunto_b # união dos conjuntos - mesmo se colocar em string ele vai juntar
print("União dos conjuntos A e B - todos os elementos dos dois conjuntos (sem repetição)")      
print(uniao)

# interseção dos conjuntos
print("")
intersecao = conjunto_a & conjunto_b 
print("Interseção dos conjuntos A e B - os elementos que estão em ambos os conjuntos")
print(intersecao)

# diferença dos conjuntos
print("")
diferenca = conjunto_a - conjunto_b
print("Diferença dos conjuntos A e B - os elementos que estão em A mas não em B")
print(diferenca)

# diferença dos conjuntos 2
print("")
diferenca_2 = conjunto_b - conjunto_a 
print("Diferença dos conjuntos B e A - os elementos que estão em B mas não em A")
print(diferenca_2)

# diferença simétrica dos conjuntos
print("")   
diferenca_simetrica = conjunto_a ^ conjunto_b
print("Diferença simétrica dos conjuntos A e B - os elementos que estão em A ou em B, mas não em ambos - vai mostrar somente a diferença dos conjuntos")
print(diferenca_simetrica)