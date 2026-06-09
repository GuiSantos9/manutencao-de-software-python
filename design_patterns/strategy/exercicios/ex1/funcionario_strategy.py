from desconto_strategy import DescontoStrategy

class FuncionarioStrategy(DescontoStrategy):
    def calcularDesconto(self,tipoCLiente, valorCompra) -> None:
        print(f"Desconto para funcionarios: {valorCompra * 0.20}")