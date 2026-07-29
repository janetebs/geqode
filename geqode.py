import argparse

import qrcode
import barcode
from barcode.writer import ImageWriter
from barcode.errors import BarcodeNotFoundError


def gerar_qrcode(dados: str, nome_arquivo: str = "qrcode.png") -> None:
    """
    Gera um QR Code a partir de um texto, link ou qualquer outro dado.
    """
    img = qrcode.make(dados)
    img.save(nome_arquivo)

    print(f"QR Code salvo em: {nome_arquivo}")


def gerar_codigo_barras(
    dados: str,
    tipo: str = "code128",
    nome_arquivo: str = "barcode"
) -> None:
    """
    Gera um código de barras.
    """
    try:
        classe_codigo = barcode.get_barcode_class(tipo)

    except BarcodeNotFoundError:
        print(f"Tipo '{tipo}' não encontrado.")
        print(f"Tipos disponíveis: {', '.join(barcode.PROVIDED_BARCODES)}")
        return

    codigo = classe_codigo(dados, writer=ImageWriter())

    caminho = codigo.save(nome_arquivo)

    print(f"Código de barras salvo em: {caminho}")


def modo_interativo() -> None:
    """
    Pergunta os dados no próprio terminal, sem precisar de argumentos.
    """
    print("Gerador de QR Code / Código de Barras")
    print("1; QR Code")
    print("2; Código de barras")
    escolha = input("Escolha uma opção (1/2): ").strip()

    if escolha == "1":
        dados = input("Texto ou link para o QR Code: ").strip()
        nome_arquivo = input(
            "Nome do arquivo [qrcode.png]: "
        ).strip() or "qrcode.png"
        gerar_qrcode(dados, nome_arquivo)

    elif escolha == "2":
        dados = input("Dado para o código de barras: ").strip()
        tipo = input("Tipo [code128]: ").strip() or "code128"
        nome_arquivo = input(
            "Nome do arquivo (sem extensão) [barcode]: "
        ).strip() or "barcode"
        gerar_codigo_barras(dados, tipo, nome_arquivo)

    else:
        print("Opção inválida.")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Gera QR Codes e códigos de barras a partir da linha de comando."
    )
    subparsers = parser.add_subparsers(dest="comando")

    parser_qr = subparsers.add_parser("qrcode", help="Gera um QR Code")
    parser_qr.add_argument("dados", help="Texto ou link a ser codificado")
    parser_qr.add_argument(
        "-o", "--output", default="qrcode.png", help="Nome do arquivo de saída"
    )

    parser_barcode = subparsers.add_parser("barcode", help="Gera um código de barras")
    parser_barcode.add_argument("dados", help="Dado a ser codificado")
    parser_barcode.add_argument(
        "-t", "--tipo", default="code128", help="Tipo do código de barras (ex: code128, ean13)"
    )
    parser_barcode.add_argument(
        "-o", "--output", default="barcode", help="Nome do arquivo de saída (sem extensão)"
    )

    args = parser.parse_args()

    if args.comando == "qrcode":
        gerar_qrcode(args.dados, args.output)
    elif args.comando == "barcode":
        gerar_codigo_barras(args.dados, args.tipo, args.output)
    else:
        # Sem argumentos -> cai no modo interativo
        modo_interativo()


if __name__ == "__main__":
    main()