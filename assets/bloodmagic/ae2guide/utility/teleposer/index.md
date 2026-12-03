---
navigation:
  title: Teleposers
  parent: utility/index.md
  position: 1620
  icon: bloodmagic:teleposer
item_ids:
  - bloodmagic:teleposer
---

# Teleposers

The <ItemLink id="bloodmagic:teleposer" /> gives redstone-controlled teleportation.

1. Make a [Teleposition Focus](foci.md) and bind it to the target Teleposer.
2. Put it in another Teleposer.
3. Power that Teleposer with redstone.

Everything above the two Teleposers (blocks, items, mobs, players) swaps places.

It costs **1 LP** per two blocks travelled, per block or entity, up to **1,000 LP** each and **10,000 LP** in total.

- [Foci](foci.md)
- [Linking and Power](linking.md)

<GameScene zoom="3" interactive={true}>
  <ImportStructure src="/scenes/teleposer.json" />
  <IsometricCamera yaw="45" pitch="30" />
</GameScene>

<Recipe id="bloodmagic:teleposer" />
