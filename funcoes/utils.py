import os
from pathlib import Path

# criar ficheiro .txt para gardar notas
notas = Path(r'C:\Users\9cud79\Desktop\aulas-python\projetos\bloco-notas-app\notas.txt')

def adicionar_nota(): # funcao de adicionar notas
    nota = input("Digite sua nota: ")
    with open(notas, "a", encoding="utf-8") as f:
        f.write(nota + "\n")
    print("Nota adicionada\n")

def mostrar_notas(): # funcao para mostrar todas as notas
    if not os.path.exists(notas):
        print("Nenhuma nota encontrada.\n")
        return
    
    print("\nSuas notas:")
    with open(notas, "r", encoding="utf-8") as f:
        linhas = f.readlines()
        if linhas:
            for i, nota in enumerate(linhas, start=1):
                print(f"{i}. {nota.strip()}")
        else:
            print("Nenhuma nota gravada.\n")

def apagar_notas(): # funcao para apagar todas as notas
    if os.path.exists(notas):
        open(notas, "w").close()
        print("Todas as notas foram apagadas.\n")
    else:
        print("Nenhum arquivo encontrado para apagar.\n")

def pesquisar_nota(): # funcao para pesquisar nas notas a palavra chave
    palavra = input("Digite a palavra-chave: ").lower()
    if not os.path.exists(notas):
        print("Nenhuma nota encontrada.\n")
        return
    
    with open(notas, "r", encoding="utf-8") as f:
        resultados = [linha.strip() for linha in f if palavra in linha.lower()]

    if resultados:
        print("\nResultados encontrados:")
        for nota in resultados:
            print(f"- {nota}")
    else:
        print("Nenhuma nota corresponde à pesquisa.\n")