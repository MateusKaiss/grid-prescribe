from importlib.metadata import PackageNotFoundError, version as _version

try:
    __version__ = _version("grid-prescribe")
except PackageNotFoundError:
    __version__ = "0.1.0"

# oi
