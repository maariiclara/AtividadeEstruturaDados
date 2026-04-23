# Pilha - ultimo a entrar, primeiro a sair (LIFO - Last In, First Out)

pilha = [] # pilha
# append = inserir ---- pop = remover
print("Essa é a pilha original")
pilha.append("10")
pilha.append("20")
pilha.append("30")
pilha.append("40")
print(pilha)        

pilha.pop() # remove o ultimo elemento da pilha
print("Essa é a pilha depois de remover o ultimo elemento")
print(pilha)