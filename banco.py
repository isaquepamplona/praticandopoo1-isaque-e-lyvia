class ContaBancaria:
    # Primeira atividade - Livros
    def __init__(self, titular, saldo, numero_conta):
        self.titular = titular
        self.saldo = 0
        self.numero_conta = numero_conta
    

    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            print(f"Depósito de R${valor:.2f} realizado com sucesso! ")
        else: 
            print ("Valor invalido para fazer o deposito")

    def sacar(self, valor):
        if valor > 0:
            if self.saldo >= valor:
                self.saldo -= valor
                print(f"Saque de R${valor:.2f} realizado com sucesso ")
            else:
                print("Valor inválido para o saque")
        else:
            print("Valor inválido para o saque")
    def consultar_saldo(self):
        print(f"Saldo atual: R${self.saldo:.2f}")

    def exibir_extrato(self):
        print("=== Extrato da conta ===")
        print(f"Titular: {self.titular}")
        print(f"Número da Conta: {self.numero_conta}")
        print(f"Saldo: R${self.saldo:.2f}")
        print("=========================")

conta1 = ContaBancaria("Lyvia Wendê", "12345-6")
conta1.depositar(500)
conta1.salar(200)
conta1.consultar_saldo()
conta1.exibir_extrato()




