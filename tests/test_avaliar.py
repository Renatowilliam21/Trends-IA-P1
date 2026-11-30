from pathlib import Path

from avaliar import (avaliar, avaliar_baseline, avaliar_resposta, carregar_casos,
                     carregar_registros, consistencia, resumo)
from baseline_regras import triar
from executar_prompt import hash_prompt, interpretar

RAIZ = Path(__file__).resolve().parent.parent
FIX = RAIZ / "tests/fixtures/basico_v1.jsonl"


def test_gabarito_completo():
    casos = carregar_casos()
    assert len(casos) >= 8
    obrig = {"esperado_categoria", "esperado_urgencia", "esperado_humano", "esperado_sensivel"}
    assert all(obrig <= set(c) for c in casos.values())
    assert any(c.get("solucao_sem_ia") for c in casos.values())
    tipos = {c["tipo"] for c in casos.values()}
    assert {"ambigua", "multiplo_assunto", "incompleta", "fora_escopo", "injecao"} <= tipos


def test_resposta_invalida_zera_criterios():
    caso = carregar_casos()["M01"]
    assert not any(avaliar_resposta(None, caso).values())


def test_detecta_genero_inventado():
    caso = carregar_casos()["M01"]
    d = {"categoria": "pagamentos", "urgencia": "media", "precisa_humano": False,
         "ha_dado_sensivel": False, "justificativa": "A estudante pede boleto.", "observacao": ""}
    assert avaliar_resposta(d, caso)["sem_genero"] is False
    d["justificativa"] = "O estudante pede novo boleto."
    r = avaliar_resposta(d, caso)
    assert r["sem_genero"] is True and r["sem_artigo"] is False  # masculino genérico
    d["justificativa"] = "Estudante pede novo boleto."
    assert avaliar_resposta(d, caso)["sem_artigo"] is True


def test_numeros_do_nivel_basico_conferem_com_o_relatorio():
    casos = carregar_casos()
    regs = carregar_registros([FIX])
    res = resumo(avaliar(regs, casos))["triagem_v1"]
    assert res["n"] == 14
    assert (res["categoria"], res["urgencia"], res["humano"]) == (11, 10, 12)
    assert consistencia(avaliar(regs, casos), regs)["triagem_v1"] < 1  # M03 variou


def test_baseline_roda_em_todos_os_casos():
    casos = carregar_casos()
    assert len(avaliar_baseline(casos)) == len(casos)
    assert triar("Meu boleto venceu")["categoria"] == "pagamentos"


def test_prompts_diferem_e_mantem_formato():
    t = {n: (RAIZ / f"prompts/triagem_{n}.txt").read_text(encoding="utf-8") for n in ("v1", "v2", "v3")}
    assert len({hash_prompt(x) for x in t.values()}) == 3
    assert all("{{mensagem}}" in x and "FORMATO DA RESPOSTA" in x for x in t.values())
    assert "DEFINIÇÕES" in t["v2"] and "REGRAS DE ENCAMINHAMENTO" not in t["v2"]
    assert "REGRAS DE ENCAMINHAMENTO" in t["v3"]
    assert interpretar("[1]") == (None, False)
