---
navigation:
  title: Tier 2 Altar
  parent: altar/index.md
  position: 50
  icon: bloodmagic:blankrune
item_ids:
  - bloodmagic:blankrune
---

# Tier 2 Altar

To upgrade the altar, place **Blood Runes** around it. Better runes give the altar different effects; see [Blood Runes](runes/index.md).

The <ItemLink id="bloodmagic:blankrune" /> gives no upgrade: it only raises the altar's tier.

- Place **8 runes** in a ring one block below the altar.
- The runes on the sides can be upgrade runes; the corner runes only count from Tier 3 on.

<GameScene zoom="4" interactive={true}>
  <ImportStructure src="/scenes/altar_tier2.json" />
  <IsometricCamera yaw="45" pitch="30" />
</GameScene>

<Recipe id="bloodmagic:blood_rune_blank" />
