import textwrap


from typing import List, Optional, Tuple, Any

def menu() -> str:
    text = """\n
    ================ MENU ================
    [d]\tDepositar
    [s]\tSacar
    [e]\tExtrato
    [nc]\tNova conta
    [lc]\tListar contas
    [nu]\tNovo usuário
    [q]\tSair
    => """
    return input(textwrap.dedent(text))


def depositar(saldo: float, valor: float, extrato: str, /) -> Tuple[float, str]:
    if valor > 0:
        saldo += valor
        extrato += f"Depósito:\tR$ {valor:.2f}\n"
        print("\n=== Depósito realizado com sucesso! ===")
    else:
        print("\n@@@ Operação falhou! O valor informado é inválido. @@@")

    return saldo, extrato


def sacar(*, saldo: float, valor: float, extrato: str, limite: float, numero_saques: int, limite_saques: int) -> Tuple[float, str]:
    falta_saldo = valor > saldo
    limite_excedido = valor > limite
    saques_excedidos = numero_saques >= limite_saques

    if falta_saldo:
        print("\n@@@ Operação falhou! Você não tem saldo suficiente. @@@")

    elif limite_excedido:
        print("\n@@@ Operação falhou! O valor do saque excede o limite. @@@")

    elif saques_excedidos:
        print("\n@@@ Operação falhou! Número máximo de saques excedido. @@@")

    elif valor > 0:
        saldo -= valor
        extrato += f"Saque:\t\tR$ {valor:.2f}\n"
        numero_saques += 1
        print("\n=== Saque realizado com sucesso! ===")

    else:
        print("\n@@@ Operação falhou! O valor informado é inválido. @@@")

    return saldo, extrato


def exibir_extrato(saldo: float, /, *, extrato: str) -> None:
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo:\t\tR$ {saldo:.2f}")
    print("==========================================")


def criar_usuario(usuarios: List[dict]) -> None:
    cpf = input("Informe o CPF (somente número): ")
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print("\n@@@ Já existe usuário com esse CPF! @@@")
        return

    nome = input("Informe o nome completo: ")
    nascimento = input("Informe a data de nascimento (dd-mm-aaaa): ")
    endereco = input("Informe o endereço (logradouro, nro - bairro - cidade/sigla estado): ")

    usuarios.append({"nome": nome, "data_nascimento": nascimento, "cpf": cpf, "endereco": endereco})

    print("=== Usuário criado com sucesso! ===")


def filtrar_usuario(cpf: str, usuarios: List[dict]) -> Optional[dict]:
    return next((u for u in usuarios if u["cpf"] == cpf), None)


def criar_conta(agencia: str, numero_conta: int, usuarios: List[dict]) -> Optional[dict]:
    cpf = input("Informe o CPF do usuário: ")
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print("\n=== Conta criada com sucesso! ===")
        return {"agencia": agencia, "numero_conta": numero_conta, "usuario": usuario}

    print("\n@@@ Usuário não encontrado, fluxo de criação de conta encerrado! @@@")


def listar_contas(contas: List[dict]) -> None:
    for conta in contas:
        detalhes = f"""\
            Agência:\t{conta['agencia']}
            C/C:\t\t{conta['numero_conta']}
            Titular:\t{conta['usuario']['nome']}
        """
        print("=" * 100)
        print(textwrap.dedent(detalhes))


def main() -> None:
    LIMITE_SAQUES = 3
    AGENCIA = "0001"

    saldo = 0
    limite = 500
    extrato = ""
    numero_saques = 0
    usuarios = []
    contas = []

    while True:
        escolha = menu()

        if escolha == "d":
            valor = float(input("Informe o valor do depósito: "))
            saldo, extrato = depositar(saldo, valor, extrato)

        elif escolha == "s":
            valor = float(input("Informe o valor do saque: "))
            saldo, extrato = sacar(
                saldo=saldo,
                valor=valor,
                extrato=extrato,
                limite=limite,
                numero_saques=numero_saques,
                limite_saques=LIMITE_SAQUES,
            )

        elif escolha == "e":
            exibir_extrato(saldo, extrato=extrato)

        elif escolha == "nu":
            criar_usuario(usuarios)

        elif escolha == "nc":
            num_conta = len(contas) + 1
            nova_conta = criar_conta(AGENCIA, num_conta, usuarios)

            if nova_conta:
                contas.append(nova_conta)

        elif escolha == "lc":
            listar_contas(contas)

        elif escolha == "q":
            break

        else:
            print("Operação inválida, por favor selecione novamente a operação desejada.")


main()