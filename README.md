# recrec-project

Proyecto creado automáticamente.

Requisitos: Python 3.x

Cómo ejecutar (PowerShell):

1. (opcional) Crear y activar un virtualenv:

    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    pip install -r requirements.txt

2. Ejecutar la aplicación:

    python src\main.py

Notas:
- `requirements.txt` está vacío por ahora.
- Inicialicé el scaffold; ejecutaré Git y un primer commit si confirmaste eso.

## Continuous Integration

Este repositorio incluye un workflow de GitHub Actions que ejecuta tests en cada push/PR.

Badge de CI (se actualizará tras el primer run):

![CI](https://github.com/chsalvay/RecRec/actions/workflows/ci.yml/badge.svg)

## Ejecutar tests localmente

1. Crear y activar virtualenv (PowerShell):

    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    pip install pytest

2. Ejecutar tests:

    pytest

## Licencia

Este proyecto ahora incluye una licencia MIT en el archivo `LICENSE`.
