#!/bin/bash
# Blood Magic per-type block-entity cost on a running game (offscreen, muted, profile bmmain1): for each ticking
# type, 20 copies beside the player, then a 6 s server capture; prints tick_block_entities ms/tick per type
# (the first row, "none", is the baseline with no Blood Magic blocks).
#   bash tests/perf_types.sh <sunrise-ctl.exe> <socket> <out file>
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
c command "fill -10 119 2 10 119 10 minecraft:stone" > /dev/null
c wait 60 > /dev/null
TYPES=(none altar alchemicalreactionchamber masterroutingnode itemroutingnode inputroutingnode incensealtar demoncrucible
  demoncrystallizer demonpylon rawdemoncrystal soulforge teleposer masterritualstone)
: > "$OUT"
for t in "${TYPES[@]}"; do
  c command "fill -10 120 2 10 121 10 minecraft:air" > /dev/null
  if [ "$t" != none ]; then
    for i in $(seq 0 19); do c command "setblock $(( -9 + (i % 10) * 2 )) 120 $(( 3 + (i / 10) * 4 )) bloodmagic:$t" > /dev/null; done
  fi
  c wait 40 > /dev/null
  c profile server start --seconds 6 > /dev/null
  c wait 160 > /dev/null
  F=$(cygpath -w "$(ls -t "$REPORTS"/*.hzperf | head -1)")
  ms=$("$PERF" query spans "$F" --side server 2>/dev/null | python -c "import sys,json;print(next((r['values'][0] for r in json.load(sys.stdin)['rows'] if r['id']=='s:tick_block_entities'),'?'))")
  echo "$t $ms" | tee -a "$OUT"
done
c command "fill -10 120 2 10 121 10 minecraft:air" > /dev/null
c options-set maxFps 260 > /dev/null
c quit > /dev/null
