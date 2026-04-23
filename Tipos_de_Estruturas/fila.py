# Fila - primeiro a entrar, primeiro a sair (FIFO - First In, First Out)

fila = [] # fila 

# append = inserir ---- pop = remover

print("Essa é a fila original")
fila.append("10") 
fila.append("20")  
fila.append("30")  
fila.append("40")  
print(fila) 

fila.pop(0) # remove o primeiro elemento da fila
print("Essa é a fila depois de remover o primeiro elemento")        
print(fila)

# lista voce consegue mudar
# tupla voce nao consegue mudar - nome de funcao, nome de variavel, nome de classe, nome de modulo, nome de pacote