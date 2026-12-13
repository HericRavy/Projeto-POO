from abc import ABC, abstractmethod


class Coworking:

    def __init__(self, nome_coworking):
        self.nome_coworking = nome_coworking
        self.espacos = {}
        self.reservas = []

    def cadastrar_espaco(self, espaco):
        pass

    def buscar_espaco(self, codigo):
        pass

    def remover_espaco(self, codigo):
        pass

    def listar_espacos(self):
        pass

    def buscar_por_nome(self, texto):
        pass

    def nova_reserva(self, qtd_reservas):
        pass

    def registrar_reserva(self, reserva):
        pass

    def total_faturado(self):
        pass

    def salvar_espacos(self):
        pass

    def carregar_espacos(self):
        pass

    def salvar_reserva(self, reserva):
        pass


class Reserva:

    FORMAS_PAGAMENTO = ()

    def __init__(self, numero, data, cliente, forma_pagamento):
        self.numero = numero
        self.data = data
        self.cliente = cliente
        self.forma_pagamento = forma_pagamento
        self.itens = []

    def adicionar_item(self, e, h, pessoas):
        pass

    def remover_item(self, posicao):
        pass

    def definir_pagamento(self, forma):
        pass

    def total_bruto(self):
        pass

    def desconto(self):
        pass

    def total(self):
        pass

    def para_linha(self):
        pass


class ItemReserva:

    def __init__(self, espaco, horas, pessoas):
        self.espaco = espaco
        self.horas = horas
        self.pessoas = pessoas

    def subtotal(self):
        pass

    def __str__(self):
        pass


class Espaco(ABC):

    def __init__(self, codigo, nome, preco_hora):
        self.__codigo = codigo
        self.__nome = nome
        self.__preco_hora = preco_hora

    def get_codigo(self):
        pass

    def get_nome(self):
        pass

    def get_preco_hora(self):
        pass

    def set_preco_hora(self, novo):
        pass

    @abstractmethod
    def calcular_valor(self, horas, pessoas):
        pass

    @abstractmethod
    def tipo(self):
        pass

    def para_linha(self):
        pass

    def __str__(self):
        pass


class Mesa(Espaco):

    def calcular_valor(self, horas, pessoas):
        pass

    def tipo(self):
        pass


class SalaReuniao(Espaco):

    MINIMO_HORAS = 2

    def __init__(self, codigo, nome, preco_hora, capacidade):
        super().__init__(codigo, nome, preco_hora)
        self.__capacidade = capacidade

    def calcular_valor(self, horas, pessoas):
        pass

    def tipo(self):
        pass
