import json

class Conta_Bancaria:
    def __init__(self, nome, agencia, numero_conta, senha, saldo=0, historico=None):
        self.nome = nome
        self.agencia = agencia
        self.numero_conta = numero_conta
        self.senha = senha
        self.saldo = saldo
        self.historico = historico if historico else []

    def to_dict(self):
        return {
            "nome": self.nome,
            "agencia": self.agencia,
            "numero_conta": self.numero_conta,
            "senha": self.senha,
            "saldo": self.saldo,
            "historico": self.historico
        }

    def ver_dados(self):
        print(f"\nTitular: {self.nome}")
        print(f"Agência: {self.agencia}")
        print(f"Conta: {self.numero_conta}")
        print(f"Saldo: R${self.saldo}")

    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            self.historico.append(f"Depósito: +R${valor}")
            salvar_dados()
            print("Depósito realizado!")
        else:
            print("Valor inválido!")

    def sacar(self, valor, senha):
        if senha != self.senha:
            print("Senha inválida!")
            return

        if valor <= 0:
            print("Valor inválido!")
            return

        if valor <= self.saldo:
            self.saldo -= valor
            self.historico.append(f"Saque: -R${valor}")
            salvar_dados()
            print("Saque realizado!")
        else:
            print("Saldo insuficiente!")

    def transferir(self, destino, valor, senha):
        if senha != self.senha:
            print("Senha inválida!")
            return

        if valor <= 0:
            print("Valor inválido!")
            return

        if valor <= self.saldo:
            self.saldo -= valor
            destino.saldo += valor

            self.historico.append(f"Transferência enviada: -R${valor} para {destino.nome}")
            destino.historico.append(f"Transferência recebida: +R${valor} de {self.nome}")

            salvar_dados()
            print("Transferência realizada!")
        else:
            print("Saldo insuficiente!")

    def ver_historico(self):
        print("\nHistórico:")
        for item in self.historico:
            print("-", item)


# ==========================
# BANCO DE DADOS (JSON)
# ==========================

ARQUIVO = "contas.json"

def salvar_dados():
    with open(ARQUIVO, "w") as f:
        json.dump([c.to_dict() for c in contas], f, indent=4)


def carregar_dados():
    try:
        with open(ARQUIVO, "r") as f:
            dados = json.load(f)
            return [Conta_Bancaria(**c) for c in dados]
    except FileNotFoundError:
        return []


# ==========================
# SISTEMA
# ==========================

contas = carregar_dados()


def criar_conta():
    print("\n=== Criar Conta ===")
    nome = input("Nome: ")
    agencia = input("Agência: ")
    numero = input("Número da conta: ")

    # evitar conta duplicada
    if buscar_conta(numero):
        print("Conta já existe!")
        return

    senha = input("Senha: ")
    saldo = float(input("Saldo inicial: "))

    conta = Conta_Bancaria(nome, agencia, numero, senha, saldo)
    contas.append(conta)
    salvar_dados()

    print("Conta criada com sucesso!")


def buscar_conta(numero):
    for c in contas:
        if c.numero_conta == numero:
            return c
    return None


def login():
    print("\n=== Login ===")
    numero = input("Número da conta: ")
    senha = input("Senha: ")

    conta = buscar_conta(numero)

    if conta and conta.senha == senha:
        print(f"Bem-vindo, {conta.nome}!")
        menu_conta(conta)
    else:
        print("Conta ou senha inválida!")


def menu_conta(conta):
    while True:
        print(f"\n=== Conta de {conta.nome} ===")
        print("1 - Depositar")
        print("2 - Sacar")
        print("3 - Transferir")
        print("4 - Ver saldo")
        print("5 - Histórico")
        print("6 - Sair")

        op = input("Escolha: ")

        if op == "1":
            valor = float(input("Valor: "))
            conta.depositar(valor)

        elif op == "2":
            valor = float(input("Valor: "))
            senha = input("Senha: ")
            conta.sacar(valor, senha)

        elif op == "3":
            numero_destino = input("Conta destino: ")
            destino = buscar_conta(numero_destino)

            if destino:
                valor = float(input("Valor: "))
                senha = input("Senha: ")
                conta.transferir(destino, valor, senha)
            else:
                print("Conta destino não encontrada!")

        elif op == "4":
            conta.ver_dados()

        elif op == "5":
            conta.ver_historico()

        elif op == "6":
            break

        else:
            print("Opção inválida!")


# ==========================
# MENU PRINCIPAL
# ==========================

while True:
    print("\n=== BANCO LL ===")
    print("1 - Criar conta")
    print("2 - Login")
    print("3 - Sair")

    op = input("Escolha: ")

    if op == "1":
        criar_conta()

    elif op == "2":
        login()

    elif op == "3":
        print("Sistema encerrado!")
        break

    else:
        print("Opção inválida!")