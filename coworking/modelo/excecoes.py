
class CoworkingError(Exception):
    pass


class ValorInvalidoError(CoworkingError):
    pass


class QuantidadeInvalidaError(CoworkingError):
    pass


class CapacidadeExcedidaError(CoworkingError):
    pass


class EspacoDuplicadoError(CoworkingError):
    pass


class EspacoNaoEncontradoError(CoworkingError):
    pass


class ReservaVaziaError(CoworkingError):
    pass
