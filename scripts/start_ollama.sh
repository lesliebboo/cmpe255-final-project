#!/bin/bash
# Start the local Ollama server if it is not already running.
# The server binary lives in the extracted tarball under ~/tmp-pip
# (installed there during earlier course work); models live in ~/.ollama.
set -e
OLLAMA_BIN="$HOME/tmp-pip/ollama-extract/bin/ollama"
LOG="$HOME/workspace/cmpe255-final-rag/logs/ollama.log"
mkdir -p "$(dirname "$LOG")"
if curl -s -m 3 http://localhost:11434/api/version >/dev/null 2>&1; then
  echo "Ollama is already running:"
  curl -s http://localhost:11434/api/version
  echo
  exit 0
fi
echo "Starting Ollama server (log: $LOG) ..."
# Keep models loaded for 30 min so the evaluation (which alternates
# between the embedding model and the generation model) does not pay a
# model reload on every call.
OLLAMA_KEEP_ALIVE=30m nohup "$OLLAMA_BIN" serve > "$LOG" 2>&1 &
for i in $(seq 1 20); do
  sleep 1
  if curl -s -m 3 http://localhost:11434/api/version >/dev/null 2>&1; then
    echo "Ollama is up:"
    curl -s http://localhost:11434/api/version
    echo
    exit 0
  fi
done
echo "ERROR: Ollama did not start within 20s. See $LOG"
exit 1
