class Carrinho:
    def __init__(self, codigo_carrinho, data_criacao, status):
        self.codigo_carrinho = codigo_carrinho
        self.data_criacao = data_criacao
        self.status = status

carrinho1 =Carrinho("1", "29-04-2026", "vazio")


print(carrinho1.data_criacao)
