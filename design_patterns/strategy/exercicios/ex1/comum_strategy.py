from desconto_strategy import DescontoStrategy

class ComumStrategy(DescontoStrategy):
    def calcularDesconto(self, tipoCLiente, valorCompra) -> None:
        print(f"Desconto para pessoas comuns: {valorCompra * 0.05}")