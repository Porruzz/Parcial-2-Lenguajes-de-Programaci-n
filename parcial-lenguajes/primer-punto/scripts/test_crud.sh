#!/bin/bash
export RUNNER='java -cp build/classes:toolchains/antlr/antlr-4.13.1-complete.jar Main'

echo "== OK cases =="
for f in examples/crud/*_ok.sql; do
  if $RUNNER "$f" >/dev/null 2>&1; then
    echo "[OK] $f"
  else
    echo "❌ Fail: $f"
  fi
done

echo "== BAD cases =="
for f in examples/crud/bad.sql; do
  if $RUNNER "$f" >/dev/null 2>&1; then
    echo "❌ Fail: accepted invalid case $f"
  else
    echo "[BAD] correctly rejected $f"
  fi
done
