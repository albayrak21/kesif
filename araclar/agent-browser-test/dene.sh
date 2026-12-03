#!/usr/bin/env bash
# agent-browser denemesi: hastane sitelerini gerçek tarayıcıyla açıp metin ve bağlantıları kaydeder.
# Kullanım: bash dene.sh hedefler.txt cikti_klasoru
# hedefler.txt satırları: kisa_ad|baslangic_url
set -u
HEDEF="$1"; OUT="$2"; mkdir -p "$OUT"
AB="agent-browser --session hst"
T() { timeout "$1" "${@:2}"; }

KW='(t[ıi]bb[ıi][ -]?b[ıi]r[ıi]m|bölüm|bolum|birimler|branş|brans|department|klinik|poliklinik|uzmanl)'
LINKS_JS="JSON.stringify([...new Set([...document.querySelectorAll('a[href]')].filter(a=>{try{const u=new URL(a.href);return u.host.replace(/^www\./,'')===location.host.replace(/^www\./,'')&&/${KW}/i.test(a.textContent+' '+decodeURIComponent(a.href))}catch(e){return false}}).map(a=>a.href.split('#')[0]))].slice(0,40))"

while IFS='|' read -r AD URL; do
  [ -z "$AD" ] && continue
  D="$OUT/$AD"; mkdir -p "$D"
  echo "=== $AD $URL" | tee -a "$OUT/ozet.txt"
  # 1) Tarayıcısız düz HTTP isteği (karşılaştırma için)
  curl -sS -L --max-time 30 -A 'Mozilla/5.0' -o "$D/curl.html" \
       -w 'curl: http=%{http_code} son_url=%{url_effective} sure=%{time_total}s boyut=%{size_download}\n' "$URL" \
       >> "$OUT/ozet.txt" 2>&1 || echo "curl: HATA (kod $?)" >> "$OUT/ozet.txt"
  # 2) agent-browser
  if T 60 $AB open "$URL" > "$D/open.txt" 2>&1; then
    T 30 $AB wait --load networkidle >/dev/null 2>&1
    T 10 $AB wait 3000 >/dev/null 2>&1
    echo "ab: url=$(T 10 $AB get url 2>&1 | tail -1) baslik=$(T 10 $AB get title 2>&1 | tail -1)" >> "$OUT/ozet.txt"
    T 30 $AB read > "$D/sayfa.txt" 2>&1
    T 30 $AB snapshot -i -u -c > "$D/snapshot.txt" 2>&1
    T 30 $AB screenshot "$D/ekran.png" >/dev/null 2>&1
    echo "ab: metin=$(wc -c < "$D/sayfa.txt") bayt, snapshot=$(wc -l < "$D/snapshot.txt") satır" >> "$OUT/ozet.txt"
    T 20 $AB eval "$LINKS_JS" > "$D/alt_baglantilar.json" 2>&1
    # 3) Branş/bölüm adlı alt sayfalardan ilk 4'ünü aç
    python3 -c "import json,sys;d=sys.stdin.read().strip();d=json.loads(d) if d.startswith('[') else json.loads(json.loads(d));print('\n'.join(d[:4]))" \
      < "$D/alt_baglantilar.json" 2>/dev/null > "$D/alt.txt" || true
    n=0
    while read -r A; do
      [ -z "$A" ] && continue; n=$((n+1))
      if T 60 $AB open "$A" >/dev/null 2>&1; then
        T 30 $AB wait --load networkidle >/dev/null 2>&1; T 10 $AB wait 2000 >/dev/null 2>&1
        { echo "### $A"; T 30 $AB read; } > "$D/alt_$n.txt" 2>&1
        T 30 $AB snapshot -i -u -c > "$D/alt_${n}_snapshot.txt" 2>&1
        echo "ab alt $n: $A metin=$(wc -c < "$D/alt_$n.txt")" >> "$OUT/ozet.txt"
      else
        echo "ab alt $n: $A AÇILMADI" >> "$OUT/ozet.txt"
      fi
    done < "$D/alt.txt"
  else
    echo "ab: AÇILMADI: $(tail -3 "$D/open.txt" | tr '\n' ' ')" >> "$OUT/ozet.txt"
  fi
done < "$HEDEF"
T 20 $AB close >/dev/null 2>&1
exit 0
