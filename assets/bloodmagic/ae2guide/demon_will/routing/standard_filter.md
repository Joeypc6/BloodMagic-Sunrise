---
navigation:
  title: Standard Item Filter
  parent: demon_will/routing/index.md
  position: 840
  icon: bloodmagic:itemrouterfilterexact
item_ids:
  - bloodmagic:itemrouterfilterexact
---

# Standard Item Filter

The <ItemLink id="bloodmagic:itemrouterfilterexact" /> picks up to **9 items** to take from, or put into, the inventory beside a node.

- Each item has a quantity; blank means **all**.
- In an **Input Node**, the quantity is how many to leave in the inventory; anything above it goes into the network.
- In an **Output Node**, the quantity is how many to fill the inventory up to; the rest stays in the network.

<Recipe id="bloodmagic:alchemytable/router_filter" />
