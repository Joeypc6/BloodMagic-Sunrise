---
navigation:
  title: Yawning of the Void
  parent: rituals/list/index.md
  position: 1170
  icon: minecraft:black_stained_glass
---

# Yawning of the Void

Destroys blocks within a large area.

- Activation: **5,000 LP**
- Running cost: up to 10 LP every 10 ticks
- Build it with a [Dusk Ritual Diviner](../ritual_diviner.md)

For a filter, put a [Standard](../../demon_will/routing/standard_filter.md), [Tag](../../demon_will/routing/tag_filter.md) or [Mod](../../demon_will/routing/mod_filter.md) Item Filter into the linked chest. It uses the first one it finds. Deny lists work too!

Areas (set with the [Ritual Tinkerer](../ritual_tinkerer.md)):

- **Chest**: Chooses the first Item Filter to determine which blocks to destroy.
- **Placement**: Based on Will config, blocks not destroyed are placed within range.
- **Quarry**: Blocks within range are destroyed.

Demon Will in the Aura:

- **Raw**: Increases the speed of the ritual based on the total amount of Raw Will in the Aura.
- **Corrosive**: Destroys blocks that match the filter. Remaining are not destroyed.
- **Steadfast**: Non-destroyed blocks are placed in separate region. If no filter applied, all blocks are moved.
