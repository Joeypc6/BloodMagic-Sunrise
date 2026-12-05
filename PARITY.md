# Blood Magic for Sunrise: parity audit

Audited 2026-12-05 against Blood Magic 3.3.8 for Minecraft 1.20.1 (WayofTime). Target: Sunrise Dev 814d486.

Status: **Same** works as in Java (shown in game); **Differs** works differently (how is said); **Missing** not in the port; **Engine-blocked** needs a Sunrise API; **Untested** in the port but with no in-game evidence yet.

**Parity: 3%** (15 of 519 rows Same).

Counts: Same 15, Differs 6, Missing 56, Engine-blocked 2, Untested 440.

| Kind | Feature | Status | Basis |
|---|---|---|---|
| Block | Acceleration Rune (`bloodmagic:accelerationrune`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Reinforced Acceleration Rune (`bloodmagic:accelerationrune2`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Air Ritual Stone (`bloodmagic:airritualstone`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Alchemical Reaction Chamber (`bloodmagic:alchemicalreactionchamber`) | Same | processed a recipe; kept across reload |
| Block | Alchemy Table (`bloodmagic:alchemytable`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Blood Altar (`bloodmagic:altar`) | Differs | crafting, LP and rendering work; the comparator stays unpowered with bloodstone underneath (Java gives a signal) |
| Block | Rune of Capacity (`bloodmagic:altarcapacityrune`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Reinforced Rune of Capacity (`bloodmagic:altarcapacityrune2`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Augmented Shaped Charge (`bloodmagic:aug_shaped_charge`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Rune of Augmented Capacity (`bloodmagic:bettercapacityrune`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Reinforced Rune of Augmented Capacity (`bloodmagic:bettercapacityrune2`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Blank Rune (`bloodmagic:blankrune`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Bloodstone Brick (`bloodmagic:bloodstonebrick`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Charging Rune (`bloodmagic:chargingrune`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Reinforced Charging Rune (`bloodmagic:chargingrune2`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Corrosive Crystal Cluster (`bloodmagic:corrosivedemoncrystal`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Seeds of Doubt (NYI) (`bloodmagic:creeping_doubt`) | Missing | demon dungeon content |
| Block | Deforester Charge (`bloodmagic:deforester_charge`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Deforester Charge II (`bloodmagic:deforester_charge_2`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Demon Crucible (`bloodmagic:demoncrucible`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Demon Crystallizer (`bloodmagic:demoncrystallizer`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Demon Pylon (`bloodmagic:demonpylon`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Destructive Crystal Cluster (`bloodmagic:destructivedemoncrystal`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Displacement Rune (`bloodmagic:dislocationrune`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Reinforced Displacement Rune (`bloodmagic:dislocationrune2`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Demon Alternator (`bloodmagic:dungeon_alternator`) | Missing | demon dungeon content |
| Block | Demon Bricks (`bloodmagic:dungeon_brick1`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Corrosive Demon Bricks (`bloodmagic:dungeon_brick1_corrosive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Destructive Demon Bricks (`bloodmagic:dungeon_brick1_destructive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Demon Brick Gate (`bloodmagic:dungeon_brick1_gate`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Corrosive Demon Brick Gate (`bloodmagic:dungeon_brick1_gate_corrosive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Destructive Demon Brick Gate (`bloodmagic:dungeon_brick1_gate_destructive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Steadfast Demon Brick Gate (`bloodmagic:dungeon_brick1_gate_steadfast`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Vengeful Demon Brick Gate (`bloodmagic:dungeon_brick1_gate_vengeful`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Demon Brick Slab (`bloodmagic:dungeon_brick1_slab`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Corrosive Demon Brick Slab (`bloodmagic:dungeon_brick1_slab_corrosive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Destructive Demon Brick Slab (`bloodmagic:dungeon_brick1_slab_destructive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Steadfast Demon Brick Slab (`bloodmagic:dungeon_brick1_slab_steadfast`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Vengeful Demon Brick Slab (`bloodmagic:dungeon_brick1_slab_vengeful`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Corrosive Demon Brick Stairs (`bloodmagic:dungeon_brick1_stairs_corrosive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Destructive Demon Brick Stairs (`bloodmagic:dungeon_brick1_stairs_destructive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Steadfast Demon Brick Stairs (`bloodmagic:dungeon_brick1_stairs_steadfast`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Vengeful Demon Brick Stairs (`bloodmagic:dungeon_brick1_stairs_vengeful`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Steadfast Demon Bricks (`bloodmagic:dungeon_brick1_steadfast`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Vengeful Demon Bricks (`bloodmagic:dungeon_brick1_vengeful`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Demon Brick Wall (`bloodmagic:dungeon_brick1_wall`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Corrosive Demon Brick Wall (`bloodmagic:dungeon_brick1_wall_corrosive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Destructive Demon Brick Wall (`bloodmagic:dungeon_brick1_wall_destructive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Steadfast Demon Brick Wall (`bloodmagic:dungeon_brick1_wall_steadfast`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Vengeful Demon Brick Wall (`bloodmagic:dungeon_brick1_wall_vengeful`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Offset Demon Bricks (`bloodmagic:dungeon_brick2`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Corrosive Offset Demon Bricks (`bloodmagic:dungeon_brick2_corrosive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Destructive Offset Demon Bricks (`bloodmagic:dungeon_brick2_destructive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Steadfast Offset Demon Bricks (`bloodmagic:dungeon_brick2_steadfast`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Vengeful Offset Demon Bricks (`bloodmagic:dungeon_brick2_vengeful`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Long Demon Bricks (`bloodmagic:dungeon_brick3`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Corrosive Long Demon Bricks (`bloodmagic:dungeon_brick3_corrosive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Destructive Long Demon Bricks (`bloodmagic:dungeon_brick3_destructive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Steadfast Long Demon Bricks (`bloodmagic:dungeon_brick3_steadfast`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Vengeful Long Demon Bricks (`bloodmagic:dungeon_brick3_vengeful`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Assorted Demon Bricks (`bloodmagic:dungeon_brick_assorted`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Demon Brick Stairs (`bloodmagic:dungeon_brick_stairs`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Dungeon Master (`bloodmagic:dungeon_controller`) | Missing | demon dungeon content |
| Block | Glowing Cracked Brick (`bloodmagic:dungeon_cracked_brick1`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Demon Emitter (`bloodmagic:dungeon_emitter`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Demon Eye (`bloodmagic:dungeon_eye`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Corrosive Demon Eye (`bloodmagic:dungeon_eye_corrosive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Destructive Demon Eye (`bloodmagic:dungeon_eye_destructive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Steadfast Demon Eye (`bloodmagic:dungeon_eye_steadfast`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Vengeful Demon Eye (`bloodmagic:dungeon_eye_vengeful`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Hellforged Block (`bloodmagic:dungeon_metal`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Hellforged Block (Corrosive) (`bloodmagic:dungeon_metal_corrosive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Hellforged Block (Destructive) (`bloodmagic:dungeon_metal_destructive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Hellforged Block (Steadfast) (`bloodmagic:dungeon_metal_steadfast`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Hellforged Block (Vengeful) (`bloodmagic:dungeon_metal_vengeful`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Demonite (`bloodmagic:dungeon_ore`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Demon Stone Pillar Cap (`bloodmagic:dungeon_pillar_cap`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Corrosive Demon Stone Pillar Cap (`bloodmagic:dungeon_pillar_cap_corrosive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Destructive Demon Stone Pillar Cap (`bloodmagic:dungeon_pillar_cap_destructive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Steadfast Demon Stone Pillar Cap (`bloodmagic:dungeon_pillar_cap_steadfast`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Vengeful Demon Stone Pillar Cap (`bloodmagic:dungeon_pillar_cap_vengeful`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Demon Stone Pillar (`bloodmagic:dungeon_pillar_center`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Corrosive Demon Stone Pillar (`bloodmagic:dungeon_pillar_center_corrosive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Destructive Demon Stone Pillar (`bloodmagic:dungeon_pillar_center_destructive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Steadfast Demon Stone Pillar (`bloodmagic:dungeon_pillar_center_steadfast`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Vengeful Demon Stone Pillar (`bloodmagic:dungeon_pillar_center_vengeful`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Accented Demon Stone Pillar (`bloodmagic:dungeon_pillar_special`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Corrosive Accented Demon Stone Pillar (`bloodmagic:dungeon_pillar_special_corrosive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Destructive Accented Demon Stone Pillar (`bloodmagic:dungeon_pillar_special_destructive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Steadfast Accented Demon Stone Pillar (`bloodmagic:dungeon_pillar_special_steadfast`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Vengeful Accented Demon Stone Pillar (`bloodmagic:dungeon_pillar_special_vengeful`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Polished Demon Stone (`bloodmagic:dungeon_polished`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Corrosive Polished Demon Stone (`bloodmagic:dungeon_polished_corrosive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Destructive Polished Demon Stone (`bloodmagic:dungeon_polished_destructive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Demon Stone Gate (`bloodmagic:dungeon_polished_gate`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Corrosive Demon Stone Gate (`bloodmagic:dungeon_polished_gate_corrosive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Destructive Demon Stone Gate (`bloodmagic:dungeon_polished_gate_destructive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Steadfast Demon Stone Gate (`bloodmagic:dungeon_polished_gate_steadfast`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Vengeful Demon Stone Gate (`bloodmagic:dungeon_polished_gate_vengeful`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Demon Polished Stone Slab (`bloodmagic:dungeon_polished_slab`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Corrosive Demon Polished Stone Slab (`bloodmagic:dungeon_polished_slab_corrosive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Destructive Demon Polished Stone Slab (`bloodmagic:dungeon_polished_slab_destructive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Steadfast Demon Polished Stone Slab (`bloodmagic:dungeon_polished_slab_steadfast`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Vengeful Demon Polished Stone Slab (`bloodmagic:dungeon_polished_slab_vengeful`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Demon Polished Stone Stairs (`bloodmagic:dungeon_polished_stairs`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Corrosive Demon Polished Stone Stairs (`bloodmagic:dungeon_polished_stairs_corrosive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Destructive Demon Polished Stone Stairs (`bloodmagic:dungeon_polished_stairs_destructive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Steadfast Demon Polished Stone Stairs (`bloodmagic:dungeon_polished_stairs_steadfast`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Vengeful Demon Polished Stone Stairs (`bloodmagic:dungeon_polished_stairs_vengeful`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Steadfast Polished Demon Stone (`bloodmagic:dungeon_polished_steadfast`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Vengeful Polished Demon Stone (`bloodmagic:dungeon_polished_vengeful`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Demon Polished Stone Wall (`bloodmagic:dungeon_polished_wall`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Corrosive Demon Polished Stone Wall (`bloodmagic:dungeon_polished_wall_corrosive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Destructive Demon Polished Stone Wall (`bloodmagic:dungeon_polished_wall_destructive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Steadfast Demon Polished Stone Wall (`bloodmagic:dungeon_polished_wall_steadfast`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Vengeful Demon Polished Stone Wall (`bloodmagic:dungeon_polished_wall_vengeful`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Cracked Brick (`bloodmagic:dungeon_regular_cracked_brick1`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Lock (`bloodmagic:dungeon_seal`) | Missing | demon dungeon content |
| Block | Small Demon Bricks (`bloodmagic:dungeon_smallbrick`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Corrosive Small Demon Bricks (`bloodmagic:dungeon_smallbrick_corrosive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Destructive Small Demon Bricks (`bloodmagic:dungeon_smallbrick_destructive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Steadfast Small Demon Bricks (`bloodmagic:dungeon_smallbrick_steadfast`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Vengeful Small Demon Bricks (`bloodmagic:dungeon_smallbrick_vengeful`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Demon Spike Trap (`bloodmagic:dungeon_spike_trap`) | Missing | demon dungeon content |
| Block | Demon Stone (`bloodmagic:dungeon_stone`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Corrosive Demon Stone (`bloodmagic:dungeon_stone_corrosive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Destructive Demon Stone (`bloodmagic:dungeon_stone_destructive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Demon Stone Slab (`bloodmagic:dungeon_stone_slab`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Corrosive Demon Stone Slab (`bloodmagic:dungeon_stone_slab_corrosive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Destructive Demon Stone Slab (`bloodmagic:dungeon_stone_slab_destructive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Steadfast Demon Stone Slab (`bloodmagic:dungeon_stone_slab_steadfast`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Vengeful Demon Stone Slab (`bloodmagic:dungeon_stone_slab_vengeful`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Demon Stone Stairs (`bloodmagic:dungeon_stone_stairs`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Corrosive Demon Stone Stairs (`bloodmagic:dungeon_stone_stairs_corrosive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Destructive Demon Stone Stairs (`bloodmagic:dungeon_stone_stairs_destructive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Steadfast Demon Stone Stairs (`bloodmagic:dungeon_stone_stairs_steadfast`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Vengeful Demon Stone Stairs (`bloodmagic:dungeon_stone_stairs_vengeful`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Steadfast Demon Stone (`bloodmagic:dungeon_stone_steadfast`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Vengeful Demon Stone (`bloodmagic:dungeon_stone_vengeful`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Demon Stone Wall (`bloodmagic:dungeon_stone_wall`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Corrosive Demon Stone Wall (`bloodmagic:dungeon_stone_wall_corrosive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Destructive Demon Stone Wall (`bloodmagic:dungeon_stone_wall_destructive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Steadfast Demon Stone Wall (`bloodmagic:dungeon_stone_wall_steadfast`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Vengeful Demon Stone Wall (`bloodmagic:dungeon_stone_wall_vengeful`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Demon Stone Tiles (`bloodmagic:dungeon_tile`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Corrosive Demon Stone Tiles (`bloodmagic:dungeon_tile_corrosive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Destructive Demon Stone Tiles (`bloodmagic:dungeon_tile_destructive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Demon Stone Tile Slab (`bloodmagic:dungeon_tile_slab`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Corrosive Demon Stone Tile Slab (`bloodmagic:dungeon_tile_slab_corrosive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Destructive Demon Stone Tile Slab (`bloodmagic:dungeon_tile_slab_destructive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Steadfast Demon Stone Tile Slab (`bloodmagic:dungeon_tile_slab_steadfast`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Vengeful Demon Stone Tile Slab (`bloodmagic:dungeon_tile_slab_vengeful`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Steadfast Demon Stone Tiles (`bloodmagic:dungeon_tile_steadfast`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Vengeful Demon Stone Tiles (`bloodmagic:dungeon_tile_vengeful`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Demon Tile Wall (`bloodmagic:dungeon_tile_wall`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Corrosive Demon Tile Wall (`bloodmagic:dungeon_tile_wall_corrosive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Destructive Demon Tile Wall (`bloodmagic:dungeon_tile_wall_destructive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Steadfast Demon Tile Wall (`bloodmagic:dungeon_tile_wall_steadfast`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Vengeful Demon Tile Wall (`bloodmagic:dungeon_tile_wall_vengeful`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Accented Demon Stone Tiles (`bloodmagic:dungeon_tilespecial`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Corrosive Accented Demon Stone Tiles (`bloodmagic:dungeon_tilespecial_corrosive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Destructive Accented Demon Stone Tiles (`bloodmagic:dungeon_tilespecial_destructive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Steadfast Accented Demon Stone Tiles (`bloodmagic:dungeon_tilespecial_steadfast`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Vengeful Accented Demon Stone Tiles (`bloodmagic:dungeon_tilespecial_vengeful`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Dusk Ritual Stone (`bloodmagic:duskritualstone`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Earth Ritual Stone (`bloodmagic:earthritualstone`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Ethereal Mimic (`bloodmagic:ethereal_mimic`) | Missing | mimic blocks not ported |
| Block | Fire Ritual Stone (`bloodmagic:fireritualstone`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Fungal Charge (`bloodmagic:fungal_charge`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Fungal Charge II (`bloodmagic:fungal_charge_2`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Incense Altar (`bloodmagic:incensealtar`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Input Routing Node (`bloodmagic:inputroutingnode`) | Same | exact-filter routing test |
| Block | Demon Inversion Pillar (`bloodmagic:inversion_pillar`) | Missing | demon dungeon content |
| Block | Demon Inversion Pillar Cap (`bloodmagic:inversion_pillar_cap`) | Missing | demon dungeon content |
| Block | Routing Node (`bloodmagic:itemroutingnode`) | Same | routing test network |
| Block | Large Bloodstone Brick (`bloodmagic:largebloodstonebrick`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Dawn Ritual Stone (`bloodmagic:lightritualstone`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Master Ritual Stone (`bloodmagic:masterritualstone`) | Same | Full Spring activated, paused and resumed by redstone |
| Block | Master Routing Node (`bloodmagic:masterroutingnode`) | Same | exact-filter routing moved items, kept across reload |
| Block | Opaque Mimic (`bloodmagic:mimic`) | Missing | mimic blocks not ported |
| Block | Nether Soil (NYI) (`bloodmagic:nether_soil`) | Missing | demon dungeon content |
| Block | Obsidian Path (`bloodmagic:obsidianbrickpath`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Tiled Obsidian Path (`bloodmagic:obsidiantilepath`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Rune of the Orb (`bloodmagic:orbcapacityrune`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Reinforced Rune of the Orb (`bloodmagic:orbcapacityrune2`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Output Routing Node (`bloodmagic:outputroutingnode`) | Same | exact-filter routing test |
| Block | Raw Crystal Cluster (`bloodmagic:rawdemoncrystal`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Block of Raw Demonite (`bloodmagic:rawdemoniteblock`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Ritual Stone (`bloodmagic:ritualstone`) | Same | Full Spring structure formed and broke |
| Block | Rune of Sacrifice (`bloodmagic:sacrificerune`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Reinforced Rune of Sacrifice (`bloodmagic:sacrificerune2`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Rune of Self Sacrifice (`bloodmagic:selfsacrificerune`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Reinforced Rune of Self Sacrifice (`bloodmagic:selfsacrificerune2`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Shaped Charge (`bloodmagic:shaped_charge`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Tunneling Shaped Charge (`bloodmagic:shaped_charge_deep`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Hellfire Forge (`bloodmagic:soulforge`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Special Lock (`bloodmagic:special_dungeon_seal`) | Missing | demon dungeon content |
| Block | Speed Rune (`bloodmagic:speedrune`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Reinforced Speed Rune (`bloodmagic:speedrune2`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Spikes (`bloodmagic:spikes`) | Missing | demon dungeon content |
| Block | Steadfast Crystal Cluster (`bloodmagic:steadfastdemoncrystal`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Stone Path (`bloodmagic:stonebrickpath`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Tiled Stone Path (`bloodmagic:stonetilepath`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Saturated Tau (`bloodmagic:strong_tau`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Teleposer (`bloodmagic:teleposer`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Controlled Charge (`bloodmagic:veinmine_charge`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Controlled Charge II (`bloodmagic:veinmine_charge_2`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Vengeful Crystal Cluster (`bloodmagic:vengefuldemoncrystal`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Water Ritual Stone (`bloodmagic:waterritualstone`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Tau Fruit (`bloodmagic:weak_tau`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Wooden Path (`bloodmagic:woodbrickpath`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Tiled Wooden Path (`bloodmagic:woodtilepath`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Worn Stone Path (`bloodmagic:wornstonebrickpath`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Tiled Worn Stone Path (`bloodmagic:wornstonetilepath`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Awakened Activation Crystal (`bloodmagic:activationcrystalawakened`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Creative Activation Crystal (`bloodmagic:activationcrystalcreative`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Weak Activation Crystal (`bloodmagic:activationcrystalweak`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Advanced Cutting Fluid (`bloodmagic:advancedcuttingfluid`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Inscription Tool: Air (`bloodmagic:airscribetool`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Air Sigil (`bloodmagic:airsigil`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Alchemy Flask (`bloodmagic:alchemy_flask`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Lingering Alchemy Flask (`bloodmagic:alchemy_flask_lingering`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Splash Alchemy Flask (`bloodmagic:alchemy_flask_throwable`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Amethyst Throwing Dagger (`bloodmagic:amethystthrowingdagger`) | Missing | throwing daggers not ported |
| Item | Apprentice Blood Orb (`bloodmagic:apprenticebloodorb`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Arcane Ashes (`bloodmagic:arcaneashes`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Archmage's Blood Orb (`bloodmagic:archmagebloodorb`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Standard Lengthening Catalyst (`bloodmagic:averagelengtheningcatalyst`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Standard Power Catalyst (`bloodmagic:averagepowercatalyst`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Demon Will (`bloodmagic:basemonstersoul`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Demon Will (`bloodmagic:basemonstersoul_corrosive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Demon Will (`bloodmagic:basemonstersoul_destructive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Demon Will (`bloodmagic:basemonstersoul_steadfast`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Demon Will (`bloodmagic:basemonstersoul_vengeful`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Basic Cutting Fluid (`bloodmagic:basiccuttingfluid`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Blank Slate (`bloodmagic:blankslate`) | Same | crafted in the Blood Altar in game |
| Item | Hellforged Record (`bloodmagic:bleedingedge`) | Missing | not ported |
| Item | Sigil of the Blood Lamp (`bloodmagic:bloodlightsigil`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Iron Tip (`bloodmagic:bow_power_anointment`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Iron Tip II (`bloodmagic:bow_power_anointment_2`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Iron Tip III (`bloodmagic:bow_power_anointment_3`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Iron Tip L (`bloodmagic:bow_power_anointment_l`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Iron Tip II (`bloodmagic:bow_power_anointment_strong`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Iron Tip XL (`bloodmagic:bow_power_anointment_xl`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Archer's Polish (`bloodmagic:bow_velocity_anointment`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Archer's Polish II (`bloodmagic:bow_velocity_anointment_2`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Archer's Polish III (`bloodmagic:bow_velocity_anointment_3`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Archer's Polish L (`bloodmagic:bow_velocity_anointment_l`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Archer's Polish XL (`bloodmagic:bow_velocity_anointment_xl`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Coal Sand (`bloodmagic:coalsand`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Combinational Catalyst (`bloodmagic:combinationalcatalyst`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Filter Parts (`bloodmagic:componentframeparts`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Copper Fragment (`bloodmagic:copperfragment`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Copper Gravel (`bloodmagic:coppergravel`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Copper Sand (`bloodmagic:coppersand`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Corrosive Will Catalyst (`bloodmagic:corrosivecatalyst`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Corrosive Will Crystal (`bloodmagic:corrosivecrystal`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Corrupted Dust (`bloodmagic:corrupted_dust`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Tiny Corrupted Dust (`bloodmagic:corrupted_tinydust`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Simple Cycling Catalyst (`bloodmagic:cyclingcatalyst`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Dagger of Sacrifice (`bloodmagic:daggerofsacrifice`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Demon Will Crystal (`bloodmagic:defaultcrystal`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Demonite Fragment (`bloodmagic:demonitefragment`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Demonite Gravel (`bloodmagic:demonitegravel`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Demonic Slate (`bloodmagic:demonslate`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Demon Will Aura Gauge (`bloodmagic:demonwillgauge`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Destructive Will Catalyst (`bloodmagic:destructivecatalyst`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Destructive Will Crystal (`bloodmagic:destructivecrystal`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Divination Sigil (`bloodmagic:divinationsigil`) | Same | LP readout in chat during the altar test |
| Item | Bucket of Doubt (`bloodmagic:doubt_bucket`) | Missing | demon dungeon content |
| Item | Inscription Tool: Dusk (`bloodmagic:duskscribetool`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Inscription Tool: Earth (`bloodmagic:earthscribetool`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Enhanced Teleposition Focus (`bloodmagic:enhancedteleposerfocus`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Ethereal Slate (`bloodmagic:etherealslate`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Tome of Peritia (`bloodmagic:experiencebook`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Explosive Powder (`bloodmagic:explosivepowder`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Inscription Tool: Fire (`bloodmagic:firescribetool`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Fortuna Extract (`bloodmagic:fortune_anointment`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Fortuna Extract II (`bloodmagic:fortune_anointment_2`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Fortuna Extract III (`bloodmagic:fortune_anointment_3`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Fortuna Extract L (`bloodmagic:fortune_anointment_l`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Fortuna Extract XL (`bloodmagic:fortune_anointment_xl`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Ancient Debris Fragment (`bloodmagic:fragment_netherite_scrap`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Primitive Fuel Cell (`bloodmagic:furnacecell_primitive`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Gold Fragment (`bloodmagic:goldfragment`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Gold Gravel (`bloodmagic:goldgravel`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Gold Sand (`bloodmagic:goldsand`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Ancient Debris Gravel (`bloodmagic:gravel_netherite_scrap`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Sigil of the Green Grove (`bloodmagic:growthsigil`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Hellforged Explosive Cell (`bloodmagic:hellforged_explosive_cell`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Hellforged Resonator (`bloodmagic:hellforged_resonator`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Intricate Hellforged Parts (`bloodmagic:hellforgedparts`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Miner's Secrets (`bloodmagic:hidden_knowledge_anointment`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Miner's Secrets II (`bloodmagic:hidden_knowledge_anointment_2`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Miner's Secrets III (`bloodmagic:hidden_knowledge_anointment_3`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Miner's Secrets L (`bloodmagic:hidden_knowledge_anointment_l`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Miner's Secrets XL (`bloodmagic:hidden_knowledge_anointment_xl`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Holy Water (`bloodmagic:holy_water_anointment`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Holy Water II (`bloodmagic:holy_water_anointment_2`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Holy Water III (`bloodmagic:holy_water_anointment_3`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Holy Water L (`bloodmagic:holy_water_anointment_l`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Holy Water XL (`bloodmagic:holy_water_anointment_xl`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Sigil of the Frozen Lake (`bloodmagic:icesigil`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Imbued Slate (`bloodmagic:infusedslate`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Hellforged Ingot (`bloodmagic:ingot_hellforged`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Intermediate Cutting Fluid (`bloodmagic:intermediatecuttingfluid`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Iron Fragment (`bloodmagic:ironfragment`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Iron Gravel (`bloodmagic:irongravel`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Iron Sand (`bloodmagic:ironsand`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Composite Item Filter (`bloodmagic:itemrouterfiltercomposite`) | Missing | composite filter not ported |
| Item | Enchantments Item Filter (`bloodmagic:itemrouterfilterenchant`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Standard Item Filter (`bloodmagic:itemrouterfilterexact`) | Same | routing moved only the filtered item |
| Item | Mod Item Filter (`bloodmagic:itemrouterfiltermoditems`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Tag Item Filter (`bloodmagic:itemrouterfilteroredict`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Lava Crystal (`bloodmagic:lavacrystal`) | Engine-blocked | not a furnace fuel: Sunrise has no per-stack burn time that can drain LP ([sunrise#8076](https://github.com/sunrise-org/sunrise/issues/8076)) |
| Item | Lava Sigil (`bloodmagic:lavasigil`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Bucket of Life (`bloodmagic:life_essence_bucket`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Living Boots (`bloodmagic:livingboots`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Living Helmet (`bloodmagic:livinghelmet`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Living Leggings (`bloodmagic:livingleggings`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Living Chestplate (`bloodmagic:livingplate`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Plunderer's Glint (`bloodmagic:looting_anointment`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Plunderer's Glint II (`bloodmagic:looting_anointment_2`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Plunderer's Glint III (`bloodmagic:looting_anointment_3`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Plunderer's Glint L (`bloodmagic:looting_anointment_l`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Plunderer's Glint XL (`bloodmagic:looting_anointment_xl`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Magician's Blood Orb (`bloodmagic:magicianbloodorb`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Master Blood Orb (`bloodmagic:masterbloodorb`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Basic Routing Logic Upgrade (`bloodmagic:mastercore`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Basic Routing Speed Upgrade (`bloodmagic:mastercorespeed`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Honing Oil (`bloodmagic:melee_anointment`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Honing Oil II (`bloodmagic:melee_anointment_2`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Honing Oil III (`bloodmagic:melee_anointment_3`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Honing Oil L (`bloodmagic:melee_anointment_l`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Honing Oil XL (`bloodmagic:melee_anointment_xl`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Foreman's Key (`bloodmagic:mineentrancekey`) | Missing | dungeon keys not ported |
| Item | Miner's Key (`bloodmagic:minekey`) | Missing | dungeon keys not ported |
| Item | Sigil of the Fast Miner (`bloodmagic:miningsigil`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Small Lengthening Catalyst (`bloodmagic:mundanelengtheningcatalyst`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Small Power Catalyst (`bloodmagic:mundanepowercatalyst`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Node Router (`bloodmagic:noderouter`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Plant Oil (`bloodmagic:plantoil`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Reinforced Resonator (`bloodmagic:primitive_crystalline_resonator`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Reinforced Explosive Cell (`bloodmagic:primitive_explosive_cell`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Primitive Hydration Cell (`bloodmagic:primitive_hydration_cell`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Dexterity Alkahest (`bloodmagic:quick_draw_anointment`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Dexterity Alkahest II (`bloodmagic:quick_draw_anointment_2`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Dexterity Alkahest III (`bloodmagic:quick_draw_anointment_3`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Dexterity Alkahest L (`bloodmagic:quick_draw_anointment_l`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Dexterity Alkahest XL (`bloodmagic:quick_draw_anointment_xl`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Raw Will Catalyst (`bloodmagic:rawcatalyst`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Raw Demonite (`bloodmagic:rawdemonite`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Air Reagent (`bloodmagic:reagentair`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Binding Reagent (`bloodmagic:reagentbinding`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Blood Lamp Reagent (`bloodmagic:reagentbloodlight`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Mining Reagent (`bloodmagic:reagentfastminer`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Frost Reagent (`bloodmagic:reagentfrost`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Growth Reagent (`bloodmagic:reagentgrowth`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Holding Reagent (`bloodmagic:reagentholding`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Lava Reagent (`bloodmagic:reagentlava`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Magnetism Reagent (`bloodmagic:reagentmagnetism`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Sight Reagent (`bloodmagic:reagentsight`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Suppression Reagent (`bloodmagic:reagentsuppression`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Teleposition Reagent (`bloodmagic:reagentteleposition`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Void Reagent (`bloodmagic:reagentvoid`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Water Reagent (`bloodmagic:reagentwater`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Reinforced Slate (`bloodmagic:reinforcedslate`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Reinforced Teleposition Focus (`bloodmagic:reinforcedteleposerfocus`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Crystal Resonator (`bloodmagic:resonator`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Ritual Diviner (`bloodmagic:ritualdiviner`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Ritual Diviner [Dusk] (`bloodmagic:ritualdivinerdusk`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Ritual Tinkerer (`bloodmagic:ritualtinkerer`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Sacrificial Knife (`bloodmagic:sacrificialdagger`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Saltpeter (`bloodmagic:saltpeter`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Hellforged Sand (`bloodmagic:sand_hellforged`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Netherite Scrap Sand (`bloodmagic:sand_netherite`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Sanguine Reverter (`bloodmagic:sanguinereverter`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Seer's Sigil (`bloodmagic:seersigil`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Sigil of Holding (`bloodmagic:sigilofholding`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Sigil of Magnetism (`bloodmagic:sigilofmagnetism`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Sigil of Suppression (`bloodmagic:sigilofsuppression`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Soft Coating (`bloodmagic:silk_touch_anointment`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Soft Coating L (`bloodmagic:silk_touch_anointment_l`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Soft Coating XL (`bloodmagic:silk_touch_anointment_xl`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Simple Catalyst (`bloodmagic:simplecatalyst`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Iron Key (`bloodmagic:simplekey`) | Missing | dungeon keys not ported |
| Item | Slate Ampoule (`bloodmagic:slate_ampoule`) | Missing | not ported |
| Item | Slate-infused Vial (`bloodmagic:slate_vial`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Slow-burning Oil (`bloodmagic:smelting_anointment`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Slow-burning Oil L (`bloodmagic:smelting_anointment_l`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Slow-burning Oil XL (`bloodmagic:smelting_anointment_xl`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Sentient Axe (`bloodmagic:soulaxe`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Common Tartaric Gem (`bloodmagic:soulgemcommon`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Greater Tartaric Gem (`bloodmagic:soulgemgreater`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Lesser Tartaric Gem (`bloodmagic:soulgemlesser`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Petty Tartaric Gem (`bloodmagic:soulgempetty`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Sentient Pickaxe (`bloodmagic:soulpickaxe`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Sentient Scythe (`bloodmagic:soulscythe`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Sentient Shovel (`bloodmagic:soulshovel`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Soul Snare (`bloodmagic:soulsnare`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Sentient Sword (`bloodmagic:soulsword`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Standard Filling Agent (`bloodmagic:standardfillingagent`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Steadfast Will Catalyst (`bloodmagic:steadfastcatalyst`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Steadfast Will Crystal (`bloodmagic:steadfastcrystal`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Strengthened Catalyst (`bloodmagic:strengthenedcatalyst`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Sulfur (`bloodmagic:sulfur`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Synthetic Upgrade Point (`bloodmagic:syntheticpoint`) | Missing | Living Armour trainer items not ported |
| Item | Tau Oil (`bloodmagic:tauoil`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Teleposition Focus (`bloodmagic:teleposerfocus`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Teleposition Sigil (`bloodmagic:telepositionsigil`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Iron Throwing Dagger (`bloodmagic:throwing_dagger`) | Missing | throwing daggers not ported |
| Item | Syringe Throwing Dagger (`bloodmagic:throwing_dagger_syringe`) | Missing | throwing daggers not ported |
| Item | Tipped Amethyst Throwing Dagger (`bloodmagic:tippedamethystthrowingdagger`) | Missing | throwing daggers not ported |
| Item | Living Armour Upgrade Scraps (`bloodmagic:upgradescraps`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Living Armour Upgrade Tome (`bloodmagic:upgradetome`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Living Armour Training Bracelet (`bloodmagic:upgradetrainer`) | Missing | Living Armour trainer not ported |
| Item | Vengeful Will Catalyst (`bloodmagic:vengefulcatalyst`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Vengeful Will Crystal (`bloodmagic:vengefulcrystal`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Void Essence (`bloodmagic:voiding_anointment`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Void Essence L (`bloodmagic:voiding_anointment_l`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Void Essence XL (`bloodmagic:voiding_anointment_xl`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Void Sigil (`bloodmagic:voidsigil`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Inscription Tool: Water (`bloodmagic:waterscribetool`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Water Sigil (`bloodmagic:watersigil`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Weak Blood Orb (`bloodmagic:weakbloodorb`) | Same | bound; Soul Network LP kept across a restart |
| Item | Weak Blood Shard (`bloodmagic:weakbloodshard`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Weak Filling Agent (`bloodmagic:weakfillingagent`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Repairing Salve (`bloodmagic:weapon_repair_anointment`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Repairing Salve II (`bloodmagic:weapon_repair_anointment_2`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Repairing Salve III (`bloodmagic:weapon_repair_anointment_3`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Repairing Salve L (`bloodmagic:weapon_repair_anointment_l`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Repairing Salve XL (`bloodmagic:weapon_repair_anointment_xl`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Alchemy Array (`bloodmagic:alchemyarray`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Blood Light (`bloodmagic:bloodlight`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Spectral Block (`bloodmagic:spectral`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Block | Life Essence (`bloodmagic:life_essence_fluid`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Item | Bucket of Life (`bloodmagic:life_essence_fluid_bucket`) | Untested | registered with model, texture and recipes; no in-game check recorded |
| Ritual | The Assembly of the High Altar | Missing | not ported |
| Ritual | Ritual of the Shepherd | Untested | ported with its will effects; no in-game check recorded |
| Ritual | Ritual of Living Evolution | Untested | ported with its will effects; no in-game check recorded |
| Ritual | Le Vulcanos Frigius | Missing | not ported |
| Ritual | Reverence of the Condor | Untested | ported with its will effects; no in-game check recorded |
| Ritual | Ritual of Containment | Missing | not ported |
| Ritual | Rhythm of the Beating Anvil | Missing | not ported |
| Ritual | Ritual of the Crusher | Untested | ported with its will effects; no in-game check recorded |
| Ritual | Crack of the Fractured Crystal | Untested | ported with its will effects; no in-game check recorded |
| Ritual | Resonance of the Faceted Crystal | Untested | ported with its will effects; no in-game check recorded |
| Ritual | Penance of the Leadened Soul | Untested | ported with its will effects; no in-game check recorded |
| Ritual | Focus of the Ellipsoid | Untested | ported with its will effects; no in-game check recorded |
| Ritual | Aura of Expulsion | Missing | not ported |
| Ritual | Ritual of the Feathered Knife | Untested | ported with its will effects; no in-game check recorded |
| Ritual | Crash of The Timberman | Untested | ported with its will effects; no in-game check recorded |
| Ritual | Gathering of the Forsaken Souls | Untested | ported with its will effects; no in-game check recorded |
| Ritual | Ritual of the Satiated Stomach | Untested | ported with its will effects; no in-game check recorded |
| Ritual | Ritual of the Geode's Bounty | Untested | ported with its will effects; no in-game check recorded |
| Ritual | Ritual of the Green Grove | Differs | growth works in code; the steadfast-will seed planting is missing |
| Ritual | The Sinner's Burden | Untested | ported with its will effects; no in-game check recorded |
| Ritual | Reap of the Harvest Moon | Untested | ported with its will effects; no in-game check recorded |
| Ritual | Ritual of Interdiction | Missing | not ported |
| Ritual | Ritual of the High Jump | Untested | ported with its will effects; no in-game check recorded |
| Ritual | Serenade of the Nether | Untested | ported with its will effects; no in-game check recorded |
| Ritual | Ritual of Magnetism | Untested | ported with its will effects; no in-game check recorded |
| Ritual | Mark of the Falling Tower | Missing | not ported |
| Ritual | Domain of The Filler | Untested | ported with its will effects; no in-game check recorded |
| Ritual | The Gate of the Fold | Missing | not ported |
| Ritual | Hymn of Siphoning | Missing | not ported |
| Ritual | Ritual of Regeneration | Untested | ported with its will effects; no in-game check recorded |
| Ritual | Edge of the Hidden Realm | Missing | not ported |
| Ritual | Ritual of Speed | Untested | ported with its will effects; no in-game check recorded |
| Ritual | Dawn of the New Moon | Untested | ported with its will effects; no in-game check recorded |
| Ritual | Pathway to the Endless Realm | Missing | not ported |
| Ritual | Ritual of Suppression | Missing | not ported |
| Ritual | Sound of the Cleansing Soul | Untested | ported with its will effects; no in-game check recorded |
| Ritual | Ritual of the Full Spring | Same | activated, paused and resumed by redstone in game |
| Ritual | Well of Suffering | Untested | ported with its will effects; no in-game check recorded |
| Ritual | Yawning of the Void | Untested | ported with its will effects; no in-game check recorded |
| Ritual | Call of the Zephyr | Untested | ported with its will effects; no in-game check recorded |
| Mechanic | Sacrifice and the Soul Network (LP, orbs, binding) | Same | LP and binding kept across a restart in game |
| Mechanic | Blood Altar tiers, runes and upgrades | Untested | unit-tested structure and upgrade maths; tiers above 1 not checked in game |
| Mechanic | Blood Altar comparator output | Differs | stays unpowered with bloodstone beneath the altar |
| Mechanic | Item routing: exact filter | Same | moved items in game, kept across reload |
| Mechanic | Item routing: tag, mod and enchantment filters | Untested | ported; no in-game check recorded |
| Mechanic | Item routing: beams drawn between linked nodes | Missing | not drawn |
| Mechanic | Alchemy arrays (crafting, binding, effect arrays) | Differs | work in code; the binding array draws one circle, not Java's five sweeping ones |
| Mechanic | Alchemy Table, Hellfire Forge and their recipes | Untested | unit-tested matching and ticks; no in-game check recorded |
| Mechanic | Alchemical Reaction Chamber recipes and tools | Same | processed a recipe in game; kept across reload |
| Mechanic | Alchemy flasks and Blood Magic potion effects | Untested | ported; no in-game check recorded |
| Mechanic | Anointments | Untested | ported; no in-game check recorded |
| Mechanic | Will-power anointment effect | Missing | not ported |
| Mechanic | Explosive charges | Untested | ported; no in-game check recorded |
| Mechanic | Anointed explosive charges (Hellfire Forge) | Missing | not made |
| Mechanic | Demon will aura, crystals, Crucible, Crystallizer, Pylon | Untested | ported; no in-game check recorded |
| Mechanic | Demon Crystallizer catalysts | Missing | not ported |
| Mechanic | Sentient tools and will drops | Untested | ported; no in-game check recorded |
| Mechanic | Demon-will mobs | Missing | not ported |
| Mechanic | Living Armour upgrades and downgrades | Untested | ported; no in-game check recorded |
| Mechanic | Living Armour Elytra upgrade | Missing | not ported |
| Mechanic | Living Armour jump bonuses | Missing | not ported |
| Mechanic | Living Armour tome combining recipe | Missing | not ported |
| Mechanic | Fire Fuse, Soft Fall and Sacrificial Lamb effects | Engine-blocked | an effect tick cannot change the world yet ([sunrise#8067](https://github.com/sunrise-org/sunrise/issues/8067)); they run through other hooks as a workaround |
| Mechanic | Teleposer and Teleposition sigil | Untested | ported; no in-game check recorded |
| Mechanic | Sigils (other than Divination) | Untested | ported; no in-game check recorded |
| Mechanic | Sigil of Holding model showing the selected sigil | Differs | the model does not change with the selected sigil |
| Mechanic | Incense Altar and tranquility | Untested | ported; no in-game check recorded |
| Mechanic | Tau tranquility value | Missing | not counted |
| Mechanic | Plant Leech (corrosive Green Grove) | Missing | not ported |
| Mechanic | Ritual Diviner hologram, Dawn Ritual Diviner, Tinkerer range hologram | Missing | not drawn |
| Mechanic | Imperfect rituals | Missing | not ported |
| GUI | HUD (altar, incense, Holding sigil readouts) | Untested | ported; no in-game check recorded |
| GUI | HUD editor (moving the HUD elements) | Missing | not ported |
| GUI | Alchemy Table, Hellfire Forge, ARC, routing, holding screens | Untested | ARC screen used in game; others not checked |
| World gen | Demon dungeons | Missing | not generated |
| World gen | Meteors | Missing | not generated |
| Command | /bloodmagic commands | Missing | not ported |
| Config | Config file (sacrifice values, sigil costs...) | Differs | Java's defaults are compiled in; no config file |
| Integration | JEI recipe categories | Missing | not ported |
| Integration | Jade tooltips | Missing | not ported |
| Integration | Guide (Sanguine Scientiem via GuideME) | Untested | 227 W-guide pages generated from the book; not reviewed in game |
| Advancements | Blood Magic advancements | Missing | not ported |
