import ast
import operator
import re
import customtkinter as ctk

OPERADORES_BINARIOS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
}

OPERADORES_UNARIOS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def _avaliar_ast(no):
    if isinstance(no, ast.Expression):
        return _avaliar_ast(no.body)
    if isinstance(no, ast.Constant) and isinstance(no.value, (int, float)):
        return float(no.value)
    if isinstance(no, ast.BinOp) and type(no.op) in OPERADORES_BINARIOS:
        esq = _avaliar_ast(no.left)
        dir_ = _avaliar_ast(no.right)
        if isinstance(no.op, ast.Div) and dir_ == 0:
            raise ZeroDivisionError("Divisão por zero")
        return OPERADORES_BINARIOS[type(no.op)](esq, dir_)
    if isinstance(no, ast.UnaryOp) and type(no.op) in OPERADORES_UNARIOS:
        return OPERADORES_UNARIOS[type(no.op)](_avaliar_ast(no.operand))
    raise ValueError("Expressão inválida")


def calcular_expressao(texto: str) -> float:
    expr = texto.strip()
    if not expr:
        raise ValueError("Vazio")

    # Padroniza símbolos visuais e vírgula decimal
    expr = expr.replace(",", ".").replace("×", "*").replace("÷", "/").replace("−", "-")

    # Caso "200 % 15" (15% de 200) -> "(200 * 15 / 100)"
    expr = re.sub(
        r"(\d+(?:\.\d+)?)\s*%\s*(\d+(?:\.\d+)?)",
        r"((\1)*(\2)/100)",
        expr,
    )
    # Caso "15%" isolado ou em expressão (ex: "200 + 10%") -> "(10/100)"
    expr = re.sub(r"(\d+(?:\.\d+)?)\s*%", r"((\1)/100)", expr)

    arvore = ast.parse(expr, mode="eval")
    return _avaliar_ast(arvore)


def abrir_calculadora(janela_pai):
    janela_pai.withdraw()

    janela_calc = ctk.CTkToplevel(janela_pai)
    janela_calc.geometry("380x560")
    janela_calc.resizable(False, False)
    janela_calc.title("Calculadora")
    janela_calc.grab_set()

    def fechar_calc():
        janela_calc.grab_release()
        janela_calc.destroy()
        janela_pai.deiconify()

    janela_calc.protocol("WM_DELETE_WINDOW", fechar_calc)

    # --- Visor (Histórico + Campo Único) ---
    frame_visor = ctk.CTkFrame(janela_calc, corner_radius=14, fg_color="#181a1f")
    frame_visor.pack(fill="x", padx=18, pady=(18, 12))

    label_historico = ctk.CTkLabel(
        frame_visor,
        text="",
        font=("Consolas", 13),
        text_color="gray65",
        anchor="e",
    )
    label_historico.pack(fill="x", padx=14, pady=(10, 0))

    visor = ctk.CTkEntry(
        frame_visor,
        font=("Consolas", 28, "bold"),
        justify="right",
        height=58,
        border_width=0,
        fg_color="transparent",
        placeholder_text="0",
    )
    visor.pack(fill="x", padx=10, pady=(2, 10))
    visor.focus_set()

    def inserir(valor: str):
        # Se estava exibindo erro, limpa antes de inserir
        if label_historico.cget("text").startswith("Erro"):
            label_historico.configure(text="")
            visor.delete(0, "end")

        pos = visor.index("insert")
        visor.insert(pos, valor)
        visor.focus_set()

    def limpar_tudo():
        visor.delete(0, "end")
        label_historico.configure(text="")
        visor.focus_set()

    def apagar_ultimo():
        texto_atual = visor.get()
        if texto_atual:
            visor.delete(len(texto_atual) - 1, "end")
        visor.focus_set()

    def executar_calculo(_event=None):
        expressao = visor.get().strip()
        if not expressao:
            return
        try:
            resultado = calcular_expressao(expressao)
            formatado = (
                f"{int(resultado)}"
                if resultado.is_integer()
                else f"{resultado:.4f}".rstrip("0").rstrip(".")
            )
            formatado = formatado.replace(".", ",")
            label_historico.configure(text=f"{expressao} =")
            visor.delete(0, "end")
            visor.insert(0, formatado)
        except ZeroDivisionError:
            label_historico.configure(text="Erro: divisão por zero")
        except Exception:
            label_historico.configure(text="Erro: expressão inválida")

    # Atalhos no teclado físico
    visor.bind("<Return>", executar_calculo)
    visor.bind("<KP_Enter>", executar_calculo)
    visor.bind("<Escape>", lambda _e: limpar_tudo())

    # --- Grade de Botões ---
    frame_teclado = ctk.CTkFrame(janela_calc, fg_color="transparent")
    frame_teclado.pack(fill="both", expand=True, padx=18, pady=(0, 8))

    for col in range(4):
        frame_teclado.grid_columnconfigure(col, weight=1, uniform="col")
    for lin in range(5):
        frame_teclado.grid_rowconfigure(lin, weight=1, uniform="lin")

    # (texto, linha, coluna, estilo, acao)
    botoes = [
        ("C", 0, 0, "limpar", limpar_tudo),
        ("⌫", 0, 1, "acao", apagar_ultimo),
        ("%", 0, 2, "op", lambda: inserir("%")),
        ("÷", 0, 3, "op", lambda: inserir(" / ")),

        ("7", 1, 0, "num", lambda: inserir("7")),
        ("8", 1, 1, "num", lambda: inserir("8")),
        ("9", 1, 2, "num", lambda: inserir("9")),
        ("×", 1, 3, "op", lambda: inserir(" * ")),

        ("4", 2, 0, "num", lambda: inserir("4")),
        ("5", 2, 1, "num", lambda: inserir("5")),
        ("6", 2, 2, "num", lambda: inserir("6")),
        ("−", 2, 3, "op", lambda: inserir(" - ")),

        ("1", 3, 0, "num", lambda: inserir("1")),
        ("2", 3, 1, "num", lambda: inserir("2")),
        ("3", 3, 2, "num", lambda: inserir("3")),
        ("+", 3, 3, "op", lambda: inserir(" + ")),

        ("(", 4, 0, "acao", lambda: inserir("(")),
        ("0", 4, 1, "num", lambda: inserir("0")),
        (",", 4, 2, "num", lambda: inserir(",")),
        ("=", 4, 3, "igual", executar_calculo),
    ]

    estilos = {
        "num": {"fg_color": "#2b2f38", "hover_color": "#3a3f4b", "text_color": "white"},
        "acao": {"fg_color": "#383d47", "hover_color": "#4a505c", "text_color": "#cfd8dc"},
        "op": {"fg_color": "#1f6aa5", "hover_color": "#144870", "text_color": "white"},
        "limpar": {"fg_color": "#c62828", "hover_color": "#8e0000", "text_color": "white"},
        "igual": {"fg_color": "#2e7d32", "hover_color": "#1b5e20", "text_color": "white"},
    }

    for texto, lin, col, tipo, cmd in botoes:
        cfg = estilos[tipo]
        btn = ctk.CTkButton(
            frame_teclado,
            text=texto,
            font=("Roboto", 20, "bold"),
            corner_radius=12,
            fg_color=cfg["fg_color"],
            hover_color=cfg["hover_color"],
            text_color=cfg["text_color"],
            command=cmd,
        )
        btn.grid(row=lin, column=col, padx=5, pady=5, sticky="nsew")

    ctk.CTkButton(
        janela_calc,
        text="Voltar ao Menu",
        height=38,
        corner_radius=10,
        fg_color="#4a4d52",
        hover_color="#323438",
        font=("Roboto", 13, "bold"),
        command=fechar_calc,
    ).pack(fill="x", padx=18, pady=(4, 14))