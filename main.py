class Livro:
    titulo = ""
    autor = ""
    ano = 0
    codigo = 0
    status = ""

# Função do Menu.
def menu():
    print("1. Cadastrar Livro")
    print("2. Consultar Livro")
    print("3. Alterar Dados")
    print("4. Remover Livro")
    print("5. Listar Todos")
    print("6. Realizar Empréstimo")
    print("7. Realizar Devolução")
    print("8. Sair")
    print("\n")

# Função para Cadastrar um livro.
def cadastrar(r):
    li = Livro()
    li.titulo = input("Título do livro: ")
    li.autor = input("Autor do livro: ")
    li.ano = int(input("Ano de lançamento: "))
    li.codigo = int(input("Código do livro: "))
    for procurar in r:
        if procurar.codigo == li.codigo:
            print("Livro já cadastrado.")
            print("\n")
            return
    li.status = int(input("Status (1 Para disponível, 2 para Emprestado): "))
    if li.status == 1:
        li.status = "Disponível"
    if li.status == 2:
        li.status = "Emprestado"
    r.append(li)
    print("\n")

# Função para procurar um Livro.
def consultar(k):
    pergunta = int(input("Quer consultar pelo Autor ou Código do livro? (1. Autor, 2. Código): "))
    if pergunta == 1:
        autor = input("Autor do Livro: ")
        encontrou = False
        # Adicionado uma variável como Falsa.
        for lista in k:
            if lista.autor == autor:
                encontrou = True
                # Caso o autor seja encontrado, a variável "Encontrou" se torna verdadeira (True).
                print("\n")
                print("Título:", lista.titulo)
                print("Autor:", lista.autor)
                print("Ano de publicação", lista.ano)
                print("Código:", lista.codigo)
                print("Status:", lista.status)
                print("\n")
        if encontrou == False:
            print("Autor não encontrado.")
            # Se o autor não for encontrado, "encontrou" permanece como "False".
            # Isso permite que a função verifique o fim da lista antes de executar o print.

    if pergunta ==2:
        codigo = int(input("Código do Livro: "))
        for procurador in k:
            if procurador.codigo == codigo:
                print("Livro encontrado!")
                print("\n")
                print("Título", procurador.titulo)
                print("Autor:", procurador.autor)
                print("Ano de publicação", procurador.ano)
                print("Código", procurador.codigo)
                print("Status:", procurador.status)
                print("\n")
                return

        print("Código não encontrado.")


# Função para Alterar os Dados de um livro.
def alterar_dados(j):
    codigo = int(input("Digite o código do livro: "))
    for procurador in j:
        if procurador.codigo == codigo:
            procurador.titulo = input("Novo título: ")
            procurador.autor = input("Novo autor: ")
            procurador.ano = int(input("Novo ano de lançamento: "))
            return
    print("Código não encontrado")

# Função para Remover um livro.
def remover(i):
    codigo = int(input("Código do livro que deseja remover: "))
    for procurar in i:
        if procurar.codigo ==codigo:
            i.remove(procurar)
            return

    print("Código não encontrado")
            
# Função para Listar Todos os livros.     
def listar_todos(r):
    # Foi útilizado IA para auxiliar neste trecho do programa (ChatGPT):
    for i in range(len(r)):
        for j in range(len(r) - 1):
            if r[j].titulo > r[j + 1].titulo:
                aux = r[j]
                r[j] = r[j + 1]
                r[j + 1] = aux
    # Fim do uso.
    for procurar in r:
        print("Título:", procurar.titulo)
        print("Ano:", procurar.ano)
        print()

# Função para Emprestar um livro.
def emprestimo(r):
    codigo = int(input("Digite o código do livro: "))
    for procurar in r:
        if procurar.codigo == codigo:
            if procurar.status == "Emprestado":
                print("Livro já emprestado.")
                print("\n")
            if procurar.status == "Disponível":
                emprestar = int(input("Deseja pegar este livro? (1. Sim, 2. Não): "))
                if emprestar == 1:
                    procurar.status = "Emprestado"
                if emprestar == 2:
                    print("Tenha um bom dia.")
                return
    print("Código não encontrado")

# Função para Devolver um livro.
def devolver(r):
    codigo = int(input("Digite o código do livro: "))
    for procurar in r:
        if procurar.codigo == codigo:
            if procurar.status == "Disponível":
                print("Este livro já foi devolvido.")
            if procurar.status == "Emprestado":
                devolucao = int(input("Deseja devolver este livro? (1. Sim, 2. Não): "))
                if devolucao == 1:
                    procurar.status = "Disponível"
                if devolucao == 2:
                    print("Tenha um bom dia.")
                return

    print("Código não encontrado")

# Vetor
biblioteca = []
while True:
    menu()
    n = int(input("Digite: "))

    if n == 8:
        break

    if n == 1:
        cadastrar(biblioteca)

    if n ==2:
        consultar(biblioteca)

    if n ==3:
        alterar_dados(biblioteca)

    if n ==4:
        remover(biblioteca)

    if n ==5:
        listar_todos(biblioteca)

    if n ==6:
        emprestimo(biblioteca)

    if n ==7:
        devolver(biblioteca)

# Uso de LLM (ChatGPT):
# Utilizado para auxiliar na implementação da ordenação por título
# Razão: Dificuldade e desorganização do código.
# Revisão do atendimento aos requisitos do trabalho.
# Razão: Garantir que nenhum detalhe passe despercebido.
# Todas as anotações foram enviadas para seu gmail.