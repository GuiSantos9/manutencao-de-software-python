from cliente import Cliente
from desconto_strategy import DescontoStrategy

class ClienteService:
    def finalizar(cliente: Cliente, descontroStrategy: DescontoStrategy):
        if descontroStrategy == None:
            print("Desconto Inválido!")
        
        descontroStrategy.calcularDesconto(cliente.get_tipoCliente,
        cliente.get_valorCompra)