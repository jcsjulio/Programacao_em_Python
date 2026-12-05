import time
import pyfiglet
from rich.align import Align
from rich.console import Console
from rich.live import Live
from rich.panel import Panel
from rich.text import Text

console = Console()

LARGURA_PADRAO = 68
FONTES_PREFERIDAS = ("big", "slant", "standard", "small", "mini")


def _gerar_banner_seguro(texto: str, largura_max: int):
    for fonte in FONTES_PREFERIDAS:
        try:
            arte = pyfiglet.figlet_format(texto, font=fonte).rstrip("\n")
        except Exception:
            continue

        linhas = arte.splitlines()
        if not linhas:
            continue

        maior_linha = max(len(linha) for linha in linhas)
        if maior_linha <= largura_max:
            return arte, maior_linha

    # Fallback final caso todas excedam largura_max
    arte = pyfiglet.figlet_format(texto, font="mini").rstrip("\n")
    maior_linha = max((len(linha) for linha in arte.splitlines()), default=len(texto))
    return arte, maior_linha


def msg_inicial(animar: bool = True):
    banner, maior_linha = _gerar_banner_seguro("COTA - FRETE", largura_max=96)
    largura_painel = max(LARGURA_PADRAO, maior_linha + 8)

    estilos = [
        "bold cyan",
        "bold bright_cyan",
        "bold green",
        "bold bright_blue",
    ]

    if not animar:
        painel = Panel(
            Align.center(Text(banner, style="bold cyan", no_wrap=True)),
            subtitle="[dim]Sistema de Cotação Aérea e Cálculo[/dim]",
            border_style="bright_blue",
            width=largura_painel,
            padding=(1, 2),
        )
        console.print(painel)
        return

    with Live(console=console, refresh_per_second=8, transient=False) as live:
        for estilo in estilos:
            painel = Panel(
                Align.center(Text(banner, style=estilo, no_wrap=True)),
                subtitle="[bold white]Seja bem-vindo ao Sistema[/bold white]",
                border_style=estilo,
                width=largura_painel,
                padding=(1, 2),
            )
            live.update(painel)
            time.sleep(0.18)


def msg_login_ini():
    conteudo = (
        "[bold white]Acesso Restrito[/bold white]\n"
        "[dim]Informe suas credenciais para continuar[/dim]"
    )
    painel_login = Panel(
        Align.center(conteudo),
        title="[bold cyan]LOGAR NO SISTEMA[/bold cyan]",
        border_style="bright_blue",
        width=LARGURA_PADRAO,
        padding=(1, 2),
    )
    console.print(painel_login)
    print()


def msg_menu_principal():
    titulo, _ = _gerar_banner_seguro("MENU", largura_max=96)
    conteudo = (
        f"[bold cyan]{titulo}[/bold cyan]\n\n"
        "[bold cyan][1][/bold cyan] Calculadora   │   "
        "[bold cyan][2][/bold cyan] Calcula Frete   │   "
        "[bold red][3][/bold red] Sair"
    )
    painel = Panel(
        Align.center(conteudo),
        border_style="bright_blue",
        width=LARGURA_PADRAO,
        padding=(1, 2),
    )
    console.print(painel)
    print()


def msg_menu_principal2():
    opcoes = (
        "[bold cyan][1][/bold cyan]  Calculadora\n"
        "[bold cyan][2][/bold cyan]  Calcula Frete\n"
        "[bold red][0][/bold red]  Sair do Sistema"
    )

    painel_menu = Panel(
        opcoes,
        title="[bold green]MENU PRINCIPAL[/bold green]",
        subtitle="[dim]Digite o número da opção desejada[/dim]",
        border_style="bright_blue",
        width=LARGURA_PADRAO,
        padding=(1, 4),
    )
    console.print(painel_menu)
    print()