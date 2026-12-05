import calculadora
import frete
import limpatela
import mod_inputs
import mod_msg


def recebe_opcao():
    while True:
        limpatela.limpar_tela()
        mod_msg.msg_inicial()
        mod_msg.msg_menu_principal2()
        opcao = mod_inputs.recebe_int("Digite uma opção do menu: ")

        match opcao:
            case 0:
                print("Saindo do programa...")
                break
            case 1:
                limpatela.limpar_tela()
                mod_msg.msg_inicial()
                calculadora.main()
            case 2:
                limpatela.limpar_tela()
                mod_msg.msg_inicial()
                frete.main()
            case _:
                print("Opção inválida! Escolha 1, 2 ou 0.")
                input("Pressione ENTER para continuar...")


def main():
    recebe_opcao()