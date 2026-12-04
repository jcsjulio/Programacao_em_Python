import customtkinter as ctk



def abrir_menu(janela_principal):
   
    #janela_principal.destroy()  # Destroi a tela de login 
    janela_principal.withdraw()    # Esconde a tela de login sem destruir
    nova_menu = ctk.CTk()
    nova_menu.geometry("600x500")
    nova_menu.title("Sistema Cota-Fretes")

    # Garante que se o usuário fechar o menu no 'X', o programa inteiro encerre
    nova_menu.protocol("WM_DELETE_WINDOW", janela_principal.destroy)

    label_bem_vindo = ctk.CTkLabel(nova_menu, text="Bem-vindo ao Menu!", font=("Roboto", 20, "bold"))
    label_bem_vindo.pack(pady=20)

    botao_acao = ctk.CTkButton(nova_menu, text="Clique aqui", fg_color="blue",command=lambda: print("Botão da segunda tela clicado!"))
    botao_acao.pack(pady=10)
    
    botao_acao2 = ctk.CTkButton(nova_menu, text="Clique aqui", fg_color="green", command=lambda: print("Botão da segunda tela clicado!"))
    botao_acao2.pack(pady=10)

    botao_voltar = ctk.CTkButton(nova_menu, text="Voltar", fg_color="red", command=lambda: (nova_menu.destroy(), janela_principal.deiconify(), print("Botão da segunda tela clicado!")))
    botao_voltar.pack(pady=10)    
    
    botao_sair = ctk.CTkButton(nova_menu, text="Sair", fg_color="red", hover_color="darkred", command=lambda: (nova_menu.destroy(), janela_principal.deiconify(), print("Botão da segunda tela clicado!")))
    botao_sair.pack(pady=10)
    
    
    
    nova_menu.mainloop() 



