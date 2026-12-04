import customtkinter as ctk
from PIL import Image

EMAIL = "123"
SENHA = "123"


def Valida_login():
    email_digitado = email.get()
    senha_digitada = senha.get()

    if EMAIL == email_digitado and SENHA == senha_digitada:
        status_login.configure(text= "aee conseguiu entrar", text_color="green", font=("roboto", 15,"bold"))
    else:
        status_login.configure(text= "NOOOOOOOOOOO", text_color="red", font=("roboto", 50,"bold"))


def abrir_segunda_tela():
    # Usa CTkToplevel para janelas secundárias (nunca crie outro ctk.CTk())
    nova_janela = ctk.CTkToplevel(janela)
    nova_janela.geometry("600x500")
    nova_janela.title("Sistema Cota-Fretes")

    # Traz a nova janela para frente
    nova_janela.grab_set()

    label_bem_vindo = ctk.CTkLabel(nova_janela, text="Bem-vindo ao painel!", font=("Roboto", 20, "bold"))
    label_bem_vindo.pack(pady=20)

    botao_acao = ctk.CTkButton(nova_janela, text="Clique aqui", command=lambda: print("Botão da segunda tela clicado!"),)
    botao_acao.pack(pady=10)



ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("gold")

janela = ctk.CTk()

janela.geometry("800x500")

janela.title("TITULO")
#***************************

titulo = ctk.CTkLabel(janela,text="Cota-Fretes", font=("roboto",20,"bold"))
titulo.pack(pady=15)


imagem = ctk.CTkImage(dark_image=Image.open("logo.png"), size=(250,130))

vizualizar = ctk.CTkLabel(janela, image=imagem, text="")
vizualizar.pack(pady=10)

email=ctk.CTkEntry(janela,placeholder_text="digita o email ae", width=300, height=50, font=("Arial",20), show="")
email.pack(pady=10)
senha=ctk.CTkEntry(janela,placeholder_text="digita a senha ae", width=300, height=50, font=("Arial",20), show="*")
senha.pack(pady=10)
botao=ctk.CTkButton(janela, text="ACESSAR", font=("Roboto", 15,"bold"), width=300, height=50, command=Valida_login)
botao.pack(pady=10)
botao=ctk.CTkButton(janela, text="clica aqui", font=("Roboto", 15,"bold"), width=300, height=50, command=abrir_segunda_tela)
botao.pack(pady=10)

status_login = ctk.CTkLabel(janela, text="", text_color="blue")
status_login.pack(pady=10)

#***************************
janela.mainloop()