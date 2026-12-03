---
navigation:
  title: Paths
  parent: utility/incense_altar/index.md
  position: 1580
  icon: bloodmagic:woodbrickpath
item_ids:
  - bloodmagic:woodbrickpath
  - bloodmagic:woodtilepath
  - bloodmagic:stonebrickpath
  - bloodmagic:stonetilepath
  - bloodmagic:wornstonebrickpath
  - bloodmagic:wornstonetilepath
  - bloodmagic:obsidianbrickpath
  - bloodmagic:obsidiantilepath
---

# Paths

To raise Tranquility, lay paths out from the Incense Altar: three blocks wide, from the 3x3 of solid blocks, in all four directions.

Each type only works so far out:

- Wooden paths: 3 rings
- Stone paths: 5 rings
- Worn stone paths: 7 rings
- Obsidian paths: 9 rings

<GameScene zoom="3" interactive={true}>
  <ImportStructure src="/scenes/paths.json" />
  <IsometricCamera yaw="45" pitch="30" />
</GameScene>

<Recipe id="bloodmagic:path/path_wood" />

<Recipe id="bloodmagic:path/path_woodtile" />

<Recipe id="bloodmagic:path/path_stone" />

<Recipe id="bloodmagic:path/path_stonetile" />

<Recipe id="bloodmagic:path/path_wornstone" />

<Recipe id="bloodmagic:path/path_wornstonetile" />

<Recipe id="bloodmagic:path/path_obsidian" />

<Recipe id="bloodmagic:path/path_obsidiantile" />
