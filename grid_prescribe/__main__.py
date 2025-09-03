# src/grid_prescribe/__main__.py
from .cli import parse_args
from . import __version__


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)

    if args.version:
        print(__version__)
        return

    if args.hello_name:
        print(f"Olá, {args.hello_name}! 🚀")
        return

    print("Nada a fazer. Use --hello-name NOME ou --version (veja --help).")


if __name__ == "__main__":
    main()
