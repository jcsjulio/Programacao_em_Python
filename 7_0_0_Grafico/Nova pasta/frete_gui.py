import customtkinter as ctk

ORIGEM = "Viracopos"
FATOR_CUBAGEM = 166.67

DESTINOS = {
    "1 - Congonhas-SP (102 KM)": ("Congonhas-SP", 102),
    "2 - Guarulhos-SP (112 KM)": ("Guarulhos-SP", 112),
    "3 - Campo de Marte-SP (98 KM)": ("Campo de Marte-SP", 98),
    "4 - Pinto Martins-CE (2922 KM)": ("Pinto Martins-CE", 2922),
    "5 - Eduardo Gomes-AM (6294 KM)": ("Eduardo Gomes-AM", 6294),
}


def _parse_positivo(texto: str):
    limpo = texto.strip().replace(",", ".")
    if not limpo:
        return None
    try:
        valor = float(limpo)
        return valor if valor >= 0 else None
    except ValueError:
        return None


def abrir_frete(janela_pai):
    janela_pai.withdraw()

    janela_frete = ctk.CTkToplevel(janela_pai)
    janela_frete.geometry("640x660")
    janela_frete.title("Cálculo de Frete")
    janela_frete.grab_set()

    def fechar_frete():
        janela_frete.grab_release()
        janela_frete.destroy()
        janela_pai.deiconify()

    janela_frete.protocol("WM_DELETE_WINDOW", fechar_frete)

    ctk.CTkLabel(
        janela_frete,
        text=f"CÁLCULO DE FRETE — ORIGEM: {ORIGEM.upper()}",
        font=("Roboto", 19, "bold"),
    ).pack(pady=(16, 8))

    # Tabela resumida de aeroportos x distância
    tabela_texto = "Aeroportos a partir de Viracopos:\n" + " | ".join(
        f"{nome}: {dist} km" for nome, dist in DESTINOS.values()
    )
    ctk.CTkLabel(
        janela_frete,
        text=tabela_texto,
        font=("Roboto", 11),
        text_color="gray75",
        wraplength=590,
    ).pack(pady=(0, 10))

    combo_destino = ctk.CTkComboBox(
        janela_frete,
        values=list(DESTINOS.keys()),
        width=360,
        height=36,
        font=("Roboto", 13),
    )
    combo_destino.set(list(DESTINOS.keys())[0])
    combo_destino.pack(pady=6)

    combo_embalagem = ctk.CTkComboBox(
        janela_frete,
        values=[
            "1 - Embalagem Caixa Papelão (metros | fator 0.015)",
            "2 - Embalagem Container (cm | fator 0.026)",
        ],
        width=360,
        height=36,
        font=("Roboto", 13),
    )
    combo_embalagem.set("1 - Embalagem Caixa Papelão (metros | fator 0.015)")
    combo_embalagem.pack(pady=6)

    frame_dims = ctk.CTkFrame(janela_frete, fg_color="transparent")
    frame_dims.pack(pady=6)

    entrada_alt = ctk.CTkEntry(frame_dims, placeholder_text="Altura", width=110, height=36)
    entrada_larg = ctk.CTkEntry(frame_dims, placeholder_text="Largura", width=110, height=36)
    entrada_prof = ctk.CTkEntry(frame_dims, placeholder_text="Profundidade", width=110, height=36)

    entrada_alt.grid(row=0, column=0, padx=5, pady=4)
    entrada_larg.grid(row=0, column=1, padx=5, pady=4)
    entrada_prof.grid(row=0, column=2, padx=5, pady=4)

    entrada_peso = ctk.CTkEntry(
        janela_frete,
        placeholder_text="Peso real (kg)",
        width=350,
        height=36,
        font=("Arial", 14),
    )
    entrada_peso.pack(pady=6)

    caixa_resumo = ctk.CTkTextbox(janela_frete, width=560, height=160, font=("Consolas", 13))
    caixa_resumo.pack(pady=10)
    caixa_resumo.insert("end", "Preencha os dados e clique em Calcular Frete.")
    caixa_resumo.configure(state="disabled")

    def calcular():
        alt = _parse_positivo(entrada_alt.get())
        larg = _parse_positivo(entrada_larg.get())
        prof = _parse_positivo(entrada_prof.get())
        peso_real = _parse_positivo(entrada_peso.get())

        if None in (alt, larg, prof, peso_real):
            caixa_resumo.configure(state="normal")
            caixa_resumo.delete("1.0", "end")
            caixa_resumo.insert("end", "Erro: informe valores numéricos válidos maiores ou iguais a zero.")
            caixa_resumo.configure(state="disabled")
            return

        nome_destino, distancia = DESTINOS[combo_destino.get()]
        eh_container = combo_embalagem.get().startswith("2")

        if eh_container:
            alt_m, larg_m, prof_m = alt / 100, larg / 100, prof / 100
            fator = 0.026
            tipo_nome = "Embalagem Container"
        else:
            alt_m, larg_m, prof_m = alt, larg, prof
            fator = 0.015
            tipo_nome = "Embalagem Caixa Papelão"

        volume = alt_m * larg_m * prof_m
        peso_cubado = volume * FATOR_CUBAGEM
        peso_taxavel = max(peso_real, peso_cubado)
        custo = peso_taxavel * distancia * fator

        resumo = (
            f"Origem:           {ORIGEM}\n"
            f"Destino:          {nome_destino} ({distancia} KM)\n"
            f"Embalagem:        {tipo_nome} (Fator: {fator:.3f})\n"
            f"Volume:           {volume:.4f} m³\n"
            f"Peso Real:        {peso_real:.2f} kg | Cubado: {peso_cubado:.2f} kg\n"
            f"Peso Cobrado:     {peso_taxavel:.2f} kg\n"
            f"Custo do Frete:   R$ {custo:.2f}"
        )

        caixa_resumo.configure(state="normal")
        caixa_resumo.delete("1.0", "end")
        caixa_resumo.insert("end", resumo)
        caixa_resumo.configure(state="disabled")

    ctk.CTkButton(
        janela_frete,
        text="Calcular Frete",
        width=240,
        height=40,
        font=("Roboto", 14, "bold"),
        command=calcular,
    ).pack(pady=6)

    ctk.CTkButton(
        janela_frete,
        text="Voltar ao Menu",
        width=240,
        height=38,
        fg_color="#4a4d52",
        hover_color="#323438",
        command=fechar_frete,
    ).pack(pady=(4, 14))