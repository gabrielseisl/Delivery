class Lista_produtos:
    def __init__(self, codigo_carrinho, quantidade, preco_unitario):
        self.codigo_carrinho = codigo_carrinho
        self.quantidade = quantidade
        self.preco_unitario = preco_unitario

lista1 = Lista_produtos("1", "2", "34 R$")


print(lista1.quantidade)