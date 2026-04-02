import os

# b. Variáveis Globais
nome: str = ''
nota1 = nota2 = nota3 = nota4 = valor_media = 0.0
diretorio: str = '/tmp/exercicios'
arq: str = 'ex21.txt'

def med(n1, n2, n3, n4):
    # e. Variável local media e retorno
    media: float = (n1 + n2 + n3 + n4) / 4
    return media

def escreveArq(caminho, arquivo, linha_arq):
    # g. Função de escrita no SO
    file = tipo = enc = ""
    path_final = os.path.join(caminho, arquivo)
    
    if os.path.exists(caminho) and os.path.isdir(caminho):
        # Define 'w' se não existe, 'a' se já existe
        tipo = 'a' if os.path.exists(path_final) else 'w'
            
        with open(path_final, tipo) as f:
            f.write(linha_arq)

def cadastro(nm, nt1, nt2, nt3, nt4, vlr_med):
    # f. Procedimento de montagem da linha
    global diretorio, arq
    linha = f"{nm};{str(nt1)};{str(nt2)};{str(nt3)};{str(nt4)};{str(vlr_med)}\n"
    escreveArq(diretorio, arq, linha)

def entrada():
    # d. Entrada usando as globais
    global nome, nota1, nota2, nota3, nota4, valor_media
    
    print("\n--- Entrada de Dados ---")
    nome = input("Nome do aluno: ")
    nota1 = float(input("Nota 1: "))
    nota2 = float(input("Nota 2: "))
    nota3 = float(input("Nota 3: "))
    nota4 = float(input("Nota 4: "))
    
    valor_media = med(nota1, nota2, nota3, nota4)
    print(f"Média de {nome}: {valor_media}")
    
    cadastro(nome, nota1, nota2, nota3, nota4, valor_media)

def main():
    # a. Criar pasta e permissão 744
    if not os.path.exists(diretorio):
        os.makedirs(diretorio)
    os.chmod(diretorio, 0o744)

    # c. Loop de 5 vezes
    contador_local = 0
    while contador_local < 5:
        entrada()
        contador_local += 1
    
    print(f"\nCadastro de 5 alunos finalizado em {diretorio}/{arq}")

if __name__ == "__main__":
    main()
