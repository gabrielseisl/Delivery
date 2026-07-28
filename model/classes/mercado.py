class Mercado:
    def __init__(self, cnpj, nome, endereco, contato):
        self.cnpj = cnpj
        self.nome = nome
        self.endereco= endereco
        self.contato = contato

mercado1 = Mercado("1321412", "mercado do carlos", "Rua 43", "491294122332")


print(mercado1.nome)