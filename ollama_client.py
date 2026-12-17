# @Author: Ibrahim Bashir
# @Date: 17 December 2026
# @Version: 1.0.0

# This file is the only place that talks to Ollama.
# Every other script calls ask() and does not care how the talking works.

import json
import os
import urllib.error
import urllib.request

# Ollama listens on your own computer at this address. Nothing leaves your machine.
URL = "http://localhost:11434/api/chat"

# The model to use. You can change it without editing code by setting an
# environment variable called CLAIMCHECK_MODEL. If it is not set, use qwen3.5:4b.
MODEL = os.environ.get("CLAIMCHECK_MODEL", "qwen3.5:4b")


def ask(prompt, max_tokens=300, show=False, timeout=180):
    """Send one prompt to the model in a fresh conversation and return its reply.

    max_tokens caps how long the reply can be (a token is roughly a word piece).
    show=True prints the words on screen as they arrive, so a slow model
    does not look frozen.
    timeout is how many seconds we wait for the model before giving up.
    """
    # The request body. temperature 0 makes the model pick its most likely
    # words, so running the experiment twice gives (nearly) the same answers.
    # think=False switches off the long hidden "thinking" that some models do,
    # which would otherwise use up all the tokens before the real reply starts.
    body = {
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "stream": True,
        "think": False,
        "options": {"temperature": 0, "num_predict": max_tokens},
    }
    request = urllib.request.Request(
        URL,
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )

    pieces = []
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            # With streaming on, Ollama sends one small JSON line per few words.
            for line in response:
                chunk = json.loads(line)
                text = chunk.get("message", {}).get("content", "")
                pieces.append(text)
                if show:
                    print(text, end="", flush=True)
    except urllib.error.HTTPError as problem:
        # The server answered, but with an error (for example, model not found).
        detail = problem.read().decode("utf-8", errors="replace")[:200]
        raise SystemExit(f"Ollama refused the request ({problem.code}): {detail}\n"
                         f"Is '{MODEL}' in the output of: ollama list ?")
    except (urllib.error.URLError, TimeoutError) as problem:
        # The server did not answer at all, or took longer than the timeout.
        raise SystemExit(f"Could not get a reply from Ollama at {URL} ({problem}).\n"
                         "Is Ollama running? A slow CPU may also need a bigger timeout.")

    if show:
        print()
    return "".join(pieces).strip()


if __name__ == "__main__":
    # Quick check: python ollama_client.py
    print(f"Using model: {MODEL}")
    ask("Say hello in five words.", max_tokens=20, show=True)