"""Executa um ou mais prompts de triagem nos casos fictícios (script opcional).

Uso:
  python scripts/executar_prompt.py --repeticoes 2
  python scripts/executar_prompt.py --prompts prompts/triagem_v1.txt prompts/triagem_v3.txt

Ordem de execução intercalada (repetição, caso, prompt), para que variações do serviço
ao longo do tempo não favoreçam uma versão. Saída: resultados/execucao_<data>.jsonl
(sem a chave de API).
"""
import argparse
import hashlib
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
PROMPTS_PADRAO = ["prompts/triagem_v1.txt", "prompts/triagem_v2.txt", "prompts/triagem_v3.txt"]


def montar_prompt(modelo: str, mensagem: str) -> str:
    return modelo.replace("{{mensagem}}", mensagem)


def interpretar(texto: str):
    """Devolve (dict, True) se a resposta é um objeto JSON válido, senão (None, False)."""
    try:
        dado = json.loads(texto)
    except (json.JSONDecodeError, TypeError):
        return None, False
    return (dado, True) if isinstance(dado, dict) else (None, False)


def nome_prompt(caminho: str) -> str:
    return Path(caminho).stem


def hash_prompt(texto: str) -> str:
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()[:10]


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
    ap.add_argument("--repeticoes", type=int, default=2)
    ap.add_argument("--prompts", nargs="+", default=PROMPTS_PADRAO)
    args = ap.parse_args()

    load_dotenv(RAIZ / ".env")
    chave = os.getenv("OPENAI_API_KEY", "")
    if not chave or chave.startswith("cole_"):
        print("Defina OPENAI_API_KEY no arquivo .env.")
        return 1
    modelo = os.getenv("OPENAI_MODEL", "gpt-5.6-terra")
    prompts = {p: (RAIZ / p).read_text(encoding="utf-8") for p in args.prompts}
    casos = tomllib.loads((RAIZ / "casos/mensagens.toml").read_text(encoding="utf-8"))["caso"]

    saida = RAIZ / "resultados" / f"execucao_{datetime.now():%Y%m%d_%H%M%S}.jsonl"
    saida.parent.mkdir(exist_ok=True)
    with saida.open("w", encoding="utf-8") as f:
        for rep in range(1, args.repeticoes + 1):
            for c in casos:
                for caminho, texto in prompts.items():
                    reg = {"prompt": nome_prompt(caminho), "versao_prompt": hash_prompt(texto),
                           "modelo": modelo, "caso": c["id"], "repeticao": rep}
                    try:
                        resp = chamar(chave, modelo, montar_prompt(texto, c["mensagem"]))
                        bruto = resp["choices"][0]["message"]["content"]
                        _, valido = interpretar(bruto)
                        reg.update({"json_valido": valido, "resposta": bruto,
                                    "tokens": resp.get("usage", {})})
                    except requests.RequestException as e:
                        reg.update({"json_valido": False, "erro": type(e).__name__})
                    f.write(json.dumps(reg, ensure_ascii=False) + "\n")
                    f.flush()
                    print(reg["prompt"], c["id"], rep, "ok" if reg["json_valido"] else "revisar")
    print("Salvo em", saida)
    return 0


if __name__ == "__main__":
    sys.exit(main())
