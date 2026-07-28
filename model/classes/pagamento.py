class Pagamento:
    def __init__(self, id_pagamento, tipo_pagamento, valor, status_pagamento, data_pagamento, nota_fiscal):
        self.id_pagamento = id_pagamento
        self.tipo_pagamento = tipo_pagamento
        self.valor= valor
        self.status_pagamento = status_pagamento
        self.data_pagamento = data_pagamento
        self.nota_fiscal = nota_fiscal

pagamento1 = Pagamento("1", "pix", "22R$", "aprovado", "22-04-2026", "1245")


print(pagamento1.valor)