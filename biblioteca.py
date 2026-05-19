class Livro:
    contador = 1
    def __init__(self, isbn, titulo, autor, categoria, publicacao):
        self.id = Livro.contador
        Livro.contador += 1
        self.isbn = isbn
        self.titulo = titulo
        self.autor = autor
        self.categoria = categoria
        self.publicacao = publicacao
    
    def __str__(self):
        return f'ID: {self.id} | ISBN: {self.isbn} | {self.titulo} - {self.autor} - {self.categoria} - {self.publicacao}'

class Biblioteca:
    def __init__(self):
        self.livros = []

    def cadastrar(self, livro):
        self.livros.append(livro)

    def listar(self):
        if not self.livros: # a lista retorna false caso esteja vazia.
            print('A biblioteca está vazia!')
        else:
            for livro in self.livros:
                print(livro)

    def buscar_t(self, titulo):
        for livro in self.livros:
            if livro.titulo.lower() == titulo.lower():
                return livro
        return None

    def buscar_i(self, isbn):
        for livro in self.livros:
            if livro.isbn.lower() == isbn.lower():
                return livro
        return None

    def buscar_id(self, id_livro):
        for livro in self.livros:  
            if livro.id == id_livro:
                return livro
        return None

    def excluir(self, livro):
        if livro in self.livros:
            print(f'O Livro {livro} foi Excluido com sucesso.')
            self.livros.remove(livro)

    def editar(self, livro):
        print('Que informação deseja Editar?')
        print('1 - ISBN')
        print('2 - Título')
        print('3 - Autor')
        print('4 - Categoria')
        print('5 - Publicação')
        try:
            op = int(input('Selecione uma das opções acima: '))
            match op:
                case 1:
                    livro.isbn = input('Digite o novo ISBN: ')
                case 2:
                    livro.titulo = input('Digite o novo título: ')
                case 3:
                    livro.autor = input('Digite o novo Autor: ')
                case 4:
                    livro.categoria = input('Digite a nova Categoria: ')
                case 5:
                    livro.publicacao = input('Digite a nova data de Publicação (DD-MM-AAAA): ')
                case _:
                    print('Valor Digitado Invalido')
        except ValueError:
            print('Valor Digitado Invalido')
            return

ini = True
biblioteca = Biblioteca()
while ini:
    print('=================================')
    print('BIBLIOTECA VIRTUAL')
    print('=================================')
    print('>>>>>  O QUE DESEJA FAZER?  <<<<<')
    print('=================================')
    print('1 - CADASTRAR LIVRO')
    print('2 - LISTAR LIVROS')
    print('3 - BUSCAR LIVRO')
    print('4 - EDITAR LIVRO')
    print('5 - EXCLUIR LIVRO')
    print('6 - SAIR DA BIBLIOTECA VIRTUAL')
    print('=================================')
    try:
        menu = int(input('ESCOLHA UMA DAS OPÇÕES: '))
        match menu:
            case 1:
                isbn = input('Digite o ISBN do livro: ')
                titulo = input('Digite o Título do livro: ')
                autor = input('Digite o nome e sobrenome do Autor do livro: ')
                categoria = input('Digite a categoria do livro: ')
                publicacao = input('Digite a data de Publicação do livro: ')
                livro = Livro(isbn, titulo, autor, categoria, publicacao)
                biblioteca.cadastrar(livro)
            case 2:
                biblioteca.listar()
            case 3:
                print('=================================')
                print('DESEJA BUSCAR POR:')
                print('1 - Título')
                print('2 - ISBN')
                print('=================================')
                try:
                    res = int(input('SELECIONE UMA DAS OPÇÕES: '))
                    match res:
                        case 1:
                            livro = biblioteca.buscar_t(input('Digite o Título do Livro: '))
                            if livro:
                                print(livro)
                            else:
                                print("Livro não encontrado")
                        case 2:
                            livro = biblioteca.buscar_i(input('Digite o ISBN do Livro: '))
                            if livro:
                                print(livro)
                            else:
                                print("Livro não encontrado")
                        case _:
                            print('Opção invalida!')
                except ValueError:
                    print('Valor Digitado Invalido!')
            case 4:
                biblioteca.listar()
                livro = biblioteca.buscar_id(int(input('Digite o id do Livro que deseja editar: ')))
                if livro:
                    biblioteca.editar(livro)
                else:
                    print('Livro não encontrado')
            case 5:
                biblioteca.listar()
                livro = biblioteca.buscar_id(int(input('Digite o id do Livro que deseja excluir: ')))
                if livro:
                    biblioteca.excluir(livro)
                else:
                    print('Livro não encontrado')
            case 6:
                print('SAINDO DA BILBIOTECA VIRTUAL...')
                ini = False
            case _:
                print('OPÇÃO INVALIDA!')
    except ValueError:
        print('Valor inválido!')
