from modelo.coworking import *
from modelo.espaco import *
from modelo.reserva import *
import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtUiTools import QUiLoader
 
app = QApplication(sys.argv)
inicio = QUiLoader().load("telas/inicio.ui")
loader = QUiLoader 
inicio.show()

sys.exit(app.exec())

coworking = Coworking("Espaço Maker")

coworking.carregar_espacos()

# Criando espaços
mesa = Mesa("M01", "Mesa compartilhada", 10.0)

sala = SalaReuniao(
    "S01", "Sala Caatinga", 40.0, 8
)

# Cadastrando espaços
coworking.cadastrar_espaco(mesa)
coworking.cadastrar_espaco(sala)

# Criando reserva
reserva = Reserva(
    10, "01/12/2026 08:50", "Startup Raiz", "Pix"
)

# Adicionando espaços
reserva.adicionar_item(mesa, 3, 1)
reserva.adicionar_item(sala, 2, 5)

# Salvando reserva
coworking.salvar_reserva(reserva)

# Exibindo informações
print("Espaços:", coworking.listar_espacos())
print("Total da reserva:", reserva.total())
print("Faturamento:", coworking.total_faturado())
print("Quantidade de reservas:", coworking.qtd_reservas())