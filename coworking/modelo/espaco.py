
from abc import ABC, abstractmethod
from modelo.excecoes import *


class Espaco(ABC):

    def __init__(self, codigo, nome, preco_hora):
        self.__codigo = codigo
        self.__nome = nome
        self.__preco_hora = 0

        self.set_preco_hora(preco_hora)

    def get_codigo(self):
        return self.__codigo

    def get_nome(self):
        return self.__nome

    def get_preco_hora(self):
        return self.__preco_hora

    def set_preco_hora(self, novo):
        if (
            not isinstance(novo, (int, float))
            or isinstance(novo, bool)
            or novo <= 0
        ):
            raise ValorInvalidoError("Preço inválido!")

        self.__preco_hora = novo

    @abstractmethod
    def calcular_valor(self, horas, pessoas):
        pass

    @abstractmethod
    def tipo(self):
        pass

    def para_linha(self):
        return (
            f"{self.__codigo}:"
            f"{self.__nome}:"
            f"{self.__preco_hora}"
        )

    def __str__(self):
        return (
            f"Código: {self.__codigo} | "
            f"Nome: {self.__nome} | "
            f"Preço por hora: R$ {self.__preco_hora:.2f}"
        )


class Mesa(Espaco):

    def calcular_valor(self, horas, pessoas):

        if (
            not isinstance(horas, int)
            or isinstance(horas, bool)
            or horas < 1
        ):
            raise QuantidadeInvalidaError(
                "As horas devem ser um número inteiro maior ou igual a 1!"
            )

        if pessoas != 1:
            raise CapacidadeExcedidaError(
                "A mesa permite apenas uma pessoa!"
            )

        return self.get_preco_hora() * horas

    def tipo(self):
        return "mesa"

    def para_linha(self):
        return super().para_linha() + ":mesa"


class SalaReuniao(Espaco):

    MINIMO_HORAS = 2

    def __init__(self, codigo, nome, preco_hora, capacidade):
        super().__init__(codigo, nome, preco_hora)

        if (
            not isinstance(capacidade, int)
            or isinstance(capacidade, bool)
            or capacidade < 1
        ):
            raise ValorInvalidoError("Capacidade inválida!")

        self.__capacidade = capacidade

    def get_capacidade(self):
        return self.__capacidade

    def calcular_valor(self, horas, pessoas):

        if (
            not isinstance(horas, int)
            or isinstance(horas, bool)
            or horas < self.MINIMO_HORAS
        ):
            raise QuantidadeInvalidaError(
                "A sala exige no mínimo 2 horas inteiras!"
            )

        if (
            not isinstance(pessoas, int)
            or isinstance(pessoas, bool)
            or pessoas < 1
        ):
            raise QuantidadeInvalidaError(
                "Quantidade de pessoas inválida!"
            )

        if pessoas > self.__capacidade:
            raise CapacidadeExcedidaError(
                "Capacidade excedida!"
            )

        return self.get_preco_hora() * horas

    def tipo(self):
        return "sala"

    def para_linha(self):
        return (
            super().para_linha()
            + f":sala:{self.__capacidade}"
        )