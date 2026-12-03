#!/bin/bash
# Blood Magic performance A/B on a running game (offscreen, muted, profile bmmain1): a scene of its ticking blocks
# (altar, ARC, routing master and nodes, incense altar, crucible, crystallizer, pylon, five crystal clusters, Hellfire
# Forge, Teleposer, master ritual stone) beside the player; `bench 8` with the scene, then with it cleared, twice;
# then a 20 s capture with the scene, its time split by mod.
#   bash tests/perf.sh <sunrise-ctl.exe> <socket> <out file>
export MSYS_NO_PATHCONV=1
CTL=${1:?ctl}; SOCK=${2:?socket}; OUT=${3:?out}
PERF=/z/AE2Converter-build/sunrise-main-target/release/sunrise-perf.exe
REPORTS=/c/Users/joey_/AppData/Roaming/sunrise/reports
c() { "$CTL" --socket "$SOCK" --timeout 120 "$@"; }
c wait-ready > /dev/null
for x in "gamerule advance_time false" "time set noon" "difficulty peaceful" "gamemode creative" "tp @s 0 120 0 0 30"; do
  c command "$x" > /dev/null
done
c options-set maxFps 60 > /dev/null
c wait 60 > /dev/null
BLOCKS=(altar alchemicalreactionchamber masterroutingnode itemroutingnode inputroutingnode outputroutingnode
  incensealtar demoncrucible demoncrystallizer demonpylon rawdemoncrystal corrosivedemoncrystal
  destructivedemoncrystal vengefuldemoncrystal steadfastdemoncrystal soulforge teleposer masterritualstone)
place() {
  c command "fill -6 119 2 6 119 10 minecraft:stone" > /dev/null
  local i=0
  for b in "${BLOCKS[@]}"; do
    c command "setblock $(( -6 + (i % 7) * 2 )) 120 $(( 3 + (i / 7) * 3 )) bloodmagic:$b" > /dev/null
    i=$((i + 1))
  done
  c wait 40 > /dev/null
}
clear() { c command "fill -6 120 2 6 121 10 minecraft:air" > /dev/null; c wait 40 > /dev/null; }
summ() { python -c "
import sys,json;d=json.load(sys.stdin);p=d.get('phases_avg_ms',{})
print('cpu_avg %.3f p50 %.3f p99 %.3f max %.3f | tick %.4f render %.3f | frames %d' % (d['cpu']['avg_ms'],d['cpu']['p50_ms'],d['cpu']['p99_ms'],d['max_ms'],p.get('tick',0),p.get('render',0),d['frames']))"; }
: > "$OUT"
for round in 1 2; do
  place
  echo "round $round with:    $(c bench 8 | summ)" | tee -a "$OUT"
  clear
  echo "round $round without: $(c bench 8 | summ)" | tee -a "$OUT"
done
cap() {
  c profile server start --seconds 20 --hz 1000 --threads all > /dev/null
  c wait 500 > /dev/null
  cygpath -w "$(ls -t "$REPORTS"/*.hzperf 2>/dev/null | head -1)"
}
place
FW=$(cap)
clear
FO=$(cap)
echo "capture with: $FW" | tee -a "$OUT"
echo "capture without: $FO" | tee -a "$OUT"
for F in "$FW" "$FO"; do
  echo "== $F server summary" >> "$OUT"
  "$PERF" summary "$F" --side server 2>&1 | head -8 >> "$OUT"
  echo "== $F server time by mod" >> "$OUT"
  "$PERF" query group --by mod --side server "$F" >> "$OUT" 2>&1
  echo "== $F client time by mod" >> "$OUT"
  echo "== $F server samples by block" >> "$OUT"
  "$PERF" query group --by block --side server "$F" >> "$OUT" 2>&1
done
echo "== diff (without -> with)" >> "$OUT"
"$PERF" diff "$FO" "$FW" --side server --min-ms 0.02 >> "$OUT" 2>&1
c options-set maxFps 260 > /dev/null
c quit > /dev/null
