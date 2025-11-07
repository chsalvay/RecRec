import pytest
from src import main


def test_main_outputs(capsys):
    # main prints a message; capture stdout and assert it contains the expected text
    main.main()
    captured = capsys.readouterr()
    assert "Hola mundo desde recrec-project" in captured.out
