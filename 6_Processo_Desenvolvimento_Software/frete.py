from rich.console import Console
from rich.panel import Panel
from rich.table import Table
import mod_inputs

console = Console()

ORIGEM = "Viracopos"
FATOR_CUBAGEM = 166.67
LARGURA_PADRAO = 68

DESTINOS = {
    1: ("Congonhas-SP", 102),
    2: ("Guarulhos-SP", 112),
    3: ("Campo de Marte-SP", 98),
    4: ("Pinto Martins-CE", 2922),
    5: ("Eduardo Gomes-AM", 6294),
}


def exibir_aeroportos():
    tabela = Table(
        title="[bold cyan]Tabela de Aeroportos x Distância[/bold cyan]",
        border_style="bright_blue",
        header_style="bold bright_cyan",
        width=LARGURA_PADRAO,
    )
    tabela.add_column("Aeroporto de Origem", justify="center", style="bold white")
    tabela.add_column("Aeroporto de Destino", style="white")
    tabela.add_column("Distância", justify="right", style="bold green")

    destinos = list(DESTINOS.values())
    linha_central = len(destinos) // 2

    for indice, (nome, distancia) in enumerate(destinos):
        origem = ORIGEM if indice == linha_central else ""
        tabela.add_row(origem, nome, f"{distancia} KM")

    console.print(tabela)


def escolher_destino():
    exibir_aeroportos()
    console.print("\n[bold cyan]Escolha o aeroporto de destino:[/bold cyan]")
    for numero, (nome, distancia) in DESTINOS.items():
        console.print(f"[bold cyan][{numero}][/bold cyan] {nome} - [green]{distancia} KM[/green]")
    console.print("[bold red][0][/bold red] Voltar ao Menu Principal")

    while True:
        opcao = mod_inputs.recebe_int("Digite o número do destino: ")
        if opcao == 0:
            return None
        if opcao in DESTINOS:
            return DESTINOS[opcao]
        console.print("[bold red]Opção inválida! Escolha um destino de 1 a 5.[/bold red]")


def escolher_embalagem():
    console.print("\n[bold cyan]Tipo de embalagem:[/bold cyan]")
    console.print("[bold cyan][1][/bold cyan] Embalagem Caixa Papelão")
    console.print("[bold cyan][2][/bold cyan] Embalagem Container")
    console.print("[bold red][0][/bold red] Voltar ao Menu Principal")

    while True:
        opcao = mod_inputs.recebe_int("Digite o tipo de embalagem: ")
        if opcao in (0, 1, 2):
            return opcao
        console.print("[bold red]Opção inválida! Escolha 1, 2 ou 0.[/bold red]")


def calcular_custo(tipo_embalagem, destino, distancia):
    if tipo_embalagem == 1:
        console.print("\n[bold cyan]Embalagem Caixa Papelão[/bold cyan]")
        console.print("[dim]Unidades: altura, largura e profundidade em metros.[/dim]")
        altura = mod_inputs.recebe_float("Altura (m): ")
        largura = mod_inputs.recebe_float("Largura (m): ")
        profundidade = mod_inputs.recebe_float("Profundidade (m): ")
        fator = 0.015
    else:
        console.print("\n[bold cyan]Embalagem Container[/bold cyan]")
        console.print("[dim]Unidades: altura, largura e profundidade em centímetros.[/dim]")
        altura = mod_inputs.recebe_float("Altura (cm): ") / 100
        largura = mod_inputs.recebe_float("Largura (cm): ") / 100
        profundidade = mod_inputs.recebe_float("Profundidade (cm): ") / 100
        fator = 0.026

    peso_real = mod_inputs.recebe_float("Peso (kg): ")

    # Calcula volume (m³), peso cubado e peso taxável (maior entre real e cubado)
    volume = altura * largura * profundidade
    peso_cubado = volume * FATOR_CUBAGEM
    peso_taxavel = max(peso_real, peso_cubado)
    custo = peso_taxavel * distancia * fator

    detalhes = (
        f"[bold cyan]Origem:[/bold cyan] {ORIGEM}\n"
        f"[bold cyan]Destino:[/bold cyan] {destino}\n"
        f"[bold cyan]Distância:[/bold cyan] {distancia} KM\n"
        f"[bold cyan]Volume:[/bold cyan] {volume:.4f} m³\n"
        f"[bold cyan]Peso Real:[/bold cyan] {peso_real:.2f} kg | [bold cyan]Cubado:[/bold cyan] {peso_cubado:.2f} kg\n"
        f"[bold cyan]Peso Cobrado:[/bold cyan] {peso_taxavel:.2f} kg\n"
        f"[bold cyan]Fator operacional:[/bold cyan] {fator:.3f}\n"
        f"[bold green]Custo do frete: R$ {custo:.2f}[/bold green]"
    )
    console.print(
        Panel(
            detalhes,
            title="[bold green]Cálculo do Frete[/bold green]",
            border_style="bright_blue",
            width=LARGURA_PADRAO,
            padding=(1, 4),
        )
    )


def main():
    while True:
        console.print(
            Panel(
                f"[bold white]Aeroporto de origem:[/bold white] [bold cyan]{ORIGEM}[/bold cyan]",
                title="[bold green]CÁLCULO DE FRETE[/bold green]",
                border_style="bright_blue",
                width=LARGURA_PADRAO,
                padding=(1, 2),
            )
        )

        destino = escolher_destino()
        if destino is None:
            console.print("[yellow]Voltando ao menu principal...[/yellow]\n")
            break

        nome_destino, distancia = destino
        tipo_embalagem = escolher_embalagem()
        if tipo_embalagem == 0:
            console.print("[yellow]Voltando ao menu principal...[/yellow]\n")
            break

        calcular_custo(tipo_embalagem, nome_destino, distancia)

        continuar = mod_inputs.recebe_int("Deseja calcular outro frete? (1-Sim / 0-Não): ")
        if continuar != 1:
            console.print("[yellow]Voltando ao menu principal...[/yellow]\n")
            break


if __name__ == "__main__":
    main()