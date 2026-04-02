import os

# b. Variáveis Globais
valor: int = 0
diretorio: str = '/tmp/exercicios'
arq: str = 'ex34.txt'

def mult(vlr, tab):
    # d. Variável local 'res' e retorno
    res = vlr * tab
    return res

def grava(c, rslt):
    # e. Procedimento grava com globais
    global diretorio, arq
    
    path_completo = os.path.join(diretorio, arq)
    file = tipo = enc = linha = "" # Variáveis locais solicitadas
    
    linha = str(rslt) + '\n'
    
    if os.path.exists(diretorio) and os.path.isdir(diretorio):
        # Só muda para 'a' (append) se o contador c for maior que 0
        tipo = 'w'
        if c > 0:
            tipo = 'a'
            
        with open(path_completo, tipo) as f:
            f.write(linha)

def main():
    # a. Criar pasta e permissão 744
    if not os.path.exists(diretorio):
        os.makedirs(diretorio)
    os.chmod(diretorio, 0o744)

    # c. Procedimento main
    global valor
    contador = 1
    result = 0
    
    valor = int(input("Tabuada de qual valor (1 a 10)? "))
    
    for i in range(10):
        # i começa em 0, então passamos i para a lógica do 'tipo' de gravação
        result = mult(valor, contador)
        grava(i, result)
        contador += 1
    
    print(f"Tabuada gravada em {diretorio}/{arq}")

if __name__ == "__main__":
    main()
