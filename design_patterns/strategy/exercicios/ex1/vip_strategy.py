from desconto_strategy import DescontoStrategy

class VIPStrategy(DescontoStrategy):
    def calcularDesconto(self, tipoCLiente, valorCompra) -> None:
        print(f"Desconto para pessoas VIPs: {valorCompra * 0.10}")