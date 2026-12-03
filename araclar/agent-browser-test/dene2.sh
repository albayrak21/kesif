#!/usr/bin/env bash
# 2. tur: ilk turda takılan sitelere özel adımlar.
set -u
OUT="$1"; mkdir -p "$OUT"; S="$OUT/ozet2.txt"
T() { timeout "$1" "${@:2}"; }
oku() { # oturum url dosya
  local s="$1" u="$2" f="$3"
  if T 60 agent-browser --session "$s" open "$u" > "$f.open" 2>&1; then
    T 30 agent-browser --session "$s" wait --load networkidle >/dev/null 2>&1
    T 20 agent-browser --session "$s" wait 4000 >/dev/null 2>&1
    echo "[$s] $u -> $(T 10 agent-browser --session "$s" get url 2>&1|tail -1) | baslik: $(T 10 agent-browser --session "$s" get title 2>&1|tail -1)" >> "$S"
    T 30 agent-browser --session "$s" read > "$f" 2>&1
    T 30 agent-browser --session "$s" snapshot -i -u -c > "$f.snap" 2>&1
    echo "   metin=$(wc -c < "$f") bayt" >> "$S"
  else
    echo "[$s] $u AÇILMADI: $(tail -2 "$f.open"|tr '\n' ' ')" >> "$S"
  fi
}
http() { echo "curl $1 -> $(curl -sS -L --max-time 25 -A 'Mozilla/5.0' -o /dev/null -w '%{http_code} %{url_effective} %{size_download}B' "$1" 2>&1|tail -1)" >> "$S"; }

echo "== DNS" >> "$S"
for h in www.reyaphastanesi.com.tr reyaphastanesi.com.tr reyap.com.tr www.reyap.com.tr ilgihastanesi.com www.ilgihastanesi.com; do
  echo "$h: $(getent hosts $h | head -1 || true)" >> "$S"; done

echo "== İlgi" >> "$S"
for u in https://ilgihastanesi.com http://www.ilgihastanesi.com; do http "$u"; done
oku ilgi http://www.ilgihastanesi.com "$OUT/ilgi_http.txt"

echo "== Reyap" >> "$S"
for u in https://reyaphastanesi.com.tr/ https://reyaphastanesi.com.tr/en/istanbul/ https://www.reyap.com.tr/ https://reyap.com.tr/; do http "$u"; done
oku reyap https://reyaphastanesi.com.tr/en/istanbul/ "$OUT/reyap.txt"
oku reyap https://www.reyap.com.tr/ "$OUT/reyap2.txt"

echo "== Derman" >> "$S"
oku derman http://www.dermanhastanesi.com.tr/bolumler/ "$OUT/derman_bolumler.txt"
T 20 agent-browser --session derman close >/dev/null 2>&1
T 90 agent-browser --session derman2 --args "--disable-features=HttpsUpgrades,HttpsFirstBalancedModeAutoEnable,HttpsFirstModeV2ForTypicallySecureUsers" open http://www.dermanhastanesi.com.tr/bolumler/ > "$OUT/derman2.open" 2>&1 \
  && { T 30 agent-browser --session derman2 wait --load networkidle >/dev/null 2>&1; T 30 agent-browser --session derman2 read > "$OUT/derman_bolumler2.txt" 2>&1; echo "[derman2] args ile metin=$(wc -c < "$OUT/derman_bolumler2.txt")" >> "$S"; } \
  || echo "[derman2] AÇILMADI: $(tail -2 "$OUT/derman2.open"|tr '\n' ' ')" >> "$S"
curl -sS -L --max-time 25 -A 'Mozilla/5.0' -o "$OUT/derman_bolumler_curl.html" http://www.dermanhastanesi.com.tr/bolumler/ 2>>"$S"
curl -sS -L --max-time 25 -A 'Mozilla/5.0' -o "$OUT/derman_acil_curl.html" http://www.dermanhastanesi.com.tr/bolumler/acil-servis/ 2>>"$S"
echo "curl derman bolumler: $(wc -c < "$OUT/derman_bolumler_curl.html")B" >> "$S"

echo "== Kolan" >> "$S"
oku kolan https://kolanhastanesi.com.tr/istun-beylikduzu-kolan-hospital/ "$OUT/kolan_beylikduzu.txt"
oku kolan https://kolanhastanesi.com.tr/tibbi-bolumler/ "$OUT/kolan_bolumler.txt"
REF=$(grep -o 'combobox "Filter"[^]]*ref=e[0-9]*' "$OUT/kolan_bolumler.txt.snap" | grep -o 'e[0-9]*$' | head -1)
echo "filtre ref: $REF" >> "$S"
if [ -n "$REF" ]; then
  T 20 agent-browser --session kolan select "@$REF" "İSTÜN Beylikdüzü Kolan Hospital" --by label >> "$S" 2>&1
  T 30 agent-browser --session kolan wait --load networkidle >/dev/null 2>&1; T 10 agent-browser --session kolan wait 4000 >/dev/null 2>&1
  echo "secim sonrasi url: $(T 10 agent-browser --session kolan get url 2>&1|tail -1)" >> "$S"
  T 30 agent-browser --session kolan read > "$OUT/kolan_bolumler_beylikduzu.txt" 2>&1
  echo "   metin=$(wc -c < "$OUT/kolan_bolumler_beylikduzu.txt")" >> "$S"
fi

echo "== Medical Park (headed + Xvfb)" >> "$S"
http https://www.medicalpark.com.tr/atasehir-hastanesi/h-79
T 90 agent-browser --session mp --headed open https://www.medicalpark.com.tr/atasehir-hastanesi/h-79 > "$OUT/mp.open" 2>&1
T 20 agent-browser --session mp wait 15000 >/dev/null 2>&1
echo "[mp headed] $(T 10 agent-browser --session mp get title 2>&1|tail -1)" >> "$S"
T 30 agent-browser --session mp read > "$OUT/mp_headed.txt" 2>&1
echo "   metin=$(wc -c < "$OUT/mp_headed.txt")" >> "$S"
T 30 agent-browser --session mp screenshot "$OUT/mp_headed.png" >/dev/null 2>&1

T 20 agent-browser close --all >/dev/null 2>&1
exit 0
