#!/usr/bin/env bash
# Baixa as fotos de um lote ja pedido (pedidos/<lote>.json no branch main).
# Uso: bash baixar_fotos.sh <lote> <pasta_destino> [minutos_max=12]
# Espera o GitHub Actions terminar e copia <lote>/ do branch "fotos" para <pasta_destino>.
# Sai com 0 se o lote tiver status "ok"; 3 se nao ficou pronto a tempo; 4 se veio vazio.
set -u
LOTE="$1"; DEST="$2"; MAX="${3:-12}"
REPO="https://github.com/espanhanamoral/fotos-espanhanamoral"
TMP="$(mktemp -d)"; git -C "$TMP" init -q
fim=$(( $(date +%s) + MAX * 60 ))
while [ "$(date +%s)" -lt "$fim" ]; do
  if git -C "$TMP" fetch -q --depth 1 "$REPO" fotos 2>/dev/null; then
    if git -C "$TMP" cat-file -e "FETCH_HEAD:$LOTE/indice.json" 2>/dev/null; then
      mkdir -p "$DEST"
      git -C "$TMP" archive FETCH_HEAD "$LOTE" | tar -x -C "$DEST" --strip-components=1
      st=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))['status'])" "$DEST/indice.json")
      echo "lote $LOTE: $st"; [ "$st" = "ok" ] && exit 0 || exit 4
    fi
  fi
  sleep 30
done
echo "lote $LOTE nao ficou pronto em $MAX min"; exit 3
