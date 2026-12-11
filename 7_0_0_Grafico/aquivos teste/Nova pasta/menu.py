import customtkinter as ctk
import calculadora_gui
import frete_gui


def abrir_menu(janela_principal):
    janela_principal.withdraw()

    nova_menu = ctk.CTkToplevel(janela_principal)
    nova_menu.geometry("620x460")
    nova_menu.title("Sistema Cota-Fretes — Menu Principal")
    nova_menu.grab_set()

    def voltar_login():
        nova_menu.grab_release()
        nova_menu.destroy()
        janela_principal.deiconify()

    def encerrar_sistema():
        nova_menu.destroy()
        janela_principal.destroy()

    nova_menu.protocol("WM_DELETE_WINDOW", encerrar_sistema)

    label_bem_vindo = ctk.CTkLabel(
        nova_menu,
        text="MENU PRINCIPAL",
        font=("Roboto", 22, "bold"),
    )
    label_bem_vindo.pack(pady=(24, 6))

    subtitulo = ctk.CTkLabel(
        nova_menu,
        text="Escolha uma ferramenta para continuar",
        font=("Roboto", 13),
        text_color="gray70",
    )
    subtitulo.pack(pady=(0, 18))

    btn_calc = ctk.CTkButton(
        nova_menu,
        text="Calculadora",
        font=("Roboto", 15, "bold"),
        width=280,
        height=46,
        command=lambda: calculadora_gui.abrir_calculadora(nova_menu),
    )
    btn_calc.pack(pady=8)

    btn_frete = ctk.CTkButton(
        nova_menu,
        text="Calcula Frete",
        font=("Roboto", 15, "bold"),
        width=280,
        height=46,
        fg_color="#1f6aa5",
        hover_color="#144870",
        command=lambda: frete_gui.abrir_frete(nova_menu),
    )
    btn_frete.pack(pady=8)

    btn_voltar = ctk.CTkButton(
        nova_menu,
        text="Voltar ao Login",
        font=("Roboto", 14, "bold"),
        width=280,
        height=42,
        fg_color="#4a4d52",
        hover_color="#323438",
        command=voltar_login,
    )
    btn_voltar.pack(pady=(16, 8))

    btn_sair = ctk.CTkButton(
        nova_menu,
        text="Sair do Sistema",
        font=("Roboto", 14, "bold"),
        width=280,
        height=42,
        fg_color="#c62828",
        hover_color="#8e0000",
        command=encerrar_sistema,
    )
    btn_sair.pack(pady=6)