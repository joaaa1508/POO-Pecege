#crie uma classe para gerenciar os itens do pedido (SRP)
#crie uma classe para processar pagamentos que dependa de uma abstração (estrategiadepagamento)(OCP,DIP)
#crie uma classe para enviar notificações que dependa de uma abstração (notificador)(DIP)
#orquestre tudo a partir de uma classe de serviço ou de um script principal.



class Pedido:
    def __init__(self):
        self.itens = []
        self.status = "aberto"

    def adicionar_item(self, nome, preco):
        self.itens.append({"nome": nome, "preco": preco})

    def calcular_total(self):
        total = 0
        for item in self.itens:
            total += item['preco']
        return total

    def processar_pagamento(self, tipo_pagamento="cartao"):
        total = self.calcular_total()
        if tipo_pagamento == "cartao":
            print(f"Processando pagamento de R${total} no cartão de crédito...")
            self.status = "pago"
        elif tipo_pagamento == "boleto":
            print(f"Gerando boleto no valor de R${total}...")
            self.status = "aguardando_pagamento"
        else:
            print("Método de pagamento não suportado.")

    def enviar_notificacao_email(self):
        if self.status == "pago":
            print("Enviando e-mail de confirmação de pagamento...")