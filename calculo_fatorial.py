#Função extra
def fatorial(num):

    i = 1
    mult = num

    while i < num:
        mult = mult * i
        i += 1

    return mult

#Coleta dos dados
num_fatorial = int(input("Insira um número inteiro de 1 a 10: "))

#Realização da conta & armazenamento em variável
resultado = fatorial(num_fatorial)

#Exibição do resultado com formatação
print(f"O resultado de seu número fatorial é {resultado}")
