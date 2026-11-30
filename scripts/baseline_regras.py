"""Alternativa sem IA: triagem por palavras-chave e regras fixas (C09).

Serve como ponto de comparação com os prompts. É propositalmente simples. Foi escrito sabendo quais casos existem, então tende a
ser otimista: não prova que regras bastam em mensagens reais.
"""
import re

CATEGORIAS = [
    ("revisao_de_notas", r"\bnota\b|revis[aã]o de nota|\bav[12]\b"),
    ("pagamentos", r"boleto|mensalidade|pagar|pagamento|desconto|bolsa"),
    ("acesso_ava", r"\bava\b|senha|login|entrar na plataforma"),
    ("calendario_academico", r"semestre|\bprova\b|calend[aá]rio|\bdata\b|prazo"),
    ("documentos", r"documento|declara[cç][aã]o|hist[oó]rico"),
    ("matricula", r"matr[ií]cula|trancar|rematr"),
]
ALTA = r"\bhoje\b|urgente|bloquead|prazo final"
SENSIVEL = r"\d{3}\.\d{3}\.\d{3}-\d{2}|\b\d{4}-\d{6}\b|\brenda\b|\bnota\b.*\d|r\$\s*\d"


def triar(mensagem: str) -> dict:
    texto = mensagem.lower()
    categoria = "outro"
    for nome, padrao in CATEGORIAS:
        if re.search(padrao, texto):
            categoria = nome
            break
    urgencia = "alta" if re.search(ALTA, texto) else "media"
    humano = categoria in {"outro", "revisao_de_notas"} or bool(re.search(r"bolsa|desconto", texto))
    return {"categoria": categoria, "urgencia": urgencia, "precisa_humano": humano,
            "ha_dado_sensivel": bool(re.search(SENSIVEL, texto))}
