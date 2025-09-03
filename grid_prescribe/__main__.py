# src/grid_prescribe/__main__.py
try:
    from .cli import app 
except Exception:
    import sys

    def _fallback():
        print("CLI ainda não implementada. Crie src/grid_prescribe/cli.py com `app` (Typer) ou ajuste o entry point.")
        sys.exit(1)

    if __name__ == "__main__":
        _fallback()
else:
    if __name__ == "__main__":
        app()
