import customtkinter as ctk


def _parse_numero(texto: str):
    limpo = texto.strip().replace(",", ".")
    if not limpo:
        return None
    try:
        return float(limpo)
    except ValueError:
        return None


def abrir_calculadora(janela_pai):
    janela_pai.withdraw()

    janela_calc = ctk.CTkToplevel(janela_pai)
    janela_calc.geometry("540x480")
    janela_calc.title("Calculadora")
    janela_calc.grab_set()

    def fechar_calc():
        janela_calc.grab_release()
        janela_calc.destroy()
        janela_pai.deiconify()

    janela_calc.protocol("WM_DELETE_WINDOW", fechar_calc)

    ctk.CTkLabel(janela_calc, text="CALCULADORA", font=("Roboto", 20, "bold")).pack(pady=(18, 10))

    entrada_n1 = ctk.CTkEntry(
        janela_calc,
        placeholder_text="Primeiro número (ex: 150 ou 12,5)",
        width=320,
        height=38,
        font=("Arial", 14),
    )
    entrada_n1.pack(pady=6)

    entrada_n2 = ctk.CTkEntry(
        janela_calc,
        placeholder_text="Segundo número ou % (ex: 20)",
        width=320,
        height=38,
        font=("Arial", 14),
    )
    entrada_n2.pack(pady=6)

    label_resultado = ctk.CTkLabel(
        janela_calc,
        text="Resultado: —",
        font=("Roboto", 16, "bold"),
        text_color="#4dd0e1",
    )
    label_resultado.pack(pady=14)

    def operar(tipo: str):
        n1 = _parse_numero(entrada_n1.get())
        n2 = _parse_numero(entrada_n2.get())

        if n1 is None or n2 is None:
            label_resultado.configure(text="Digite dois números válidos!", text_color="#ff5555")
            return

        if tipo == "+":
            res = n1 + n2
            txt = f"{n1:.2f} + {n2:.2f} = {res:.2f}"
        elif tipo == "-":
            res = n1 - n2
            txt = f"{n1:.2f} - {n2:.2f} = {res:.2f}"
        elif tipo == "*":
            res = n1 * n2
            txt = f"{n1:.2f} * {n2:.2f} = {res:.2f}"
        elif tipo == "/":
            if n2 == 0:
                label_resultado.configure(text="Erro: divisão por zero!", text_color="#ff5555")
                return
            res = n1 / n2
            txt = f"{n1:.2f} / {n2:.2f} = {res:.2f}"
        elif tipo == "%":
            res = (n1 * n2) / 100
            txt = f"{n2:g}% de {n1:g} = {res:.2f}"

        label_resultado.configure(text=txt, text_color="#69f0ae")

    frame_ops = ctk.CTkFrame(janela_calc, fg_color="transparent")
    frame_ops.pack(pady=6)

    operacoes = [
        ("Somar (+)", "+"),
        ("Subtrair (-)", "-"),
        ("Multiplicar (*)", "*"),
        ("Dividir (/)", "/"),
        ("Porcentagem (%)", "%"),
    ]

    for idx, (rotulo, op) in enumerate(operacoes):
        linha = idx // 2
        coluna = idx % 2
        btn = ctk.CTkButton(
            frame_ops,
            text=rotulo,
            width=152,
            height=38,
            font=("Roboto", 13, "bold"),
            command=lambda simbolo=op: operar(simbolo),
        )
        btn.grid(row=linha, column=coluna, padx=6, pady=6)

    ctk.CTkButton(
        janela_calc,
        text="Voltar ao Menu",
        width=220,
        height=38,
        fg_color="#4a4d52",
        hover_color="#323438",
        command=fechar_calc,
    ).pack(pady=(16, 10))