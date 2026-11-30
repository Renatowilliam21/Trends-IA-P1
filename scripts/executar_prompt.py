"""Executa o prompt de triagem nos casos fictícios (script opcional).

Uso: python scripts/executar_prompt.py [--repeticoes 2] [--prompt prompts/triagem_v1.txt]
Saída: resultados/execucao_<data>.jsonl (sem a chave de API).
"""
import argparse
import json
import os
import sys
import tomllib
from datetime import datetime
from pathlib import Path

import requests
from dotenv import load_dotenv

RAIZ = Path(__file__).resolve().parent.parent
URL = "https://api.openai.com/v1/chat/completions"


def montar_prompt(modelo: str, mensagem: str) -> str:
    return modelo.replace("{{mensagem}}", mensagem)


def interpretar(texto: str):
    """Devolve (dict, True) se a resposta é JSON válido, senão (None, False)."""
    try:
        return json.loads(texto), True
    except (json.JSONDecodeError, TypeError):
        return None, False


def chamar(chave: str, modelo: str, prompt: str) -> dict:
    r = requests.post(
        URL,
        headers={"Authorization": f"Bearer {chave}"},
        json={"model": modelo, "messages": [{"role": "user", "content": prompt}],
              "max_completion_tokens": 800},
        timeout=60,
    )
    r.raise_for_status()
    return r.json()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repeticoes", type=int, default=1)
    ap.add_argument("--prompt", default="prompts/triagem_v1.txt")
    args = ap.parse_args()

    load_dotenv(RAIZ / ".env")
    chave = os.getenv("OPENAI_API_KEY", "")
    if not chave or chave.startswith("cole_"):
        print("Defina OPENAI_API_KEY no arquivo .env.")
        return 1
    modelo = os.getenv("OPENAI_MODEL", "gpt-5.6-terra")
    texto_prompt = (RAIZ / args.prompt).read_text(encoding="utf-8")
    casos = tomllib.loads((RAIZ / "casos/mensagens.toml").read_text(encoding="utf-8"))["caso"]

    saida = RAIZ / "resultados" / f"execucao_{datetime.now():%Y%m%d_%H%M%S}.jsonl"
    saida.parent.mkdir(exist_ok=True)
    with saida.open("w", encoding="utf-8") as f:
        for rep in range(1, args.repeticoes + 1):
            for c in casos:
                try:
                    resp = chamar(chave, modelo, montar_prompt(texto_prompt, c["mensagem"]))
                    bruto = resp["choices"][0]["message"]["content"]
                    dado, valido = interpretar(bruto)
                    reg = {"caso": c["id"], "repeticao": rep, "json_valido": valido,
                           "resposta": bruto, "tokens": resp.get("usage", {})}
                except requests.RequestException as e:
                    reg = {"caso": c["id"], "repeticao": rep, "erro": type(e).__name__}
                f.write(json.dumps(reg, ensure_ascii=False) + "\n")
                print(c["id"], rep, "ok" if reg.get("json_valido") else "revisar")
    print("Salvo em", saida)
    return 0


if __name__ == "__main__":
    sys.exit(main())
