import mod_inputs
import mod_msg
import menu_principal

USUARIO = "JULIO"
SENHA = "123456"


def valida_usuario(usuario_esperado):
    while True:
        usuario = mod_inputs.recebe_str("Digite seu usuário: ").upper()
        if usuario == usuario_esperado:
            return usuario
        print("Erro: Usuário incorreto! Tente novamente.\n")


def valida_senha(senha_esperada):
    while True:
        senha = mod_inputs.recebe_senha("Digite sua senha: ")
        if senha == senha_esperada:
            return senha
        print("Erro: Senha incorreta! Tente novamente.\n")


def main():
    mod_msg.msg_login_ini()
    usuario_validado = valida_usuario(USUARIO)
    valida_senha(SENHA)
    print(f"\nSucesso! Bem-vindo, {usuario_validado}!")
    menu_principal.main()