class ContaSegura:
    def __init__(self, saldo_inicial):
        self.__saldo = saldo_inicial

    @property
    def saldo(self):
        return self.__saldo
    def sacar(self, valor):
        if valor <= 0:
            raise ValueError("O valor deve ser positivo.")
        if valor > self.__saldo:
            raise ValueError("Saldo insuficiente.")
        self.__saldo -= valor

conta = ContaSegura(300) # Meu saldo
conta.sacar(100) # 0K -> saldo vira 200
print(conta.saldo) # 200