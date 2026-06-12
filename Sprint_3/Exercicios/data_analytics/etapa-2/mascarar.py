from hashlib import sha1

print("============ Mascarador de Dados =================")

try:
    while (True):

        texto = input("Dgite um texto para mascara (ou CTL + C para sair): ")
        hash_opj = sha1(texto.encode()) 

        #O método .encode() transforma a string (texto) em bytes.
        # Isso é necessário porque a biblioteca hashlib precisa de dados no formato de bytes para gerar o hash.

        print("Hash SHA-1: ", hash_opj.hexdigest())

        # hash_obj é o objeto de hash gerado.
        # .hexdigest() transforma o hash (que é binário) em uma string hexadecimal legível, ou seja, transforma em texto que pode ser mostrado na tela.

except KeyboardInterrupt:
    print('\n Progama encerrado pelo User....')