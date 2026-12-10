"""Minimal Ollama HTTP client built on the Python standard library.

Why not the ``ollama`` PyPI package? In this VM the process environment
carries HTTP(S)_PROXY variables that make the package's httpx-based client
fail at import time (``httpx.InvalidURL: Invalid port``). The Ollama server
runs on localhost, so we bypass proxies entirely with a no-proxy opener.
Only the standard library is used here, so this module has no third-party
dependencies.
"""

from __future__ import annotations

import json
import time
import urllib.error
import urllib.request

OLLAMA_HOST = "http://localhost:11434"
EMBED_MODEL = "nomic-embed-text"
GENERATE_MODEL = "llama3.2"


def _opener() -> urllib.request.OpenerDirector:
    """An opener that never routes requests through a proxy."""
    return urllib.request.build_opener(urllib.request.ProxyHandler({}))


def _post(path: str, payload: dict, timeout: int = 300) -> dict:
    url = OLLAMA_HOST + path
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url, data=data, headers={"Content-Type": "application/json"}
    )
    # The local server can transiently return HTTP 500 when a model
    # subprocess is (re)starting under memory pressure; retry a few
    # times instead of failing the whole run.
    last_exc: Exception | None = None
    for attempt, wait in enumerate([2, 5, 10, 20]):
        try:
            with _opener().open(req, timeout=timeout) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as exc:
            last_exc = exc
            if exc.code not in (500, 502, 503, 504) or attempt == 3:
                break
            time.sleep(wait)
        except urllib.error.URLError as exc:
            last_exc = exc
            if attempt == 3:
                break
            time.sleep(wait)
    raise RuntimeError(
        f"Ollama request to {url} failed after retries: {last_exc}. "
        "Is the Ollama server running? Start it with scripts/start_ollama.sh"
    ) from last_exc


def check_server() -> dict:
    """Return the server version dict; raises RuntimeError if unreachable."""
    req = urllib.request.Request(OLLAMA_HOST + "/api/version")
    try:
        with _opener().open(req, timeout=10) as resp:
            return json.load(resp)
    except urllib.error.URLError as exc:
        raise RuntimeError(
            "Ollama server is not reachable on localhost:11434. "
            "Start it with scripts/start_ollama.sh"
        ) from exc


def embed_texts(texts: list[str], model: str = EMBED_MODEL) -> list[list[float]]:
    """Embed a batch of texts with the Ollama embedding model.

    Returns a list of embedding vectors (one per input text).
    """
    if not texts:
        return []
    result = _post("/api/embed", {"model": model, "input": texts}, timeout=600)
    return result["embeddings"]


def embed_one(text: str, model: str = EMBED_MODEL) -> list[float]:
    """Embed a single text."""
    return embed_texts([text], model=model)[0]


def generate(
    prompt: str,
    model: str = GENERATE_MODEL,
    temperature: float = 0.0,
    num_predict: int = 512,
    num_ctx: int = 4096,
) -> str:
    """Generate a completion with the local LLM (deterministic by default)."""
    result = _post(
        "/api/generate",
        {
            "model": model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": temperature,
                "num_predict": num_predict,
                "num_ctx": num_ctx,
            },
        },
        timeout=600,
    )
    return result.get("response", "").strip()
