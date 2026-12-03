---
navigation:
  title: Routing Nodes
  parent: demon_will/routing/index.md
  position: 780
  icon: bloodmagic:masterroutingnode
---

# Routing Nodes

Hauling items by hand is fine for some, but you are a sanguimancer with Demon Will. **Routing Nodes** move, sort and filter items, sending them magically through the air.

A network has three parts:

- <ItemLink id="bloodmagic:inputroutingnode" />s take items **out** of the inventories next to them.
- <ItemLink id="bloodmagic:outputroutingnode" />s put items **into** the inventories next to them.
- Exactly one <ItemLink id="bloodmagic:masterroutingnode" />.

Every node must trace a route back to the master, directly or through other nodes.

<GameScene zoom="3" interactive={true}>
  <ImportStructure src="/scenes/routing_nodes.json" />
  <IsometricCamera yaw="45" pitch="30" />
</GameScene>
