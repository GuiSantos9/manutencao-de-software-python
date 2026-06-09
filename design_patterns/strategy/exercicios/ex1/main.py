from typing import Optional

from cliente import Cliente
from desconto_strategy import DescontoStrategy
from comum_strategy import ComumStrategy
from funcionario_strategy import FuncionarioStrategy
from vip_strategy import VIPStrategy

cliente = Cliente("Funcionario", 200.00)

tipoCliente: str = input("Digite o tipo de cliente (COMUM, FUNCIONARIO, VIP): ").upper()
valorCompra: float = float(input("Digite o valor da compra: "))

estrategias: dict[str, DescontoStrategy] = {
    "COMUM": ComumStrategy(),
    "FUNCIONARIO": FuncionarioStrategy(),
    "VIP": VIPStrategy(),
}

desconto_strategy: Optional[DescontoStrategy] = estrategias.get(tipoCliente)

if desconto_strategy is not None:
    desconto_strategy.calcularDesconto(tipoCliente, valorCompra)