import tomllib
from pathlib import Path

from executar_prompt import interpretar, montar_prompt

RAIZ = Path(__file__).resolve().parent.parent


def test_montar_prompt_insere_mensagem():
    assert "ola" in montar_prompt("A {{mensagem}} B", "ola")
    assert "{{mensagem}}" not in montar_prompt("A {{mensagem}} B", "ola")


def test_interpretar():
    assert interpretar('{"a": 1}') == ({"a": 1}, True)
    assert interpretar("texto livre") == (None, False)


def test_casos_e_prompt_consistentes():
    casos = tomllib.loads((RAIZ / "casos/mensagens.toml").read_text(encoding="utf-8"))["caso"]
    assert len(casos) >= 3
    assert len({c["id"] for c in casos}) == len(casos)
    assert "{{mensagem}}" in (RAIZ / "prompts/triagem_v1.txt").read_text(encoding="utf-8")
