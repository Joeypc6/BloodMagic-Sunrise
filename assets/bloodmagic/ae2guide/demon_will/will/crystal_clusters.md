---
navigation:
  title: Crystal Clusters
  parent: demon_will/will/index.md
  position: 690
  icon: bloodmagic:rawdemoncrystal
item_ids:
  - bloodmagic:rawdemoncrystal
  - bloodmagic:steadfastdemoncrystal
  - bloodmagic:destructivedemoncrystal
  - bloodmagic:vengefuldemoncrystal
  - bloodmagic:corrosivedemoncrystal
---

# Crystal Clusters

Gathering Will by hand is slow. To automate it, start with 4 Will Crystals of one kind and forge a **Crystal Cluster**.

- Place it in any chunk and supply the chunk with Will of the same type.
- New spires grow, as on a Demon Crystallizer.
- Collect broken crystals with the [Call of the Zephyr](../../rituals/list/zephyr.md), and feed them back into a Demon Crucible with [Routing Nodes](../routing/routing_nodes.md).

The [Crack of the Fractured Crystal](../../rituals/list/crystal_harvest.md) breaks off the new spires for you.

It is slow: about 1 Will per minute per spire.

<GameScene zoom="2" interactive={true}>
  <ImportStructure src="/scenes/crystal_clusters.json" />
  <IsometricCamera yaw="45" pitch="30" />
</GameScene>

<Recipe id="bloodmagic:soulforge/raw_crystal_block" />

<Recipe id="bloodmagic:soulforge/steadfast_crystal_block" />

<Recipe id="bloodmagic:soulforge/destructive_crystal_block" />

<Recipe id="bloodmagic:soulforge/vengeful_crystal_block" />

<Recipe id="bloodmagic:soulforge/corrosive_crystal_block" />
