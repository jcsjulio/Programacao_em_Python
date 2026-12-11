import customtkinter as ctk
import menu
from PIL import Image

EMAIL = "1"
SENHA = "1"


def Valida_login():
    email_digitado = email.get()
    senha_digitada = senha.get()

    if EMAIL == email_digitado and SENHA == senha_digitada:
        menu.abrir_menu(janela)
        #status_login.configure(text= "aee conseguiu entrar", text_color="green", font=("roboto", 15,"bold"))
    else:
        status_login.configure(text= "Acesso Negado", text_color="red", font=("roboto", 50,"bold"))
        status_login.after(1000, lambda: status_login.configure(text=""))




ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("gold")

janela = ctk.CTk()

#janela.geometry("500x600")
janela.geometry("500x600+500+150")
janela.resizable(False, False)

janela.title("TITULO")
#***************************

titulo = ctk.CTkLabel(janela,text="Cota-Fretes", font=("roboto",20,"bold"))
titulo.pack(pady=15)


imagem = ctk.CTkImage(dark_image=Image.open("logo.png"), size=(250,130))

vizualizar = ctk.CTkLabel(janela, image=imagem, text="")
vizualizar.pack(pady=10)

email=ctk.CTkEntry(janela,placeholder_text="Digita o email", width=300, height=50, font=("Arial",20), show="")
email.pack(pady=10)
senha=ctk.CTkEntry(janela,placeholder_text="Digita a senha", width=300, height=50, font=("Arial",20), show="*")
senha.pack(pady=10)

botao_login=ctk.CTkButton(janela, text="ACESSAR", font=("Roboto", 15,"bold"), width=300, height=50, command=Valida_login).pack(pady=10)



botao_menu = ctk.CTkButton(janela, text="Sair!",font=("Roboto", 15, "bold"), fg_color="red", width=300, height=50, command=janela.destroy)  # Fecha a janela principal antes de abrir o menu
botao_menu.pack(pady=10)


#botao_menu=ctk.CTkButton(janela, text="clica aqui", font=("Roboto", 15,"bold"), width=300, height=50, command=menu.abrir_segunda_tela)
#botao_menu.pack(pady=10)

status_login = ctk.CTkLabel(janela, text="", text_color="blue")
status_login.pack(pady=10)

#***************************
janela.mainloop()