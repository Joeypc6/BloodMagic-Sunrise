"""Writes Blood Magic's assets/ and data/ for the Sunrise port (bloodmagic-fork/), milestone 1, from the Java mod's
own source tree (WayofTime/BloodMagic, branch 1.20.1, CC BY 4.0: its textures, models, lang, recipes, loot and tags).
Milestone 2 adds the alchemy array, Arcane Ashes, the sigils' reagents, the array recipes and their circle textures.

What it writes, for the content milestone 1 ports (the `BLOCKS`, `ITEMS` and `FLUIDS` lists below):

- `data/bloodmagic/sunrise/block|item|fluid/*.json`: the declarations, from the Java blocks' and items' properties
  (BlockAltar, BlockBloodRune, BloodstoneBlock: strength 2.0/5.0, stone sounds, requiresCorrectToolForDrops; the
  altar's 12-pixel BODY shape; items that stack to 1 as `Item.Properties().stacksTo(1)` says);
- the 1.20.1 data in 26.3's form: `recipes/` to `recipe/` (ingredients as `"id"` / `"#tag"` strings, `forge:` tags as
  their `c:` names, results as `{"id", "count"}`), `loot_tables/` to `loot_table/`, `tags/blocks` to `tags/block`,
  keeping only what names ported content (a recipe that needs an item not ported yet is left for its milestone);
- the Blood Altar's own recipes (`bloodmagic:altar`, RecipeBloodAltar's fields) in the same form;
- the client: blockstates, block and item models, their textures (only what the ported models reach), the 26.3
  item definitions (`assets/bloodmagic/items/`), an atlas source for `textures/models/` (the altar's OBJ texture),
  and the full English lang file.

Usage: python -I make_fork_content.py [path to the BloodMagic 1.20.1 checkout]
"""

import json
import re
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
JAVA = sys.argv[1] if len(sys.argv) > 1 else "Z:/AE2Converter-build/tmp/bloodmagic-java/src"
RES = [os.path.join(JAVA, "src", "generated", "resources"), os.path.join(JAVA, "src", "main", "resources")]
NS = "bloodmagic"

RUNES = [
    "blankrune", "speedrune", "sacrificerune", "selfsacrificerune", "dislocationrune", "altarcapacityrune",
    "bettercapacityrune", "orbcapacityrune", "accelerationrune", "chargingrune",
    "speedrune2", "sacrificerune2", "selfsacrificerune2", "dislocationrune2", "altarcapacityrune2",
    "bettercapacityrune2", "orbcapacityrune2", "accelerationrune2", "chargingrune2",
]
# Properties.of().strength(2.0F, 5.0F).sound(SoundType.STONE).requiresCorrectToolForDrops() (BlockAltar,
# BlockBloodRune, BloodstoneBlock).
STONE_LIKE = {"hardness": 2.0, "explosion_resistance": 5.0, "sounds": "minecraft:stone", "requires_tool": True}
BLOCKS = {
    # BlockAltar: BODY = Block.box(0, 0, 0, 16, 12, 16); a block entity (declared in code), drawn by its OBJ model.
    "altar": {"template": "minecraft:stone", "properties": dict(STONE_LIKE, occludes=False),
              "shapes": {"default": [[0, 0, 0, 1, 0.75, 1]]}},
    "largebloodstonebrick": {"template": "minecraft:stone", "properties": dict(STONE_LIKE)},
    "bloodstonebrick": {"template": "minecraft:stone", "properties": dict(STONE_LIKE)},
    # BlockAlchemyArray (milestone 2): strength(1.0F, 0).noCollission().ignitedByLava(), BODY = box(1, 0, 1, 15, 1, 15),
    # ENTITYBLOCK_ANIMATED (src/array.rs draws the circle); no block item (only Arcane Ashes place it).
    "alchemyarray": {"template": "minecraft:stone", "item": False,
                     "properties": {"hardness": 1.0, "explosion_resistance": 0.0, "sounds": "minecraft:stone",
                                    "requires_tool": False, "occludes": False,
                                    "render_shape": "ENTITYBLOCK_ANIMATED", "ignited_by_lava": True},
                     "shapes": {"default": [[1 / 16, 0, 1 / 16, 15 / 16, 1 / 16, 15 / 16]]},
                     "collision_shapes": {"default": []}},
    # BlockAlchemyTable: strength(2.0F, 5.0F).noOcclusion().requiresCorrectToolForDrops(), BODY = box(1, 0, 1, 15, 15, 15),
    # DIRECTION (horizontal) and INVISIBLE (the second half); its item places both (src/table.rs).
    "alchemytable": {"template": "minecraft:stone",
                     "state_properties": {"direction": {"type": "enum", "values": ["north", "south", "west", "east"]},
                                          "invisible": {"type": "enum", "values": ["false", "true"]}},
                     "properties": dict(STONE_LIKE, occludes=False),
                     "shapes": {"default": [[1 / 16, 0, 1 / 16, 15 / 16, 15 / 16, 15 / 16]]}},
}
for rune in RUNES:
    BLOCKS[rune] = {"template": "minecraft:stone", "properties": dict(STONE_LIKE)}
# Milestone 2. BlockIncenseAltar: strength(2.0F, 5.0F).requiresCorrectToolForDrops(), BODY = box(5, 0, 5, 12, 16, 12).
BLOCKS["incensealtar"] = {"template": "minecraft:stone", "properties": dict(STONE_LIKE, occludes=False),
                          "shapes": {"default": [[5 / 16, 0, 5 / 16, 12 / 16, 1, 12 / 16]]}}
# BlockPath (IIncensePath, levels 2, 4, 6, 8): strength(2.0F, 5.0F).requiresCorrectToolForDrops().
PATHS = {"woodbrickpath": 2, "woodtilepath": 2, "stonebrickpath": 4, "stonetilepath": 4,
         "wornstonebrickpath": 6, "wornstonetilepath": 6, "obsidianbrickpath": 8, "obsidiantilepath": 8}
for path in PATHS:
    BLOCKS[path] = {"template": "minecraft:stone", "properties": dict(STONE_LIKE)}
# Milestone 3: BlockRitualStone (blank and the six elements; Java names dawn "lightritualstone") and
# BlockMasterRitualStone, all strength(2.0F, 5.0F).sound(STONE).requiresCorrectToolForDrops().
RITUAL_STONES = {"ritualstone": "blank", "waterritualstone": "water", "fireritualstone": "fire",
                 "earthritualstone": "earth", "airritualstone": "air", "duskritualstone": "dusk",
                 "lightritualstone": "dawn"}
for stone in list(RITUAL_STONES) + ["masterritualstone"]:
    BLOCKS[stone] = {"template": "minecraft:stone", "properties": dict(STONE_LIKE)}
# Demon will: BlockSoulForge (the Hellfire Forge), strength(2.0F, 5.0F).requiresCorrectToolForDrops(),
# BODY = box(1, 0, 1, 15, 12, 15).
# BlockDemonCrucible: strength(2.0F, 5.0F).requiresCorrectToolForDrops(), BODY = box(1, 0, 1, 15, 12, 15).
BLOCKS["demoncrucible"] = {"template": "minecraft:stone", "properties": dict(STONE_LIKE, occludes=False),
                           "shapes": {"default": [[1 / 16, 0, 1 / 16, 15 / 16, 12 / 16, 15 / 16]]}}
# BlockDemonCrystal (one per will type): strength(2.0F, 5.0F).requiresCorrectToolForDrops(), ATTACHED (the face it
# grows from, UP by default) and AGE 0..6; its shape is the first of Java's boxes for its face. Block entities and
# placement in code (src/crystal.rs); loot by age (Java's generated tables).
CRYSTAL_BOXES = {"up": [6, 0, 5, 10, 13, 9], "down": [6, 3, 7, 10, 16, 11], "north": [6, 5, 3, 10, 9, 16],
                 "south": [6, 7, 0, 10, 11, 13], "east": [0, 6, 5, 13, 10, 9], "west": [3, 6, 5, 16, 10, 9]}
for cluster in ("rawdemoncrystal", "corrosivedemoncrystal", "destructivedemoncrystal", "vengefuldemoncrystal",
                "steadfastdemoncrystal"):
    BLOCKS[cluster] = {
        "template": "minecraft:stone", "properties": dict(STONE_LIKE, occludes=False),
        "state_properties": {"attached": {"type": "enum", "values": ["down", "up", "north", "south", "west", "east"]},
                             "age": {"type": "enum", "values": [str(i) for i in range(7)]}},
        "default_state": {"attached": "up", "age": "0"},
        "shapes": {"properties": ["attached"],
                   "values": {k: [[v / 16 for v in b]] for k, b in CRYSTAL_BOXES.items()}}}
# BlockDemonCrystallizer and BlockDemonPylon: strength(2.0F, 5.0F).requiresCorrectToolForDrops(), BODY = box(2, 2, 2,
# 14, 16, 14); their block entities in code.
for name in ("demoncrystallizer", "demonpylon"):
    BLOCKS[name] = {"template": "minecraft:stone", "properties": dict(STONE_LIKE, occludes=False),
                    "shapes": {"default": [[2 / 16, 2 / 16, 2 / 16, 14 / 16, 1, 14 / 16]]}}
# BlockBloodLight: noCollission().lightLevel(15).ignitedByLava(), BODY = box(7, 7, 7, 9, 9, 9), ENTITYBLOCK_ANIMATED
# (nothing drawn but its dust, src/bloodlight.rs); no item, no drops.
BLOCKS["bloodlight"] = {"template": "minecraft:stone", "item": False,
                        "properties": {"hardness": 0.0, "explosion_resistance": 0.0, "sounds": "minecraft:stone",
                                       "requires_tool": False, "occludes": False, "light": 15,
                                       "render_shape": "ENTITYBLOCK_ANIMATED", "ignited_by_lava": True},
                        "shapes": {"default": [[7 / 16, 7 / 16, 7 / 16, 9 / 16, 9 / 16, 9 / 16]]},
                        "collision_shapes": {"default": []}}
# BlockSpectral: METAL sounds, strength(100), noOcclusion().noCollission(), replaceable, no shape; SPECTRAL_STATE
# solid or leaking; its block entity in code (src/spectral.rs). No item, no drops.
BLOCKS["spectral"] = {"template": "minecraft:stone", "item": False,
                      "properties": {"hardness": 100.0, "explosion_resistance": 100.0, "sounds": "minecraft:iron_block",
                                     "requires_tool": False, "occludes": False, "replaceable": True},
                      "state_properties": {"spectral": {"type": "enum", "values": ["solid", "leaking"]}},
                      "default_state": {"spectral": "solid"},
                      "shapes": {"default": []}, "collision_shapes": {"default": []}}
# BlockRoutingNode and its kinds: strength(2.0F, 5.0F).requiresCorrectToolForDrops(), SHAPE = box(6, 6, 6, 10, 10,
# 10), a boolean per face (an arm toward a sturdy solid neighbour); block entities, menus and the router in code
# (src/routing.rs).
for name in ("itemroutingnode", "inputroutingnode", "outputroutingnode", "masterroutingnode"):
    BLOCKS[name] = {"template": "minecraft:stone", "properties": dict(STONE_LIKE, occludes=False),
                    # BlockMasterRoutingNode extends BlockItemRoutingNode: the same arms and shape.
                    "state_properties": {f: {"type": "enum", "values": ["false", "true"]}
                                         for f in ("down", "up", "north", "south", "west", "east")},
                    "default_state": {f: "false" for f in ("down", "up", "north", "south", "west", "east")},
                    "shapes": {"default": [[6 / 16, 6 / 16, 6 / 16, 10 / 16, 10 / 16, 10 / 16]]}}
# BlockTeleposer: strength(2.0F, 5.0F).requiresCorrectToolForDrops(); block entity and menu in code.
BLOCKS["teleposer"] = {"template": "minecraft:stone", "properties": dict(STONE_LIKE)}
BLOCKS["soulforge"] = {"template": "minecraft:stone", "properties": dict(STONE_LIKE, occludes=False),
                       "shapes": {"default": [[1 / 16, 0, 1 / 16, 15 / 16, 12 / 16, 15 / 16]]}}

ONE = {"template": "minecraft:paper", "max_stack_size": 1}
DEMON_CRYSTALS = [f"bloodmagic:{t}crystal" for t in ("default", "corrosive", "destructive", "vengeful", "steadfast")]


def sentient_tool(kind):
    components = {"minecraft:max_damage": 520, "minecraft:enchantable": {"value": 50},
                  "minecraft:repairable": {"items": ["bloodmagic:infusedslate"] + DEMON_CRYSTALS}}
    if kind != "sword":
        components["minecraft:tool"] = {"rules": [
            {"blocks": "#minecraft:incorrect_for_netherite_tool", "correct_for_drops": False},
            {"blocks": f"#minecraft:mineable/{kind}", "correct_for_drops": True, "speed": 6.0}]}
    return {"template": f"minecraft:diamond_{kind}", "components": components}


PLAIN = {"template": "minecraft:paper"}


def living_armour(piece, slot, template, durability):
    return {"template": f"minecraft:{template}", "max_stack_size": 1, "components": {
        "minecraft:max_damage": durability,
        "minecraft:repairable": {"items": "bloodmagic:reagentbinding"},
        "minecraft:equippable": {"slot": slot, "asset_id": "bloodmagic:living",
                                 "equip_sound": "minecraft:item.armor.equip_iron"}}}


def living_upgrades():
    """LivingArmorRegistrar's definitions (data/bloodmagic/living_armor/*.json, the downgrades negative), as the Rust
    table src/living_data.rs."""
    root = find(f"data/{NS}/living_armor/health.json")
    if root is None:
        return None
    base = os.path.dirname(root)
    rows = []
    # LivingArmorRegistrar.register: not curios_socket (no Curios), nor the three it defines but never registers.
    unregistered = {"curios_socket.json", "grave_digger.json", "critical_strike.json", "arrow_shot.json"}
    names = sorted(n for n in os.listdir(base) if n.endswith(".json") and n not in unregistered)
    names += sorted("downgrade/" + n for n in os.listdir(os.path.join(base, "downgrade")) if n.endswith(".json"))
    for name in names:
        with open(os.path.join(base, name), encoding="utf8") as f:
            doc = json.load(f)
        levels = ", ".join(f"({l['xp']}, {l['cost']})" for l in doc["levels"])
        bonuses = ", ".join(f'("{k}", &[{", ".join(repr(float(v)) for v in vals)}])'
                            for k, vals in sorted(doc.get("bonuses", {}).items()))
        negative = "true" if name.startswith("downgrade/") else "false"
        rows.append(f'    Def {{ id: "{doc["id"]}", negative: {negative}, levels: &[{levels}], bonuses: &[{bonuses}] }},')
    head = "//! Generated by tools/make_fork_content.py from the Java mod's data/bloodmagic/living_armor (do not edit).\n\n"
    body = "use crate::living::Def;\n\npub const UPGRADES: &[Def] = &[\n" + "\n".join(rows) + "\n];\n"
    return head + body


ITEMS = {
    # ItemBloodOrb (ItemBindableBase: stacksTo(1)).
    "weakbloodorb": ONE, "apprenticebloodorb": ONE, "magicianbloodorb": ONE, "masterbloodorb": ONE,
    "archmagebloodorb": ONE,
    # ItemSacrificialDagger: stacksTo(1).
    "sacrificialdagger": ONE,
    # ItemSigilBase / ItemSigilToggleableBase: stacksTo(1).
    "divinationsigil": ONE, "watersigil": ONE, "lavasigil": ONE, "voidsigil": ONE, "growthsigil": ONE,
    # ItemBase.
    "blankslate": PLAIN, "reinforcedslate": PLAIN, "infusedslate": PLAIN, "demonslate": PLAIN,
    "etherealslate": PLAIN, "weakbloodshard": PLAIN,
    # Milestone 2. ItemArcaneAshes: stacksTo(1).durability(20).
    "arcaneashes": {"template": "minecraft:paper", "max_stack_size": 1,
                    "components": {"minecraft:max_damage": 20, "minecraft:damage": 0}},
    # The reagents of the ported sigils (ItemBase), made by the Alchemy Table.
    "reagentwater": PLAIN, "reagentlava": PLAIN, "reagentvoid": PLAIN, "reagentgrowth": PLAIN,
    # ItemDaggerOfSacrifice: stacksTo(1).
    "daggerofsacrifice": ONE,
    # Milestone 3: the Seer's, Haste (miningsigil), Magnetism, Frost (icesigil) and Air sigils (stacksTo(1)), and
    # their reagents.
    "seersigil": ONE, "miningsigil": ONE, "sigilofmagnetism": ONE, "icesigil": ONE, "airsigil": ONE,
    # ItemSigilSuppression and its reagent.
    "sigilofsuppression": ONE, "reagentsuppression": PLAIN,
    # ItemSigilHolding and its reagent.
    "sigilofholding": ONE, "reagentholding": PLAIN,
    # The routing: the Node Router, the standard (exact item) filter (stacksTo(16)), the master node's two upgrades.
    "noderouter": ONE, "itemrouterfilterexact": {"template": "minecraft:paper", "max_stack_size": 16},
    "itemrouterfilteroredict": {"template": "minecraft:paper", "max_stack_size": 16},
    "itemrouterfiltermoditems": {"template": "minecraft:paper", "max_stack_size": 16},
    "itemrouterfilterenchant": {"template": "minecraft:paper", "max_stack_size": 16},
    "mastercore": PLAIN, "mastercorespeed": PLAIN,
    # The Binding Reagent (ItemBase), for the binding array's recipes.
    "reagentbinding": PLAIN,
    # ItemLivingArmor (ArmorMaterialLiving: diamond's durability, iron's defence and enchantability, repaired with
    # the Binding Reagent), made in the binding array.
    **{f"living{piece}": living_armour(piece, slot, template, durability)
       for piece, slot, template, durability in (("helmet", "head", "iron_helmet", 363), ("plate", "chest", "iron_chestplate", 528),
                                                  ("leggings", "legs", "iron_leggings", 495), ("boots", "feet", "iron_boots", 429))},
    "reagentsight": PLAIN, "reagentfastminer": PLAIN, "reagentmagnetism": PLAIN, "reagentfrost": PLAIN,
    "reagentair": PLAIN,
    # ItemActivationCrystal (stacksTo(1)) and ItemInscriptionTool (stacksTo(1).durability(40)).
    # Demon will: ItemMonsterSoul and ItemSoulGem (stacksTo(1)), ItemSoulSnare (stacksTo(16)).
    "basemonstersoul": ONE, "basemonstersoul_corrosive": ONE, "basemonstersoul_destructive": ONE,
    "basemonstersoul_steadfast": ONE, "basemonstersoul_vengeful": ONE,
    "soulgempetty": ONE, "soulgemlesser": ONE, "soulgemcommon": ONE, "soulgemgreater": ONE,
    "soulsnare": {"template": "minecraft:paper", "max_stack_size": 16},
    # ItemTeleposerFocus (ItemBindableBase: stacksTo(1)), ranges 0, 1 and 2; ItemSigilTeleposition and its reagent.
    "teleposerfocus": ONE, "enhancedteleposerfocus": ONE, "reinforcedteleposerfocus": ONE,
    "telepositionsigil": ONE, "reagentteleposition": PLAIN,
    # ItemSigilBloodLight and its reagent (also what the thrown light carries).
    "bloodlightsigil": ONE, "reagentbloodlight": PLAIN,
    # ItemDemonCrystal (IDiscreteDemonWill, 50 will each), one per will type.
    "defaultcrystal": PLAIN, "corrosivecrystal": PLAIN, "destructivecrystal": PLAIN, "vengefulcrystal": PLAIN,
    "steadfastcrystal": PLAIN,
    # ItemRitualDiviner, plain and dusk (stacksTo(1)).
    "ritualdiviner": ONE, "ritualdivinerdusk": ONE,
    # ItemRitualReader (the Ritual Tinkerer): stacksTo(1).
    "ritualtinkerer": ONE,
    # ItemLavaCrystal (stacksTo(1)), for the weak activation crystal's altar recipe; its LP-burning fuel isn't ported.
    "lavacrystal": ONE,
    "activationcrystalweak": ONE, "activationcrystalawakened": ONE, "activationcrystalcreative": ONE,
    # The sentient tools (BMItemTier.SENTIENT: level 4, speed 6, enchantability 50, durability(520); repaired with
    # imbued slate or a demon crystal). Their attack damage and speed come from src/sentient.rs.
    **{f"soul{kind}": sentient_tool(kind) for kind in ("sword", "axe", "pickaxe", "shovel")},
    # ItemSentientScythe: a hoe underneath.
    "soulscythe": sentient_tool("hoe"),
    # ItemDemonWillGauge: stacksTo(1).
    "demonwillgauge": ONE,
    **{f"{e}scribetool": {"template": "minecraft:paper", "max_stack_size": 1,
                          "components": {"minecraft:max_damage": 40, "minecraft:damage": 0}}
       for e in ("air", "fire", "water", "earth", "dusk")},
}
# BloodMagicFluids.LIFE_ESSENCE_FLUID: a world fluid with a bucket. Sunrise names its block and bucket from the fluid's
# id (bloodmagic:life_essence_fluid, bloodmagic:life_essence_fluid_bucket); the Java ids were life_essence_block and
# life_essence_bucket (README, Workarounds kept).
# The fluid's world block under Java's id `life_essence_block` (`world.block`, sunrise#6118, rollup 241 fdf9d341c1).
# Off while the base is ba1f24e, whose tool refuses the field; set BM_FLUID_BLOCK_ID=1 once the base has it.
FLUID_BLOCK_ID = os.environ.get("BM_FLUID_BLOCK_ID") == "1"
FLUID_BLOCK = "life_essence_block" if FLUID_BLOCK_ID else "life_essence_fluid"
FLUIDS = {
    "life_essence_fluid": {
        "sprite": "bloodmagic:block/lifeessencestill",
        # FluidType: canConvertToSource(false), viscosity 1000 (the defaults otherwise).
        "viscosity": 1000,
        "world": {"source_conversion": False, **({"block": f"{NS}:{FLUID_BLOCK}"} if FLUID_BLOCK_ID else {})},
    },
}
# The demon dungeon's decorative blocks (BloodMagicBlocks: DUNGEONBLOCKS and the DECORATIVE_* registers). Plain ones
# are Block(strength(2, 5), STONE, requiresCorrectToolForDrops); stairs, walls, slabs, gates and pillars take the vanilla
# block of their kind as template (StairBlock, WallBlock, SlabBlock, FenceGateBlock with WoodType.OAK, RotatedPillarBlock).
# BlockPillarCap is a plain block with FACING set to the clicked face (`state_for_placement` in code: PillarCapPart).
METAL_LIKE = {"hardness": 5.0, "explosion_resistance": 6.0, "sounds": "minecraft:iron_block", "requires_tool": True}
FACING = {"facing": {"type": "enum", "values": ["up", "down", "north", "south", "west", "east"]}}
PILLAR_CAPS = []
for _w in ("", "_corrosive", "_destructive", "_steadfast", "_vengeful"):
    for _n in ("dungeon_brick1", "dungeon_brick2", "dungeon_brick3", "dungeon_stone", "dungeon_polished", "dungeon_tile",
               "dungeon_smallbrick", "dungeon_tilespecial"):
        BLOCKS[_n + _w] = {"template": "minecraft:stone", "properties": dict(STONE_LIKE)}
    BLOCKS["dungeon_eye" + _w] = {"template": "minecraft:stone", "properties": dict(STONE_LIKE, light=15)}
    BLOCKS["dungeon_metal" + _w] = {"template": "minecraft:stone", "properties": dict(METAL_LIKE)}
    for _n in ("dungeon_pillar_center", "dungeon_pillar_special"):
        BLOCKS[_n + _w] = {"template": "minecraft:quartz_pillar", "properties": dict(STONE_LIKE)}
    BLOCKS["dungeon_pillar_cap" + _w] = {"template": "minecraft:stone", "properties": dict(STONE_LIKE),
                                         "state_properties": FACING}
    PILLAR_CAPS.append(f"{NS}:dungeon_pillar_cap{_w}")
    _stairs = ["dungeon_polished_stairs", "dungeon_stone_stairs"] + (
        ["dungeon_brick_stairs"] if not _w else ["dungeon_brick1_stairs"])
    for _n in _stairs:
        BLOCKS[_n + _w] = {"template": "minecraft:stone_brick_stairs", "properties": dict(STONE_LIKE)}
    for _n in ("dungeon_brick1_wall", "dungeon_tile_wall", "dungeon_polished_wall", "dungeon_stone_wall"):
        BLOCKS[_n + _w] = {"template": "minecraft:stone_brick_wall", "properties": dict(STONE_LIKE)}
    for _n in ("dungeon_brick1_slab", "dungeon_tile_slab", "dungeon_stone_slab", "dungeon_polished_slab"):
        BLOCKS[_n + _w] = {"template": "minecraft:stone_brick_slab", "properties": dict(STONE_LIKE)}
    for _n in ("dungeon_brick1_gate", "dungeon_polished_gate"):
        BLOCKS[_n + _w] = {"template": "minecraft:oak_fence_gate", "properties": dict(STONE_LIKE)}
BLOCKS["dungeon_regular_cracked_brick1"] = {"template": "minecraft:stone", "properties": dict(STONE_LIKE)}
BLOCKS["dungeon_cracked_brick1"] = {"template": "minecraft:stone", "properties": dict(STONE_LIKE)}
BLOCKS["dungeon_brick_assorted"] = {"template": "minecraft:stone", "properties": dict(
    STONE_LIKE, hardness=20.0, explosion_resistance=50.0)}
BLOCKS["dungeon_ore"] = {"template": "minecraft:stone", "properties": dict(STONE_LIKE, hardness=3.0, explosion_resistance=3.0)}
# PoweredBlock: always a redstone power source of 15 (light 8), as a block of redstone.
BLOCKS["dungeon_emitter"] = {"template": "minecraft:redstone_block", "properties": dict(STONE_LIKE, light=8)}

# Materials (ItemBase: a plain stack of 64): the ore-processing chain (sands, fragments, gravels), dusts, oils, parts,
# the flask catalysts and filling agents. Their use is in recipes (the ARC, the Alchemy Table, furnaces).
for _n in ("coalsand", "coppersand", "goldsand", "ironsand", "sand_hellforged", "sand_netherite",
           "copperfragment", "goldfragment", "ironfragment", "demonitefragment", "fragment_netherite_scrap",
           "coppergravel", "goldgravel", "irongravel", "demonitegravel", "gravel_netherite_scrap",
           "corrupted_dust", "corrupted_tinydust", "sulfur", "saltpeter", "plantoil", "tauoil", "hellforgedparts",
           "componentframeparts", "ingot_hellforged", "rawdemonite", "simplecatalyst", "strengthenedcatalyst",
           "combinationalcatalyst", "cyclingcatalyst", "mundanelengtheningcatalyst", "averagelengtheningcatalyst",
           "mundanepowercatalyst", "averagepowercatalyst", "weakfillingagent", "standardfillingagent",
           # ItemCrystalCatalyst: used in the Demon Crystallizer's recipes (as plain items until its milestone).
           "rawcatalyst", "corrosivecatalyst", "destructivecatalyst", "steadfastcatalyst", "vengefulcatalyst"):
    ITEMS[_n] = PLAIN
ITEMS["slate_vial"] = {"template": "minecraft:paper", "max_stack_size": 16}
# ItemARCToolBase(maxDamage, craftingSpeed[, chanceModifier], willType): the ARC's tools, used up a point per craft.
for _n, _damage in (("explosivepowder", 64), ("resonator", 64), ("primitive_crystalline_resonator", 256),
                    ("hellforged_resonator", 1024), ("basiccuttingfluid", 64), ("intermediatecuttingfluid", 256),
                    ("advancedcuttingfluid", 1024), ("furnacecell_primitive", 128), ("primitive_hydration_cell", 128),
                    ("primitive_explosive_cell", 256), ("hellforged_explosive_cell", 1024), ("sanguinereverter", 32)):
    ITEMS[_n] = {"template": "minecraft:paper", "max_stack_size": 1, "components": {"minecraft:max_damage": _damage}}
# RAW_HELLFORGED_BLOCK ("rawdemoniteblock"): strength(5, 6), METAL.
BLOCKS["rawdemoniteblock"] = {"template": "minecraft:stone", "properties": dict(METAL_LIKE)}

# BlockAlchemicalReactionChamber: strength(2, 5), FACING (horizontal, opposite the placer), LIT and TYPE (the tool's
# will type); its block entity, menu and fluid tanks are in code (arc.rs).
BLOCKS["alchemicalreactionchamber"] = {"template": "minecraft:stone", "properties": dict(STONE_LIKE),
    "state_properties": {"facing": {"type": "enum", "values": ["north", "south", "west", "east"]},
                         "lit": {"type": "enum", "values": ["false", "true"]},
                         "type": {"type": "enum", "values": ["default", "corrosive", "destructive", "vengeful",
                                                             "steadfast"]}}}

# ItemAnointmentProvider / ItemBowAnointmentProvider: flasks of 16; layer 0 (the liquid) tinted with the anointment's
# colour (AnointmentColor), the rest untinted. (name, colour) from BloodMagicItems; effects in code (anoint.rs).
ANOINTMENT_COLOURS = {}
for _line in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "anoint_flasks.rs"), encoding="utf-8"):
    _m = re.match(r'\s*\("([a-z_0-9]+_anointment[a-z_0-9]*)", "[a-z_]+", (0x[0-9A-Fa-f]+|\d+), ', _line)
    if _m:
        ANOINTMENT_COLOURS[_m.group(1)] = int(_m.group(2), 0)
for _n in ANOINTMENT_COLOURS:
    ITEMS[_n] = {"template": "minecraft:paper", "max_stack_size": 16}

# BlockShapedExplosive and its kin: strength(2, 6), METAL; ATTACHED (the face it sits on) with BlockShapedExplosive's
# shapes; an empty loot table (a charge broken by hand drops itself, in code); the fuse and blast in code (charges.rs).
CHARGE_BOXES = {"up": [2, 0, 2, 14, 7, 14], "down": [2, 9, 2, 14, 16, 14], "north": [2, 2, 7, 14, 14, 16],
                "south": [2, 2, 0, 14, 14, 7], "east": [0, 2, 2, 7, 14, 14], "west": [9, 2, 2, 16, 14, 14]}
for _n in ("shaped_charge", "aug_shaped_charge", "shaped_charge_deep", "deforester_charge", "deforester_charge_2",
           "veinmine_charge", "veinmine_charge_2", "fungal_charge", "fungal_charge_2"):
    BLOCKS[_n] = {"template": "minecraft:stone", "properties": dict(METAL_LIKE, hardness=2.0, occludes=False),
                  "state_properties": {"attached": {"type": "enum",
                                                    "values": ["down", "up", "north", "south", "west", "east"]}},
                  "default_state": {"attached": "up"},
                  "shapes": {"properties": ["attached"],
                             "values": {k: [[v / 16 for v in b]] for k, b in CHARGE_BOXES.items()}}}

# ItemLivingTome (its upgrades in `livingStats`, used in code) and ItemLivingTomeScrap (`storedPoints`): one each.
ITEMS["upgradetome"] = ONE
# ItemExperienceBook: one, always shining.
ITEMS["experiencebook"] = {"template": "minecraft:paper", "max_stack_size": 1,
                           "components": {"minecraft:enchantment_glint_override": True}}
ITEMS["upgradescraps"] = ONE

# BlockTau: a crop on farmland (the wheat template: ages 0 to 7, no collision, instant break, crop sounds) with
# BlockTau's shapes; its growth in code (tau.rs). The block item is the seed.
TAU_HEIGHTS = [4, 6, 7, 9, 10, 11, 14, 16]
for _n in ("weak_tau", "strong_tau"):
    BLOCKS[_n] = {"template": "minecraft:wheat",
                  "shapes": {"properties": ["age"],
                             "values": {str(a): [[0, 0, 0, 1, h / 16, 1]] for a, h in enumerate(TAU_HEIGHTS)}}}

# ItemAlchemyFlask (a potion that keeps itself, 8 drinks) and its splash and lingering forms; effects in their potion
# contents, written by code (flask.rs).
ITEMS["alchemy_flask"] = {"template": "minecraft:potion", "max_stack_size": 1, "components": {"minecraft:max_damage": 8}}
ITEMS["alchemy_flask_throwable"] = {"template": "minecraft:splash_potion", "max_stack_size": 1,
                                    "components": {"minecraft:max_damage": 8}}
ITEMS["alchemy_flask_lingering"] = {"template": "minecraft:lingering_potion", "max_stack_size": 1,
                                    "components": {"minecraft:max_damage": 8}}
# The effects a flask recipe may name: vanilla's and the ones the port registers.
PORTED_EFFECTS = {"bloodmagic:soft_fall", "bloodmagic:firefuse", "bloodmagic:sacrificallamb", "bloodmagic:soulfray",
                  "bloodmagic:soulsnare", "bloodmagic:flight", "bloodmagic:gravity", "bloodmagic:heavy_heart",
                  "bloodmagic:grounded", "bloodmagic:suspended", "bloodmagic:passivity", "bloodmagic:bounce",
                  "bloodmagic:obsidian_cloak", "bloodmagic:hard_cloak", "bloodmagic:spectral_sight"}
# BloodMagicPotions: category, colour and attribute modifiers (Grounded's zeroed jump and Suspended's zeroed gravity
# are attributes here; Java sets the motion and noGravity in code).
MORE_EFFECTS = {
    "flight": {"category": "beneficial", "color": 0x23DDE1},
    "gravity": {"category": "harmful", "color": 0x800080, "attribute_modifiers": [
        {"attribute": "minecraft:gravity", "id": "bloodmagic:effect/gravity", "amount": 0.5,
         "operation": "add_multiplied_base"}]},
    "heavy_heart": {"category": "harmful", "color": 0x000000},
    "grounded": {"category": "harmful", "color": 0xBA855B, "attribute_modifiers": [
        {"attribute": "minecraft:jump_strength", "id": "bloodmagic:effect/grounded", "amount": -1.0,
         "operation": "add_multiplied_total"}]},
    "suspended": {"category": "neutral", "color": 0x23DDE1, "attribute_modifiers": [
        {"attribute": "minecraft:gravity", "id": "bloodmagic:effect/suspended", "amount": -1.0,
         "operation": "add_multiplied_total"}]},
    "passivity": {"category": "harmful", "color": 0xFFFFFF},
    "bounce": {"category": "beneficial", "color": 0x57FF2E},
    "obsidian_cloak": {"category": "beneficial", "color": 0x3C1A8D},
    "spectral_sight": {"category": "beneficial", "color": 0x2FB813},
    "hard_cloak": {"category": "beneficial", "color": 0x3C1A8D, "attribute_modifiers": [
        {"attribute": "minecraft:armor_toughness", "id": "bloodmagic:effect/hard_cloak", "amount": 3.0,
         "operation": "add_value"}]},
}

RENAMED = {"bloodmagic:life_essence_bucket": "bloodmagic:life_essence_fluid_bucket"}
if not FLUID_BLOCK_ID:
    RENAMED["bloodmagic:life_essence_block"] = "bloodmagic:life_essence_fluid"

PORTED = {f"{NS}:{n}" for n in list(BLOCKS) + list(ITEMS)} | {
    "bloodmagic:life_essence_fluid", "bloodmagic:life_essence_fluid_bucket", f"{NS}:{FLUID_BLOCK}"}

# AlchemyArrayRegistry.registerBaseArrays: arrays with an effect of their own (not crafting); their recipes' output is a
# placeholder (bedrock). Left for the milestone that ports the effects.
EFFECT_ARRAYS = {"movement", "updraft", "spike", "day", "night", "bounce"}
# AlchemyArrayRegistry.BINDING_ARRAY: AlchemyArrayEffectBinding (lightning, 300 ticks), not ported yet.
BINDING_ARRAY = "bloodmagic:textures/models/alchemyarrays/bindingarray.png"

# Forge's common tags as 26.3 names them (c:).
TAGS = {
    "forge:stone": "c:stones", "forge:glass": "c:glass_blocks", "forge:string": "c:strings",
    "forge:obsidian": "c:obsidians", "forge:gunpowder": "c:gunpowders", "forge:ender_pearls": "c:ender_pearls",
    "forge:cobblestone": "c:cobblestones", "forge:gravel": "c:gravels", "forge:sand": "c:sands",
    "forge:netherrack": "c:netherracks",
}


def tag_name(tag):
    if tag in TAGS:
        return TAGS[tag]
    if tag.startswith("forge:"):
        return "c:" + tag[len("forge:"):]
    return tag


def find(rel):
    for root in RES:
        path = os.path.join(root, *rel.split("/"))
        if os.path.exists(path):
            return path
    return None


def read_json(rel):
    path = find(rel)
    if path is None:
        return None
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def ingredient(value):
    """A 1.20.1 ingredient as 26.3 writes it: an item id, a #tag, or a list of them."""
    if isinstance(value, list):
        out = [ingredient(v) for v in value]
        return out if len(out) > 1 else out[0]
    if "tag" in value:
        return "#" + tag_name(value["tag"])
    if value.get("type") == "forge:partial_nbt" and value.get("item") == "minecraft:potion"             and value.get("nbt") == '{Potion:"minecraft:water"}':
        # A water bottle (src/lib.rs answers `Hooks::ingredient`).
        return {"neoforge:ingredient_type": "bloodmagic:water_bottle"}
    if value.get("type") == "bloodmagic:bloodorb":
        # IngredientBloodOrb: any blood orb of `orb_tier` or higher (src/orbs.rs answers `Hooks::ingredient`).
        return {"neoforge:ingredient_type": "bloodmagic:bloodorb", "orb_tier": value["orb_tier"]}
    if "item" not in value:
        # A custom ingredient type (NBT, fluids): read where its milestone ports it.
        raise ValueError(value)
    return RENAMED.get(value["item"], value["item"])


def names(value):
    """The ids of our own namespace an ingredient or result names."""
    if isinstance(value, list):
        return [n for v in value for n in names(v)]
    if isinstance(value, str):
        return [value] if value.startswith(NS + ":") else []
    if "neoforge:ingredient_type" in value:
        return []
    return names(value.get("id") or value.get("item") or "")


def result(value):
    nbt = value.get("nbt", "")
    if nbt and nbt != "{Damage:0}":
        # An output with a tag (anointed charges, the water bottle, a trainer with stats): not made yet.
        if nbt == '{Potion:"minecraft:water"}':
            return {"id": value["item"], "components": {"minecraft:potion_contents": {"potion": "minecraft:water"}}}
        raise ValueError(nbt)
    out = {"id": RENAMED.get(value["item"], value["item"])}
    if value.get("count", 1) != 1:
        out["count"] = value["count"]
    return out


def convert_recipe(doc):
    kind = doc["type"]
    if kind == "minecraft:crafting_shaped":
        out = {"type": kind, "category": doc.get("category", "misc"), "pattern": doc["pattern"],
               "key": {k: ingredient(v) for k, v in doc["key"].items()}, "result": result(doc["result"])}
        refs = [n for v in out["key"].values() for n in names(v)] + names(out["result"])
    elif kind == "minecraft:crafting_shapeless":
        out = {"type": kind, "category": doc.get("category", "misc"),
               "ingredients": [ingredient(v) for v in doc["ingredients"]], "result": result(doc["result"])}
        refs = [n for v in out["ingredients"] for n in names(v)] + names(out["result"])
    elif kind == "minecraft:stonecutting":
        # 1.20.1: result is an id with a sibling count; 26.3: {"id", "count"}.
        res = {"id": RENAMED.get(doc["result"], doc["result"])}
        if doc.get("count", 1) != 1:
            res["count"] = doc["count"]
        out = {"type": kind, "ingredient": ingredient(doc["ingredient"]), "result": res}
        refs = names(out["ingredient"]) + names(res)
    elif kind in ("minecraft:smelting", "minecraft:blasting"):
        res = doc["result"] if isinstance(doc["result"], dict) else {"item": doc["result"]}
        out = {"type": kind, "category": doc.get("category", "misc"), "ingredient": ingredient(doc["ingredient"]),
               "result": result(res), "experience": doc.get("experience", 0.0),
               "cookingtime": doc.get("cookingtime", 200 if kind == "minecraft:smelting" else 100)}
        refs = names(out["ingredient"]) + names(out["result"])
    elif kind == "bloodmagic:arc":
        # RecipeARC: input (inputsize of it), tool, inputFluid, output, addedoutput ({type, chance, mainchance}: base
        # mainchance + tool bonus * chance), outputFluid, consumeingredient.
        out = {"type": kind, "input": ingredient(doc["input"]), "inputsize": doc.get("inputsize", 1),
               "tool": ingredient(doc["tool"]), "output": result(doc["output"]),
               "consumeingredient": doc.get("consumeingredient", False),
               "addedoutput": [{"output": result(a["type"]), "chance": a.get("chance", 0.0),
                                "mainchance": a.get("mainchance", 0.0)} for a in doc.get("addedoutput", [])]}
        for key in ("inputFluid", "outputFluid"):
            if key in doc:
                fluid = doc[key]
                if "fluid" not in fluid:
                    raise ValueError(fluid)
                out[key] = {"fluid": fluid["fluid"], "amount": fluid["amount"]}
        refs = names(out["input"]) + names(out["tool"]) + names(out["output"]) + [
            n for a in out["addedoutput"] for n in names(a["output"])]
    elif kind.startswith("bloodmagic:flask_potion"):
        # RecipePotionFlaskBase and its kinds: inputs (up to five, shapeless), syphon, ticks, upgradeLevel, and the
        # kind's own fields (effect, baseDuration, lengthDurMod, amplifier, ampDurMod, inputEffect, outputEffect, max,
        # count, output). Effects Blood Magic adds and the port lacks leave the recipe out.
        out = dict(doc)
        out["input"] = [ingredient(v) for v in doc["input"]]
        refs = [n for v in out["input"] for n in names(v)]
        effects = [doc.get("effect")] + list(doc.get("inputEffect", [])) + [o["effect"] for o in doc.get("outputEffect", [])]
        if any(e and e.startswith(NS + ":") and e not in PORTED_EFFECTS for e in effects):
            return None
        if "output" in doc:
            out["output"] = result(doc["output"])
            refs += names(out["output"])
    elif kind == "bloodmagic:livingdowngrade":
        # RecipeLivingDowngrade: the item that, offered to the Penance ritual, gives a Living Armour downgrade.
        out = {"type": kind, "input": ingredient(doc["input"]), "resource": doc["resource"]}
        refs = names(out["input"])
    elif kind == "bloodmagic:altar":
        # RecipeBloodAltar: input, output, upgradeLevel (the altar tier's ordinal), altarSyphon (LP per item),
        # consumptionRate (LP a tick), drainRate (progress lost a tick without blood).
        out = {"type": kind, "input": ingredient(doc["input"]), "output": result(doc["output"]),
               "upgradeLevel": doc["upgradeLevel"], "altarSyphon": doc["altarSyphon"],
               "consumptionRate": doc["consumptionRate"], "drainRate": doc["drainRate"]}
        refs = names(out["input"]) + names(out["output"])
    elif kind == "bloodmagic:alchemytable":
        # RecipeAlchemyTable: input (up to six, shapeless), output, syphon (LP), ticks, upgradeLevel (the orb tier).
        out = {"type": kind, "input": [ingredient(v) for v in doc["input"]], "output": result(doc["output"]),
               "syphon": doc["syphon"], "ticks": doc["ticks"], "upgradeLevel": doc["upgradeLevel"]}
        refs = [n for v in out["input"] for n in names(v)] + names(out["output"])
    elif kind == "bloodmagic:soulforge":
        # RecipeTartaricForge: input0..input3 (shapeless), output, minimumDrain (the will needed), drain (taken).
        out = {"type": kind}
        for i in range(4):
            if f"input{i}" in doc:
                out[f"input{i}"] = ingredient(doc[f"input{i}"])
        out.update({"output": result(doc["output"]), "minimumDrain": doc["minimumDrain"], "drain": doc["drain"]})
        refs = [n for i in range(4) if f"input{i}" in out for n in names(out[f"input{i}"])] + names(out["output"])
    elif kind == "bloodmagic:array":
        # RecipeAlchemyArray: texture (the circle drawn), baseinput, addedinput, output.
        out = {"type": kind, "texture": doc["texture"], "baseinput": ingredient(doc["baseinput"]),
               "addedinput": ingredient(doc["addedinput"]), "output": result(doc["output"])}
        refs = names(out["baseinput"]) + names(out["addedinput"]) + names(out["output"])
    else:
        return None
    if any(r not in PORTED for r in refs):
        return None
    return out


def textures_of(model, files, seen):
    """Copies the model `model` (bloodmagic:block/x) and its own parents, and the textures they name."""
    if model in seen or not model.startswith(NS + ":"):
        return
    seen.add(model)
    rel = f"assets/{NS}/models/{model.split(':', 1)[1]}.json"
    doc = read_json(rel)
    if doc is None:
        print("missing model", model)
        return
    if doc.get("loader") == "forge:obj":
        # NeoForge's OBJ loader, which Sunrise reads as `neoforge:obj`.
        doc["loader"] = "neoforge:obj"
        obj = doc["model"]
        obj_rel = f"assets/{NS}/{obj.split(':', 1)[1]}"
        copy_file(obj_rel, files)
        mtl = obj_rel[:-4] + ".mtl"
        if find(mtl):
            copy_file(mtl, files)
    files[rel] = json.dumps(doc, indent=2).encode()
    parent = doc.get("parent")
    if parent:
        textures_of(parent if ":" in parent else "minecraft:" + parent, files, seen)
    for tex in doc.get("textures", {}).values():
        if tex.startswith("#") or ":" not in tex or not tex.startswith(NS + ":"):
            continue
        path = tex.split(":", 1)[1]
        copy_file(f"assets/{NS}/textures/{path}.png", files)
        if find(f"assets/{NS}/textures/{path}.png.mcmeta"):
            copy_file(f"assets/{NS}/textures/{path}.png.mcmeta", files)
    for override in doc.get("overrides", []):
        textures_of(override["model"], files, seen)


def copy_file(rel, files):
    path = find(rel)
    if path is None:
        print("missing", rel)
        return
    with open(path, "rb") as f:
        files[rel] = f.read()


WILL_TYPES = ["default", "corrosive", "destructive", "vengeful", "steadfast"]


def will_type_definition(overrides):
    """IMultiWillTool's `bloodmagic:type` (the will type's ordinal, a range_dispatch property the mod registers) and,
    for the sword, `bloodmagic:active` under it."""
    def leaf(t):
        models = {o["predicate"].get("bloodmagic:active"): o["model"] for o in overrides
                  if o["predicate"]["bloodmagic:type"] == float(t)}
        if None in models:
            return {"type": "minecraft:model", "model": models[None]}
        return {"type": "minecraft:condition", "property": "bloodmagic:active",
                "on_true": {"type": "minecraft:model", "model": models[1.0]},
                "on_false": {"type": "minecraft:model", "model": models[0.0]}}
    return {"type": "minecraft:range_dispatch", "property": "bloodmagic:type",
            "entries": [{"threshold": float(t), "model": leaf(t)} for t in range(1, len(WILL_TYPES))],
            "fallback": leaf(0)}


def item_definition(name, files, seen):
    """26.3's item definition for the 1.20.1 item model `models/item/<name>.json` (its overrides become a condition
    on the mod's `bloodmagic:active` / `bloodmagic:incense` properties, answered by `Hooks::item_model_property`)."""
    model = f"{NS}:item/{name}"
    textures_of(model, files, seen)
    doc = read_json(f"assets/{NS}/models/item/{name}.json") or {}
    plain = {"type": "minecraft:model", "model": model}
    overrides = doc.get("overrides", [])
    definition = plain
    if overrides and any("bloodmagic:type" in o["predicate"] for o in overrides):
        definition = will_type_definition(overrides)
    elif overrides:
        prop = next(iter(overrides[0]["predicate"]))
        on = next(o["model"] for o in overrides if o["predicate"][prop] == 1.0)
        off = next(o["model"] for o in overrides if o["predicate"][prop] == 0.0)
        definition = {"type": "minecraft:condition", "property": prop,
                      "on_true": {"type": "minecraft:model", "model": on},
                      "on_false": {"type": "minecraft:model", "model": off}}
    if name in ANOINTMENT_COLOURS:
        definition = dict(definition, tints=[{"type": "minecraft:constant",
                                              "value": (0xFF << 24 | ANOINTMENT_COLOURS[name]) - (1 << 32)}])
    files[f"assets/{NS}/items/{name}.json"] = json.dumps({"model": definition}, indent=2).encode()


def main():
    files = {}
    seen = set()
    for name, decl in BLOCKS.items():
        files[f"data/{NS}/sunrise/block/{name}.json"] = json.dumps(decl, indent=2).encode()
        state = read_json(f"assets/{NS}/blockstates/{name}.json")
        files[f"assets/{NS}/blockstates/{name}.json"] = json.dumps(state, indent=2).encode()
        for variant in state.get("variants", {}).values():
            for v in variant if isinstance(variant, list) else [variant]:
                textures_of(v["model"], files, seen)
        for part in state.get("multipart", []):
            for v in part["apply"] if isinstance(part["apply"], list) else [part["apply"]]:
                textures_of(v["model"], files, seen)
        if decl.get("item", True):
            item_definition(name, files, seen)
        loot = read_json(f"data/{NS}/loot_tables/blocks/{name}.json")
        if loot:
            files[f"data/{NS}/loot_table/blocks/{name}.json"] = json.dumps(loot, indent=2).encode()
    for name, decl in ITEMS.items():
        files[f"data/{NS}/sunrise/item/{name}.json"] = json.dumps(decl, indent=2).encode()
        item_definition(name, files, seen)
    for name, decl in FLUIDS.items():
        files[f"data/{NS}/sunrise/fluid/{name}.json"] = json.dumps(decl, indent=2).encode()
    # The fluid's block and bucket: the Java life_essence_block's blockstate and the bucket's item model.
    files[f"assets/{NS}/blockstates/{FLUID_BLOCK}.json"] = json.dumps(
        {"variants": {"": {"model": f"{NS}:block/life_essence_block"}}}, indent=2).encode()
    textures_of(f"{NS}:block/life_essence_block", files, seen)
    # Java's bucket model is Forge's `forge:fluid_container` (a bucket drawing the fluid it holds); 26.3's item
    # definition for that is NeoForge's `neoforge:fluid_container` type, drawing life essence's still sprite.
    files[f"assets/{NS}/items/life_essence_fluid_bucket.json"] = json.dumps(
        {"model": {"type": "neoforge:fluid_container", "fluid": f"{NS}:life_essence_fluid",
                   "textures": {"base": "minecraft:item/bucket", "fluid": "neoforge:item/mask/bucket_fluid",
                                "cover": "neoforge:item/mask/bucket_fluid_cover"}}}, indent=2).encode()
    for tex in ("lifeessencestill", "lifeessenceflowing"):
        copy_file(f"assets/{NS}/textures/block/{tex}.png", files)
        if find(f"assets/{NS}/textures/block/{tex}.png.mcmeta"):
            copy_file(f"assets/{NS}/textures/block/{tex}.png.mcmeta", files)

    # Recipes: crafting (recipes/*.json), the altar's (recipes/altar/*.json), the arrays' (recipes/array/*.json) and the
    # Alchemy Table's (recipes/alchemytable/*.json; its filter-merge and flask recipes wait for their items).
    kept = dropped = 0
    for sub, prefix in (("", ""), ("altar", "altar/"), ("array", "array/"), ("alchemytable", "alchemytable/"),
                        ("path", "path/"), ("soulforge", "soulforge/"), ("smelting", "smelting/"), ("arc", "arc/"),
                        ("arc/ore", "arc/ore/"), ("arc/oxidize", "arc/oxidize/"), ("arc/reversion", "arc/reversion/"),
                        ("flask", "flask/"), ("downgrade", "downgrade/")) + tuple(
                            (d, d + "/") for d in ("dungeon_metal_from_storage_blocks", "dungeon_metal_corrosive_from_storage_blocks",
                                                   "dungeon_metal_destructive_from_storage_blocks",
                                                   "dungeon_metal_steadfast_from_storage_blocks",
                                                   "dungeon_metal_vengeful_from_storage_blocks")):
        folder = find(f"data/{NS}/recipes/{sub}".rstrip("/"))
        for fname in sorted(os.listdir(folder)):
            if not fname.endswith(".json"):
                continue
            with open(os.path.join(folder, fname), encoding="utf-8") as f:
                doc = json.load(f)
            try:
                out = convert_recipe(doc)
            except (ValueError, KeyError):
                out = None
            if out is None:
                dropped += 1
                continue
            kept += 1
            files[f"data/{NS}/recipe/{prefix}{fname}"] = json.dumps(out, indent=2).encode()
            if "texture" in out:
                # The array's circle (RenderAlchemyArray), drawn from the block atlas' models/ source.
                copy_file(f"assets/{NS}/" + out["texture"].split(":", 1)[1], files)
    print("recipes kept", kept, "left for later milestones", dropped)
    # The Alchemy Table's menu (ContainerAlchemyTable: eight slots, the output take-only; its screen's data in
    # src/table.rs), its screen's texture, and a loot table that drops the item from the visible half only.
    files[f"data/{NS}/sunrise/menu/alchemytable.json"] = json.dumps(
        {"slots": 8, "data_slots": 12, "results": [7]}, indent=2).encode()
    copy_file(f"assets/{NS}/textures/gui/alchemytable.png", files)
    loot = json.loads(files[f"data/{NS}/loot_table/blocks/alchemytable.json"])
    for pool in loot["pools"]:
        pool.setdefault("conditions", []).append({"condition": "minecraft:block_state_property",
                                                  "block": f"{NS}:alchemytable",
                                                  "properties": {"invisible": "false"}})
    files[f"data/{NS}/loot_table/blocks/alchemytable.json"] = json.dumps(loot, indent=2).encode()
    # The Hellfire Forge's menu (6 slots, 3 data slots, output take-only) and screen texture; the Soul Snare's thrown
    # entity (a snowball of its item, no damage) and its effect (PotionSoulSnare: neutral, white).
    # ContainerAlchemicalReactionChamber: the tool, five outputs, the input, the two bucket slots; data: progress
    # (thousandths), the tanks' amounts and fluids (arc.rs FLUIDS indices).
    files[f"data/{NS}/sunrise/menu/alchemicalreactionchamber.json"] = json.dumps(
        {"slots": 9, "data_slots": 5, "results": [1, 2, 3, 4, 5]}, indent=2).encode()
    copy_file(f"assets/{NS}/textures/gui/arc_gui.png", files)
    # The HUD's widgets (ElementHolding's bar, ElementDivinedInformation's icons).
    copy_file(f"assets/{NS}/textures/gui/widgets.png", files)
    for _n, _decl in MORE_EFFECTS.items():
        files[f"data/{NS}/sunrise/mob_effect/{_n}.json"] = json.dumps(_decl, indent=2).encode()
        copy_file(f"assets/{NS}/textures/mob_effect/{_n}.png", files)
    files[f"data/{NS}/sunrise/menu/soulforge.json"] = json.dumps({"slots": 6, "data_slots": 3, "results": [5]}, indent=2).encode()
    copy_file(f"assets/{NS}/textures/gui/soulforge.png", files)
    files[f"data/{NS}/sunrise/entity_type/soulsnare.json"] = json.dumps(
        {"template": "minecraft:snowball", "item": f"{NS}:soulsnare", "damage": 0.0}, indent=2).encode()
    # EntityBloodLight: a thrown reagent (no gravity, set when thrown), no damage.
    files[f"data/{NS}/sunrise/entity_type/bloodlight.json"] = json.dumps(
        {"template": "minecraft:snowball", "item": f"{NS}:reagentbloodlight", "damage": 0.0}, indent=2).encode()
    files[f"data/{NS}/sunrise/mob_effect/soulsnare.json"] = json.dumps({"category": "neutral", "color": 0xFFFFFF}, indent=2).encode()
    # BloodMagicPotions used by the rituals' will: Soul Fray, Soft Fall, Fire Fuse, Sacrificial Lamb (Java's id).
    for name, category, color in (("soulfray", "harmful", 0xFFFFFF), ("soft_fall", "beneficial", 0x4AEDD9),
                                  ("firefuse", "harmful", 0xFF0000), ("sacrificallamb", "harmful", 0xFFFFFF)):
        files[f"data/{NS}/sunrise/mob_effect/{name}.json"] = json.dumps({"category": category, "color": color}, indent=2).encode()
    icon = find(f"assets/{NS}/textures/mob_effect/soft_fall.png")
    if icon:
        with open(icon, "rb") as f:
            files[f"assets/{NS}/textures/gui/sprites/mob_effect/soft_fall.png"] = f.read()
    # The Teleposer's menu (the focus slot) and screen texture; its blacklists (BloodMagicTags.TELEPOSE_BLACKLIST and
    # TELEPOSE_BLOCK_BLACKLIST), without Forge's optional tags.
    files[f"data/{NS}/sunrise/menu/teleposer.json"] = json.dumps({"slots": 1, "data_slots": 0, "results": []}, indent=2).encode()
    copy_file(f"assets/{NS}/textures/gui/teleposer.png", files)
    # ContainerItemRoutingNode (a filter per face: 6 slots), ContainerMasterRoutingNode (its 2 upgrades), and
    # ContainerFilter (9 ghost slots, owned by the menu, saved into the filter on close).
    files[f"data/{NS}/sunrise/menu/routing_node.json"] = json.dumps({"slots": 6, "data_slots": 6, "results": []}, indent=2).encode()
    files[f"data/{NS}/sunrise/menu/master_routing_node.json"] = json.dumps({"slots": 2, "data_slots": 0, "results": []}, indent=2).encode()
    files[f"data/{NS}/sunrise/menu/filter.json"] = json.dumps({"slots": 9, "data_slots": 6, "owned_slots": [1] * 9}, indent=2).encode()
    for gui in ("routingnode", "masterroutingnode", "routingfilter"):
        copy_file(f"assets/{NS}/textures/gui/{gui}.png", files)
    # ContainerHolding: 5 owned slots (ItemSigilHolding.inventorySize), one sigil each; ScreenHolding's texture.
    files[f"data/{NS}/sunrise/menu/holding.json"] = json.dumps({"slots": 5, "data_slots": 0, "owned_slots": [1] * 5}, indent=2).encode()
    # Living Armour: the equipment asset (Java's two armour layers) and the upgrade table.
    files[f"assets/{NS}/equipment/living.json"] = json.dumps(
        {"layers": {"humanoid": [{"texture": f"{NS}:living"}], "humanoid_leggings": [{"texture": f"{NS}:living"}]}}, indent=2).encode()
    for layer, kind in (("1", "humanoid"), ("2", "humanoid_leggings")):
        src = find(f"assets/{NS}/models/armor/livingarmour_layer_{layer}.png")
        if src:
            with open(src, "rb") as f:
                files[f"assets/{NS}/textures/entity/equipment/{kind}/living.png"] = f.read()
    table = living_upgrades()
    if table:
        files["src/living_data.rs"] = table.encode()
    # SigilHoldingModelLoader draws the selected sigil over the holding one; a plain item model stands in.
    files[f"assets/{NS}/models/item/sigilofholding.json"] = json.dumps(
        {"parent": "minecraft:item/generated", "textures": {"layer0": f"{NS}:item/sigilofholding"}}, indent=2).encode()
    copy_file(f"assets/{NS}/textures/item/sigilofholding.png", files)
    gui = find(f"assets/{NS}/gui/sigilholding.png")
    if gui:
        with open(gui, "rb") as f:
            files[f"assets/{NS}/textures/gui/sigilholding.png"] = f.read()
    # The will gauge's HUD bars (ElementDemonAura), where the GUI sprites are looked up.
    bars = find(f"assets/{NS}/textures/hud/bars.png")
    if bars:
        with open(bars, "rb") as f:
            files[f"assets/{NS}/textures/gui/bars.png"] = f.read()
    for kind, java_dir in (("block", "blocks"), ("entity_type", "entity_types")):
        doc = read_json(f"data/{NS}/tags/{java_dir}/telepose_blacklist.json") or {"values": []}
        values = [v for v in doc["values"] if isinstance(v, str)]
        files[f"data/{NS}/tags/{kind}/telepose_blacklist.json"] = json.dumps({"values": values}, indent=2).encode()
    # AlchemyArrayRendererRegistry.DEFAULT_RENDERER: an array no recipe matches.
    copy_file(f"assets/{NS}/textures/models/alchemyarrays/basearray.png", files)

    # Tags: the mineable and tool-level block tags, for the ported blocks.
    for rel in ("data/minecraft/tags/blocks/mineable/pickaxe.json", "data/minecraft/tags/blocks/mineable/axe.json",
                "data/minecraft/tags/blocks/needs_stone_tool.json"):
        doc = read_json(rel)
        if not doc:
            continue
        values = [v for v in doc["values"] if v in PORTED]
        if values:
            files[rel.replace("/tags/blocks/", "/tags/block/")] = json.dumps({"values": values}, indent=2).encode()

    # Blood Magic's own item and block tags (the dungeon sets the stonecutter reads, dusts, fragments...), and the
    # vanilla walls tag: values kept when ported (or another mod's), forge: tags as their c: names.
    def tag_values(doc):
        # Optional entries ({"id", "required": false}: another mod's items) stay optional.
        out = []
        for raw in doc.get("values", []):
            optional = isinstance(raw, dict) and raw.get("required", True) is False
            v = raw if isinstance(raw, str) else raw.get("id", "")
            if v.startswith("#"):
                v = "#" + tag_name(v[1:])
            elif v.startswith(NS + ":") and v not in PORTED:
                continue
            out.append({"id": v, "required": False} if optional else v)
        return out
    for java_dir, kind in (("items", "item"), ("blocks", "block")):
        root = find(f"data/{NS}/tags/{java_dir}")
        for dirpath, _, fnames in os.walk(root) if root else ():
            for fname in fnames:
                if not fname.endswith(".json") or fname == "telepose_blacklist.json":
                    continue
                rel = os.path.relpath(os.path.join(dirpath, fname), root).replace(os.sep, "/")
                values = tag_values(read_json(f"data/{NS}/tags/{java_dir}/{rel}"))
                if values:
                    files[f"data/{NS}/tags/{kind}/{rel}"] = json.dumps({"values": values}, indent=2).encode()
    # Forge's common tags Blood Magic adds to (ores, ingots, dusts, raw materials, storage blocks...) as 26.3's c: tags.
    root = find("data/forge/tags/items")
    for dirpath, _, fnames in os.walk(root) if root else ():
        for fname in fnames:
            if not fname.endswith(".json"):
                continue
            rel = os.path.relpath(os.path.join(dirpath, fname), root).replace(os.sep, "/")
            values = tag_values(read_json(f"data/forge/tags/items/{rel}"))
            if values and any(isinstance(v, str) and (v.startswith(NS + ":") or v.startswith("#")) for v in values):
                target = tag_name("forge:" + rel[:-5])
                ns, path = target.split(":", 1)
                files[f"data/{ns}/tags/item/{path}.json"] = json.dumps({"values": values}, indent=2).encode()
    for rel in ("walls.json", "needs_diamond_tool.json"):
        doc = read_json(f"data/minecraft/tags/blocks/{rel}")
        values = [v for v in tag_values(doc or {}) if isinstance(v, str) and v.startswith(NS + ":")]
        if values:
            files[f"data/minecraft/tags/block/{rel}"] = json.dumps({"values": values}, indent=2).encode()

    # The Sacrificial Dagger's damage type (BloodMagicDamageTypes.SACRIFICE) and the vanilla tags it is in.
    copy_file(f"data/{NS}/damage_type/sacrifice.json", files)
    # BloodMagicDamageTypes.RITUAL: the Well of Suffering's.
    copy_file(f"data/{NS}/damage_type/ritual.json", files)
    for tag in ("bypasses_armor", "bypasses_effects", "no_impact"):
        doc = read_json(f"data/minecraft/tags/damage_type/{tag}.json")
        values = [v for v in (doc or {}).get("values", []) if v in ("bloodmagic:sacrifice", "bloodmagic:ritual")]
        if values:
            files[f"data/minecraft/tags/damage_type/{tag}.json"] = json.dumps({"values": values}, indent=2).encode()

    # The altar's OBJ texture lives in textures/models/, which the block atlas doesn't list by default.
    # The atlas definitions are vanilla's (assets/minecraft/atlases/), merged across packs, as Java's generated file.
    files["assets/minecraft/atlases/blocks.json"] = json.dumps(
        {"sources": [{"type": "directory", "source": "models", "prefix": "models/"}]}, indent=2).encode()

    lang = read_json(f"assets/{NS}/lang/en_us.json")
    # BlockAlchemyArray has no name of its own in the Java lang file (no item shows it); Jade and the F3 screen do.
    lang.setdefault("block.bloodmagic.alchemyarray", "Alchemy Array")
    lang.setdefault("entity.bloodmagic.soulsnare", lang.get("item.bloodmagic.soulsnare", "Soul Snare"))
    lang.setdefault("effect.bloodmagic.soulsnare", "Soul Snare")
    lang.setdefault("effect.bloodmagic.soulfray", "Soul Fray")
    lang.setdefault("effect.bloodmagic.soft_fall", "Soft Fall")
    lang.setdefault("effect.bloodmagic.firefuse", "Fire Fuse")
    lang.setdefault("effect.bloodmagic.sacrificallamb", "Sacrificial Lamb")
    lang.setdefault("entity.bloodmagic.bloodlight", "Blood Light")
    lang.setdefault("block.bloodmagic.bloodlight", "Blood Light")
    lang.setdefault("block.bloodmagic.spectral", "Spectral Block")
    lang.setdefault("key.bloodmagic.category", "Blood Magic")
    lang.setdefault("key.bloodmagic.open_holding", "Open Sigil of Holding")
    lang[f"block.bloodmagic.{FLUID_BLOCK}"] = lang.get("block.bloodmagic.life_essence_block", "Life Essence")
    lang["item.bloodmagic.life_essence_fluid_bucket"] = lang.get("item.bloodmagic.life_essence_bucket",
                                                                 "Bucket of Life")
    files[f"assets/{NS}/lang/en_us.json"] = json.dumps(lang, indent=2, ensure_ascii=False).encode()

    # Everything generated goes away first, but the W guide's pages (assets/bloodmagic/ae2guide), which are written
    # by tools/guide/gen_pages.py, not here.
    keep = os.path.join(ROOT, "assets", NS, "ae2guide")
    for tree in ("assets", "data"):
        for dirpath, dirnames, fnames in os.walk(os.path.join(ROOT, tree), topdown=True):
            if os.path.abspath(dirpath).startswith(os.path.abspath(keep)):
                dirnames[:] = []
                continue
            for fname in fnames:
                os.remove(os.path.join(dirpath, fname))
    for name, data in files.items():
        path = os.path.join(ROOT, *name.split("/"))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as f:
            f.write(data)
    print(len(files), "files written under", ROOT)


if __name__ == "__main__":
    main()
