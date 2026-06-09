class Cliente:
    def __init__(self, tipoCliente:str, valorCompra: float):
        self.__tipoCliente = tipoCliente
        self.__valorCompra = valorCompra

    def get_tipoCliente(self):
        return self.__tipoCliente 

    def set_tipoCliente(self, tipoCliente):
        self.__tipoCliente = tipoCliente

    def get_valorCompra(self):
        return self.__valorCompra

    def set_valorCompra(self,valorCompra):
        self.__valorCompra = valorCompra