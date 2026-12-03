---
navigation:
  title: Setting Up a Network
  parent: demon_will/routing/index.md
  position: 820
  icon: bloodmagic:itemrouterfilterexact
---

# Setting Up a Network

1. Link your Input and Output Nodes to a network with exactly one Master Routing Node, using the [Node Router](node_router.md).
2. Open a node and put a filter in the slot of each side that faces an inventory. Each side holds one filter.
3. Items now move by the rules in your filters.

Example: a [Standard Item Filter](standard_filter.md) for Iron Ore on top of a furnace, one for Coal on its side, and an Input Node below set to Iron Ingots.

Nodes don't have to link to the master directly: any node on the network will do.
