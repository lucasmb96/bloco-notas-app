import os
import sys
# importar as variavas funções de funcoes.utils
from funcoes.utils import adicionar_nota 
from funcoes.utils import mostrar_notas
from funcoes.utils import apagar_notas
from funcoes.utils import pesquisar_nota

def menu(): # programa de menu para seleção da operação
        while True:
            print('Bloco de Notas')
            print('1. Adicionar nota')
            print('2. Mostar todas as notas')
            print('3. Apagar todas as notas')
            print('4. Pesquisar notas por palavra-chave')
            print('5. Sair')
            opcao = input("Escolha uma opção: ")
            if opcao == "1":
                adicionar_nota()
            elif opcao == "2":
                mostrar_notas()
            elif opcao == "3":
                apagar_notas()
            elif opcao == "4":
                pesquisar_nota()
            elif opcao == "5":
                print("A sair...")
                break
            else:
                print("Opção inválida.\n")


if __name__ == '__main__':
    menu()
