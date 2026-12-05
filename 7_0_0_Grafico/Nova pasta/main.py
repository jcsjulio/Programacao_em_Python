import os
import customtkinter as ctk
from PIL import Image
import menu

EMAIL = "123"
SENHA = "123"

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


def criar_janela_principal():
    janela = ctk.CTk()
    janela.geometry("800x560")
    janela.title("Cota-Fretes — Login")

    status_login = ctk.CTkLabel(janela, text="", font=("Roboto", 14, "bold"))

    def valida_login():
        email_digitado = entrada_email.get().strip()
        senha_digitada = entrada_senha.get().strip()

        if email_digitado == EMAIL and senha_digitada == SENHA:
            status_login.configure(text="")
            entrada_senha.delete(0, "end")
            menu.abrir_menu(janela)
        else:
            status_login.configure(
                text="Usuário ou senha incorretos!",
                text_color="#ff5555",
            )

    titulo = ctk.CTkLabel(janela, text="COTA-FRETES", font=("Roboto", 24, "bold"))
    titulo.pack(pady=(18, 8))

    if os.path.exists("logo.png"):
        imagem = ctk.CTkImage(dark_image=Image.open("logo.png"), size=(240, 120))
        visualizar = ctk.CTkLabel(janela, image=imagem, text="")
        visualizar.pack(pady=8)

    entrada_email = ctk.CTkEntry(
        janela,
        placeholder_text="Digite o usuário / e-mail",
        width=320,
        height=44,
        font=("Arial", 16),
    )
    entrada_email.pack(pady=8)

    entrada_senha = ctk.CTkEntry(
        janela,
        placeholder_text="Digite a senha",
        width=320,
        height=44,
        font=("Arial", 16),
        show="*",
    )
    entrada_senha.pack(pady=8)
    entrada_senha.bind("<Return>", lambda _event: valida_login())

    botao_acessar = ctk.CTkButton(
        janela,
        text="ACESSAR",
        font=("Roboto", 15, "bold"),
        width=320,
        height=44,
        command=valida_login,
    )
    botao_acessar.pack(pady=(12, 6))

    botao_sair = ctk.CTkButton(
        janela,
        text="Sair",
        font=("Roboto", 15, "bold"),
        fg_color="#c62828",
        hover_color="#8e0000",
        width=320,
        height=42,
        command=janela.destroy,
    )
    botao_sair.pack(pady=6)

    status_login.pack(pady=10)
    return janela


if __name__ == "__main__":
    app = criar_janela_principal()
    app.mainloop()