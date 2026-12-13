
from modelo.coworking import Coworking
from modelo.espaco import Mesa, SalaReuniao
from modelo.reserva import Reserva
from modelo.excecoes import (
    EspacoDuplicadoError,
    CapacidadeExcedidaError,
    ReservaVaziaError
)


if __name__ == "__main__":

    print("=== TESTE DO COWORKING ===")

    # 1. Criando o coworking
    coworking = Coworking("Espaço Maker")
    print("Coworking criado!")

    # 2. Criando espaços
    mesa = Mesa("M01", "Mesa compartilhada", 10.0)
    sala = SalaReuniao("S01", "Sala Caatinga", 40.0, 8)

    print("Espaços criados!")

    # 3. Cadastrando espaços
    if mesa.get_codigo() not in coworking.espacos:
        coworking.cadastrar_espaco(mesa)

    if sala.get_codigo() not in coworking.espacos:
        coworking.cadastrar_espaco(sala)
    print("Espaços cadastrados!")

    # 4. Testando agregação
    print("\n=== ESPAÇOS CADASTRADOS ===")

    for espaco in coworking.listar_espacos():
        print(espaco)

    # 5. Testando exceção de espaço duplicado
    print("\n=== TESTE DE EXCEÇÃO ===")

    try:
        coworking.cadastrar_espaco(mesa)

    except EspacoDuplicadoError as erro:
        print("Exceção tratada:", erro)

    # 6. Criando uma reserva
    reserva = Reserva(
        1, "13/12/2026", "João", "Pix"
    )

    # 7. Adicionando itens à reserva
    reserva.adicionar_item(mesa, 3, 1)
    reserva.adicionar_item(sala, 2, 5)

    print("\n=== ITENS DA RESERVA ===")

    for item in reserva.itens:
        print(item)

    # 8. Testando o total
    print("\nTotal bruto:", reserva.total_bruto())
    print("Total final:", reserva.total())

    # 9. Testando capacidade da sala
    print("\n=== TESTE DE CAPACIDADE ===")

    try:
        sala.calcular_valor(2, 12)

    except CapacidadeExcedidaError as erro:
        print("Exceção tratada:", erro)

    # 10. Salvando a reserva
    coworking.salvar_reserva(reserva)

    print("\nReserva salva!")

    # 11. Testando faturamento
    print("Faturamento:", coworking.total_faturado())
    print("Quantidade de reservas:", coworking.qtd_reservas())

    print("\n=== FIM DOS TESTES ===")
