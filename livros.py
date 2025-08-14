class Livros:
    # Primeira atividade - Livros
    def __init__(self, titulo, autor, numeros_pag):
        self.titulo = titulo
        self.autor = autor
        self.numeros_pag = numeros_pag
        self.pag_atual = 0

    def abrir_livro(self):
        self.pag_atual = 1

    def ler_paginas(self, quantidade):
        if self.pag_atual + quantidade <= self.numeros_pag:
            self.pag_atual += quantidade
        else:
            self.pag_atual = self.numeros_pag  # não passa do fim

    def exibir_progresso(self):
        lidas = self.pag_atual
        faltantes = self.numeros_pag - self.pag_atual
        print(f"Você leu {lidas} páginas e faltam {faltantes} para acabar.")


# Teste (vem DEPOIS da classe)
livro1 = Livros("O Pequeno Príncipe", "Antoine de Saint-Exupéry", 97)
livro1.abrir_livro()
livro1.ler_paginas(20)
livro1.exibir_progresso()