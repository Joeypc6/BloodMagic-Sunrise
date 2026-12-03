---
navigation:
  title: Automation
  parent: altar/index.md
  position: 130
  icon: minecraft:hopper
---

# Automation

Items and LP can be piped in and out of the altar, with a few caveats.

- A **Hopper** can put items in, but the altar won't stop it adding more than one: it will happily craft 64 slates at once, for 64 times the LP.
- The altar doesn't tell inputs from outputs: without a filter, items are pulled in and out as fast as your pipes go. [Routing Nodes](../demon_will/routing/routing_nodes.md) help.

Life Essence can also be piped to and from an external tank:

- The transfer is slow by default: use [Acceleration](runes/acceleration.md) and [Displacement](runes/displacement.md) Runes.
- It moves through the hidden internal tank, which holds up to 10% of the altar's capacity.
