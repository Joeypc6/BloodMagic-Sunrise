---
navigation:
  title: Charging Rune
  parent: altar/runes/index.md
  position: 240
  icon: bloodmagic:chargingrune
item_ids:
  - bloodmagic:chargingrune
  - bloodmagic:chargingrune2
---

# Charging Rune

While the altar is neither crafting nor filling a Blood Orb, the <ItemLink id="bloodmagic:chargingrune" /> syphons LP from it into an internal buffer.

The next item put in the altar instantly uses that charge, 1:1, for its craft.

- A charging tick happens every 20 ticks, one less per [Acceleration Rune](acceleration.md).
- Per tick: **10 LP x Charging Runes x (1 + Speed Runes / 10)**.
- Maximum charge: **1,000 LP per Charging Rune**, times (altar capacity / 20,000) if that is above 1.

<Recipe id="bloodmagic:blood_rune_charging" />

<Recipe id="bloodmagic:blood_rune_charging_2" />

The upgraded rune doubles both the capacity and the speed. The [ARC](../../utility/arc/index.md) reverts it:

<Recipe id="bloodmagic:arc/reversion/charging" />
