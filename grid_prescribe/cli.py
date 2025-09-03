# src/grid_prescribe/cli.py
import argparse


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="grid-prescribe",
        description="Grid-Prescribe — manutenção prescritiva em transmissão.",
    )

    parser.add_argument(
        "--hello-name",
        type=str,
        default=None,
        help="Imprime um olá para o nome informado.",
    )

    parser.add_argument(
        "--version", action="store_true", help="Mostra a versão do pacote e sai."
    )

    return parser.parse_args(argv)
