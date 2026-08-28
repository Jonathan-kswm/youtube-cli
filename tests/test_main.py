import importlib

import main


def test_main_module_has_entrypoint():
    assert callable(main.main)


def test_main_runs_without_error(capsys):
    main.main()
    out = capsys.readouterr().out
    assert "youtube-download" in out


def test_main_module_is_reimportable():
    importlib.reload(main)
