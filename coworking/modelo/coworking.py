
from modelo.excecoes import *
from modelo.espaco import *
from modelo.reserva import *


class Coworking:

    def __init__(self, nome_coworking):
        self.nome_coworking = nome_coworking
        self.espacos = {}
        self.reservas = []

        self.carregar_espacos()

    def cadastrar_espaco(self, espaco):

        codigo = espaco.get_codigo()

        if codigo in self.espacos:
            raise EspacoDuplicadoError(
                "Código já cadastrado!"
            )

        self.espacos[codigo] = espaco
        self.salvar_espacos()

    def buscar_espaco(self, codigo):

        if codigo not in self.espacos:
            raise EspacoNaoEncontradoError(
                "Código inexistente!"
            )

        return self.espacos[codigo]

    def remover_espaco(self, codigo):

        if codigo not in self.espacos:
            raise EspacoNaoEncontradoError(
                "Código inexistente!"
            )

        del self.espacos[codigo]
        self.salvar_espacos()

    def listar_espacos(self):

        return list(self.espacos.values())

    def buscar_por_nome(self, texto):

        texto = texto.lower()

        encontrados = []

        for espaco in self.espacos.values():

            if texto in espaco.get_nome().lower():
                encontrados.append(espaco)

        return encontrados

    def nova_reserva(self, qtd_reservas):

        return qtd_reservas + 1

    def registrar_reserva(self, reserva):

        if len(reserva.itens) == 0:
            raise ReservaVaziaError(
                "Não é possível registrar uma reserva vazia!"
            )

        self.reservas.append(reserva)
        self.salvar_reserva(reserva)

    def total_faturado(self):

        total = 0

        try:
            with open(
                "reservas.txt",
                "r",
                encoding="utf-8"
            ) as arquivo:

                for linha in arquivo:

                    if linha.strip():
                        dados = linha.strip().split(":")
                        total += float(dados[4])

        except FileNotFoundError:
            return 0

        return total

    def qtd_reservas(self):

        try:
            with open(
                "reservas.txt",
                "r",
                encoding="utf-8"
            ) as arquivo:

                return sum(
                    1 for linha in arquivo
                    if linha.strip()
                )

        except FileNotFoundError:
            return 0

    def salvar_espacos(self):

        with open(
            "espacos.txt",
            "w",
            encoding="utf-8"
        ) as arquivo:

            for espaco in self.espacos.values():

                arquivo.write(
                    espaco.para_linha() + "\n"
                )

    def carregar_espacos(self):

        ignorados = 0

        try:
            with open(
                "espacos.txt",
                "r",
                encoding="utf-8"
            ) as arquivo:

                for linha in arquivo:

                    try:
                        dados = linha.strip().split(":")

                        codigo = dados[0]
                        nome = dados[1]
                        preco = float(dados[2])
                        tipo = dados[3]

                        if codigo in self.espacos:
                            ignorados += 1
                            continue

                        if tipo == "mesa":

                            espaco = Mesa(
                                codigo,
                                nome,
                                preco
                            )

                        elif tipo == "sala":

                            capacidade = int(dados[4])

                            espaco = SalaReuniao(
                                codigo,
                                nome,
                                preco,
                                capacidade
                            )

                        else:
                            ignorados += 1
                            continue

                        self.espacos[codigo] = espaco

                    except (ValueError, IndexError):
                        ignorados += 1

        except FileNotFoundError:
            return

        print("Linhas ignoradas:", ignorados)

    def salvar_reserva(self, reserva):

        with open(
            "reservas.txt",
            "a",
            encoding="utf-8"
        ) as arquivo:

            arquivo.write(
                reserva.para_linha() + "\n"
            )