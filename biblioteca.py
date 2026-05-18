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

    def buscar(self, titulo):
        encontrou = False
        for livro in self.livros:
            if livro.titulo.lower() == titulo.lower():
                print(livro)
                encontrou = True
        if not encontrou:
            print('Titulo não encontrado no Sistema!')
    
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


'''
b1 = Biblioteca()
livro01 = Livro('111','O que há no fim do tunel', 'Daniel Marlon', 'Suspense', '21-12-2017')
livro02 = Livro('222','Corrida Maluca', 'Ronald Lesser', 'Cartoon', '04-08-1999')
livro03 = Livro('333','Turma da mônica', 'Mauricio de Sousa', 'Cartoon', '14-02-2004')
livro04 = Livro('444','Código Limpo', 'Lewis David', 'Programação', '28-11-2012')
livro05 = Livro('555','Formula 1', 'Donald Oscar', 'Corrida', '15-03-2019')
b1.listar()
b1.cadastrar(livro01)
b1.cadastrar(livro02)
b1.cadastrar(livro03)
b1.cadastrar(livro04)
b1.cadastrar(livro05)
b1.listar()
print()
print('Buscando Titulos:')
b1.buscar(input('Digite o Titulo do livro: '))
print()
b1.listar()
b1.excluir(livro02)
b1.listar()
print()
b1.editar(livro01)
b1.listar()
'''
ini = True
while ini:
    biblioteca = Biblioteca()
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
    print('5 - SAIR DA BIBLIOTECA VIRTUAL')
    print('=================================')
    menu = int(input('ESCOLHA UMA DAS OPÇÕES: '))
    



        