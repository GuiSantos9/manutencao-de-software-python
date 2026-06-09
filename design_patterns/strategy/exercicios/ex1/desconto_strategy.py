from abc import ABC, abstractmethod

class DescontoStrategy(ABC):
    @abstractmethod
    def calcularDesconto(tipoCLiente, valorCompra) -> None:
        pass