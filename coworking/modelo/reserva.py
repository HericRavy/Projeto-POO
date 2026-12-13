
from modelo.espaco import Espaco
from modelo.excecoes import *


class Reserva:

    FORMAS_PAGAMENTO = ("pix", "cartao", "dinheiro")

    def __init__(self, numero, data, cliente, forma_pagamento):
        self.numero = numero
        self.data = data
        self.cliente = cliente
        self.forma_pagamento = None
        self.itens = []

        self.definir_pagamento(forma_pagamento)

    def adicionar_item(self, e, h, pessoas):

        item = ItemReserva(e, h, pessoas)

        self.itens.append(item)

    def remover_item(self, posicao):

        if (
            not isinstance(posicao, int)
            or isinstance(posicao, bool)
            or posicao < 0
            or posicao >= len(self.itens)
        ):
            raise ValorInvalidoError("Posição inválida!")

        return self.itens.pop(posicao)

    def definir_pagamento(self, forma):

        if isinstance(forma, str):
            forma = forma.lower().strip()

        if forma not in self.FORMAS_PAGAMENTO:
            raise ValorInvalidoError("Pagamento inválido!")

        self.forma_pagamento = forma

    def total_bruto(self):

        return sum(
            item.subtotal()
            for item in self.itens
        )

    def desconto(self):

        if self.forma_pagamento == "pix":
            return self.total_bruto() * 0.05

        return 0

    def total(self):

        if len(self.itens) == 0:
            raise ReservaVaziaError("Reserva sem espaços!")

        return self.total_bruto() - self.desconto()

    def para_linha(self):

        return (
            f"{self.numero}:"
            f"{self.data}:"
            f"{self.cliente}:"
            f"{self.forma_pagamento}:"
            f"{self.total():.2f}:"
            f"{len(self.itens)}"
        )


class ItemReserva:

    def __init__(self, espaco, horas, pessoas):

        if not isinstance(espaco, Espaco):
            raise ValorInvalidoError("Espaço inválido!")

        self.espaco = espaco
        self.horas = horas
        self.pessoas = pessoas

        # Valida horas e pessoas através do espaço.
        self.espaco.calcular_valor(
            self.horas,
            self.pessoas
        )

    def subtotal(self):

        return self.espaco.calcular_valor(
            self.horas,
            self.pessoas
        )

    def __str__(self):

        return (
            f"Espaço: {self.espaco.get_nome()} | "
            f"Horas: {self.horas} | "
            f"Pessoas: {self.pessoas} | "
            f"Subtotal: R$ {self.subtotal():.2f}"
        )