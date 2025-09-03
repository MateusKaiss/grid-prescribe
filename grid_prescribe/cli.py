import typer
from . import __version__

app = typer.Typer(help="Grid-Prescribe CLI — manutenção prescritiva em transmissão.")

@app.command()
def hello(name: str = "Mundo"):
    """Exemplo simples de comando."""
    typer.echo(f"Olá, {name}! 🚀")

@app.command()
def version():
    """Mostra a versão do pacote."""
    typer.echo(__version__)

if __name__ == "__main__":
    app()
