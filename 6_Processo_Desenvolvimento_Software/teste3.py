
AEROPORTOS = {
    "1": ("Congonhas-SP", 102),
    "2": ("Guarulhos-SP", 112),
    "3": ("Campo de Marte-SP", 98),
    "4": ("Pinto Martins-CE", 2922),
    "5": ("Eduardo Gomes-AM", 6294),
}


def calcular(destino_id: str, embalagem: str, y: float, x: float, z: float, w: float, itens: int = 1):
    if destino_id not in AEROPORTOS:
        raise ValueError("Destino inválido.")
    if embalagem not in ("1", "2"):
        raise ValueError("Embalagem inválida.")
    if y <= 0 or x <= 0 or z <= 0 or w <= 0 or itens < 1:
        raise ValueError("Dimensões, peso e quantidade de itens devem ser maiores que zero.")

    nome, dist = AEROPORTOS[destino_id]

    # Se for container em cm, converte dimensões de cm para m
    if embalagem == "2":
        y, x, z = y / 100, x / 100, z / 100

    fator_tarifa = 0.015 if embalagem == "1" else 0.026
    volume_m3 = y * x * z
    peso_cubado = volume_m3 * 166.67 * itens
    peso_real = w * itens
    peso_considerado = max(peso_cubado, peso_real)

    total = peso_considerado * dist * fator_tarifa
    return nome, dist, round(total, 2)


def executar():
    print("\n\033[33m<<<<<<<<<< COTAÇÃO DE FRETE (Origem: Viracopos) >>>>>>>>>>\033[0m\n")
    for k, (nome, dist) in AEROPORTOS.items():
        print(f"[{k}] {nome} ({dist} KM)")

    dest = input("Destino (0 para sair): ").strip()
    if dest == "0":
        return

    if dest not in AEROPORTOS:
        print("\033[31mErro: destino inválido.\033[0m")
        return

    emb = input("Embalagem [1] Caixa (m) | [2] Container (cm): ").strip()
    if emb not in ("1", "2"):
        print("\033[31mErro: embalagem inválida.\033[0m")
        return

    try:
        un = "m" if emb == "1" else "cm"
        y = float(input(f"Altura ({un}): ").replace(",", ".").strip())
        x = float(input(f"Largura ({un}): ").replace(",", ".").strip())
        z = float(input(f"Profundidade ({un}): ").replace(",", ".").strip())
        w = float(input("Peso unitário (kg): ").replace(",", ".").strip())
        itens = int(input("Total de itens: ").strip())

        nome, dist, total = calcular(dest, emb, y, x, z, w, itens)
        print(f"\nDestino: {nome} ({dist} KM) | Total: R$ {total:,.2f}\n")
    except ValueError as e:
        msg = str(e) if str(e) else "Insira apenas números válidos."
        print(f"\033[31mErro: {msg}\033[0m")


if __name__ == "__main__":
    executar()