import getpass


def recebe_str(mensagem):
    while True:
        try:
            texto = input(mensagem).strip()
            if len(texto) >= 5:
                return texto
            print("Erro: O texto deve ter pelo menos 5 caracteres.")
        except Exception:
            print("Valor inválido!")


def recebe_senha(mensagem):
    while True:
        try:
            senha = getpass.getpass(mensagem)
            if len(senha) >= 5:
                return senha
            print("Erro: A senha deve ter pelo menos 5 caracteres.")
        except Exception:
            print("Valor inválido!")


def recebe_int(mensagem):
    while True:
        try:
            return int(input(mensagem).strip())
        except ValueError:
            print("Valor inválido! Digite apenas números inteiros.")


def recebe_float(mensagem):
    while True:
        try:
            numero = float(input(mensagem).strip().replace(",", "."))
            if numero < 0:
                print("Valor inválido! Digite um número maior ou igual a zero.")
                continue
            return numero
        except ValueError:
            print("Valor inválido! Digite apenas números.")