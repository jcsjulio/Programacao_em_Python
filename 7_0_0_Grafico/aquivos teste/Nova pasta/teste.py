import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.geometry("360x160")
app.title("Botões lado a lado")

frame_botoes = ctk.CTkFrame(app, fg_color="transparent")
frame_botoes.pack(pady=40)


app = ctk.CTk()
app.geometry("360x160")
frame_botoes = ctk.CTkFrame(app, fg_color="transparent")
frame_botoes.pack(pady=40, padx=20, fill="x")
frame_botoes.grid_columnconfigure((0, 1), weight=1)




btn_salvar = ctk.CTkButton(frame_botoes, text="Salvar", width=110)
btn_salvar.pack(side="left", padx=8)

btn_cancelar = ctk.CTkButton(frame_botoes, text="Cancelar", width=110, fg_color="gray40")
btn_cancelar.pack(side="left", padx=8)

app.mainloop()