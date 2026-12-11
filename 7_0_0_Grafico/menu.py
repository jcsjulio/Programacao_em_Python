import customtkinter as ctk
import frete, calculadora
from PIL import Image



def abrir_menu(janela_principal):
   
    #janela_principal.destroy()  # Destroi a tela de login 
    janela_principal.withdraw()    # Esconde a tela de login sem destruir
    
    #nova_menu = ctk.CTk()
    nova_menu = ctk.CTkToplevel(janela_principal)
    #nova_menu.geometry("500x600")
    nova_menu.geometry("500x600+500+150")
    nova_menu.resizable(False, False)
    nova_menu.title("Sistema Cota-Fretes")

    # Garante que se o usuário fechar o menu no 'X', o programa inteiro encerre
    #nova_menu.protocol("WM_DELETE_WINDOW", janela_principal.destroy)

    label_bem_vindo = ctk.CTkLabel(nova_menu, text="Menu Cota-Fretes!", font=("Roboto", 20, "bold"))
    label_bem_vindo.pack(pady=20)

    imagem = ctk.CTkImage(dark_image=Image.open("logo.png"), size=(250,130))
    
    vizualizar = ctk.CTkLabel(nova_menu, image=imagem, text="")
    vizualizar.pack(pady=10)


    botao_frete = ctk.CTkButton(nova_menu, text="Calcula Frete", font=("Roboto", 15, "bold"), width=280, height=46, fg_color="#1f6aa5", hover_color="#144870", command=lambda: frete.abrir_frete(nova_menu),)
    botao_frete.pack(pady=10)
    
    botao_calculadora = ctk.CTkButton(nova_menu, text="Calculadora", font=("Roboto", 15, "bold"), width=280, height=46, fg_color="#3aa51f", hover_color="#144870", command=lambda: calculadora.abrir_calculadora(nova_menu),)
    botao_calculadora.pack(pady=10)



    frame_botoes = ctk.CTkFrame(nova_menu, fg_color="transparent")
    frame_botoes.pack(pady=20, padx=75, fill="x")
    frame_botoes.grid_columnconfigure((0, 1), weight=1)
    
    def voltar_login():
        nova_menu.destroy()
        janela_principal.deiconify()     
    
    def sair_sistema():
        print("Encerrando o sistema...")
        if nova_menu.winfo_exists():
            nova_menu.destroy()
        if janela_principal.winfo_exists():
            janela_principal.quit()
            janela_principal.destroy()


    botao_voltar = ctk.CTkButton(frame_botoes,text="Voltar", font=("Roboto", 15, "bold"),height=38,fg_color="#075cee", hover_color="#F13131",command=voltar_login,)
    botao_voltar.grid(row=0, column=0, padx=(0, 8), sticky="ew")

    botao_sair = ctk.CTkButton(frame_botoes,text="Sair", font=("Roboto", 15, "bold"),height=38,fg_color="#ff0000",hover_color="#002fff",command=sair_sistema,)
    botao_sair.grid(row=0, column=1, padx=(8, 0), sticky="ew")




    #botao_voltar = ctk.CTkButton(frame_botoes, text="Voltar", fg_color="red", command=voltar_login)
    #botao_voltar.grid(row=0, column=0, padx=(0, 6), sticky="ew")    
    
    #botao_sair = ctk.CTkButton(frame_botoes, text="Sair", fg_color="red", hover_color="darkred", command=sair_sistema)
    #botao_sair.grid(row=0, column=1, padx=(6, 0), sticky="ew")
    
    
    nova_menu.mainloop() 



