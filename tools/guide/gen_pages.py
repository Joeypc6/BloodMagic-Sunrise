# Writes the Blood Magic W guide (GuideME pages) from the content below.
# Text adapted from Blood Magic's Patchouli guide by WayofTime and contributors (CC BY 4.0).
# Usage: python gen_pages.py <bloodmagic-fork>/assets/bloodmagic/ae2guide <bloodmagic-fork>/assets/bloodmagic/lang/en_us.json
# then: python check_guide.py <that ae2guide dir> <bloodmagic-fork>
import json, os, posixpath, sys

OUT = sys.argv[1]
MOD = os.path.normpath(os.path.join(os.path.dirname(sys.argv[2]), "..", "..", ".."))
RECIPES = os.path.join(MOD, "data", "bloodmagic", "recipe")
PORTED = {"bloodmagic:" + f.rsplit(".", 1)[0]
          for sub in ("item", "block") for f in os.listdir(os.path.join(MOD, "data", "bloodmagic", "sunrise", sub))}
PAGES = []  # (path, title, icon, items, body)


def page(path, title, icon=None, items=(), body=""):
    PAGES.append((path, title, icon, list(items), body.strip("\n")))


def I(i):
    return f'<ItemLink id="{i if ":" in i else "bloodmagic:" + i}" />'


def R(*ids):
    return "\n\n".join(f'<Recipe id="{i if ":" in i else "bloodmagic:" + i}" />' for i in ids)


def P(path, text):
    # Root path; made relative when written.
    return f"[{text}](@{path})"


def scene(name, zoom=3):
    return (f'<GameScene zoom="{zoom}" interactive={{true}}>\n'
            f'  <ImportStructure src="/scenes/{name}.json" />\n'
            f'  <IsometricCamera yaw="45" pitch="30" />\n'
            f'</GameScene>')


def one_block(name, block):
    return name, [[0, 0, 0, block]]


SCENES = {}


def add_scene(name, blocks):
    SCENES[name] = blocks


# ---------------------------------------------------------------- scenes
# Altar tiers, from Blood Magic's own multiblock data (AltarTier + RegisterPatchouliMultiblocks):
# runes shown as Blank Runes, pillars as Stone Bricks (any non-air block), as the book draws them.
def altar_tier(t):
    comps = {}
    if t >= 2:
        for x in (-1, 0, 1):
            for z in (-1, 0, 1):
                if (x, z) != (0, 0):
                    comps[(x, -1, z)] = "bloodmagic:blankrune"
    if t >= 3:
        for (x, z) in ((-3, -3), (3, -3), (-3, 3), (3, 3)):
            comps[(x, -1, z)] = "minecraft:stone_bricks"
            comps[(x, 0, z)] = "minecraft:stone_bricks"
            comps[(x, 1, z)] = "minecraft:glowstone"
        for i in range(-2, 3):
            for p in ((3, -2, i), (-3, -2, i), (i, -2, 3), (i, -2, -3)):
                comps[p] = "bloodmagic:blankrune"
    if t >= 4:
        for i in range(-3, 4):
            for p in ((5, -3, i), (-5, -3, i), (i, -3, 5), (i, -3, -5)):
                comps[p] = "bloodmagic:blankrune"
        for i in range(-2, 2):
            for (x, z) in ((5, 5), (5, -5), (-5, -5), (-5, 5)):
                comps[(x, i, z)] = "minecraft:stone_bricks"
        for (x, z) in ((5, 5), (5, -5), (-5, -5), (-5, 5)):
            comps[(x, 2, z)] = "bloodmagic:largebloodstonebrick"
    if t >= 5:
        for (x, z) in ((-8, 8), (-8, -8), (8, -8), (8, 8)):
            comps[(x, -4, z)] = "bloodmagic:dungeon_metal"
        for i in range(-6, 7):
            for p in ((8, -4, i), (-8, -4, i), (i, -4, 8), (i, -4, -8)):
                comps[p] = "bloodmagic:blankrune"
    comps[(0, 0, 0)] = "bloodmagic:altar"
    xs = [p[0] for p in comps]; ys = [p[1] for p in comps]; zs = [p[2] for p in comps]
    mx, my, mz = min(xs), min(ys), min(zs)
    return [[x - mx, y - my, z - mz, b] for (x, y, z), b in sorted(comps.items(), key=lambda kv: (kv[0][1], kv[0][0], kv[0][2]))]


for t in range(1, 6):
    add_scene(f"altar_tier{t}", altar_tier(t))

for name, block in [
    ("alchemy_table", "bloodmagic:alchemytable"),
    ("soul_forge", "bloodmagic:soulforge"),
    ("arc", "bloodmagic:alchemicalreactionchamber"),
    ("incense_altar", "bloodmagic:incensealtar"),
    ("teleposer", "bloodmagic:teleposer"),
    ("demon_crucible", "bloodmagic:demoncrucible"),
    ("demon_pylon", "bloodmagic:demonpylon"),
    ("demon_crystallizer", "bloodmagic:demoncrystallizer"),
    ("master_ritual_stone", "bloodmagic:masterritualstone"),
    ("master_routing_node", "bloodmagic:masterroutingnode"),
]:
    add_scene(name, [[0, 0, 0, block]])

add_scene("ritual_stones", [
    [0, 0, 0, "bloodmagic:ritualstone"], [2, 0, 0, "bloodmagic:waterritualstone"],
    [4, 0, 0, "bloodmagic:fireritualstone"], [0, 0, 2, "bloodmagic:earthritualstone"],
    [2, 0, 2, "bloodmagic:airritualstone"], [4, 0, 2, "bloodmagic:duskritualstone"],
    [2, 0, 4, "bloodmagic:lightritualstone"],
])
add_scene("paths", [
    [0, 0, 0, "bloodmagic:woodbrickpath"], [1, 0, 0, "bloodmagic:woodtilepath"],
    [0, 0, 1, "bloodmagic:stonebrickpath"], [1, 0, 1, "bloodmagic:stonetilepath"],
    [0, 0, 2, "bloodmagic:wornstonebrickpath"], [1, 0, 2, "bloodmagic:wornstonetilepath"],
    [0, 0, 3, "bloodmagic:obsidianbrickpath"], [1, 0, 3, "bloodmagic:obsidiantilepath"],
])
add_scene("routing_nodes", [
    [0, 0, 0, "bloodmagic:inputroutingnode"], [2, 0, 0, "bloodmagic:itemroutingnode"],
    [4, 0, 0, "bloodmagic:masterroutingnode"], [6, 0, 0, "bloodmagic:outputroutingnode"],
])
add_scene("crystal_clusters", [
    [0, 0, 0, "bloodmagic:rawdemoncrystal"], [2, 0, 0, "bloodmagic:steadfastdemoncrystal"],
    [4, 0, 0, "bloodmagic:destructivedemoncrystal"], [1, 0, 2, "bloodmagic:vengefuldemoncrystal"],
    [3, 0, 2, "bloodmagic:corrosivedemoncrystal"],
])
add_scene("demon_stone", [
    [0, 0, 0, "bloodmagic:dungeon_stone"], [1, 0, 0, "bloodmagic:dungeon_brick1"],
    [2, 0, 0, "bloodmagic:dungeon_polished"], [3, 0, 0, "bloodmagic:dungeon_tile"],
    [0, 0, 1, "bloodmagic:dungeon_stone_corrosive"], [1, 0, 1, "bloodmagic:dungeon_stone_destructive"],
    [2, 0, 1, "bloodmagic:dungeon_stone_steadfast"], [3, 0, 1, "bloodmagic:dungeon_stone_vengeful"],
    [0, 1, 0, "bloodmagic:dungeon_pillar_cap"], [3, 1, 0, "bloodmagic:dungeon_eye"],
])
add_scene("bloodstone", [
    [0, 0, 0, "bloodmagic:bloodstonebrick"], [1, 0, 0, "bloodmagic:largebloodstonebrick"],
    [0, 1, 0, "bloodmagic:largebloodstonebrick"], [1, 1, 0, "bloodmagic:bloodstonebrick"],
])

# ---------------------------------------------------------------- index
page("index.md", "Blood Magic", "bloodmagic:weakbloodorb", body=f"""
# Blood Magic

Sacrifice blood, store it as Life Essence (LP) and spend it on sigils, rituals and demonic tools.

New here? Start with {P("utility/getting_started/index.md", "Getting Started")}.

- {P("altar/index.md", "Blood Altars")}
- {P("alchemy_table/index.md", "Alchemy Table")}
- {P("alchemy_array/index.md", "Alchemy Arrays")}
- {P("demon_will/index.md", "Demon Will")}
- {P("rituals/index.md", "Rituals")}
- {P("dungeons/index.md", "Demon Realm Blocks")}
- {P("utility/index.md", "Utility Blocks & Items")}

*Text adapted from Blood Magic's guide by WayofTime and contributors (CC BY 4.0).*
""")

# ================================================================ ALTAR
page("altar/index.md", "Blood Altars", "bloodmagic:altar", body=f"""
# Blood Altars

Build a glorious ziggurat to focus your power. These pages guide you through it.

- {P("altar/blood_altar.md", "The Blood Altar")}
- {P("altar/using_altar.md", "Crafting in the Altar")}
- {P("altar/sacrificial_knife.md", "Sacrificial Knife")}
- {P("altar/tier2.md", "Tier 2")} · {P("altar/tier3.md", "Tier 3")} · {P("altar/tier4.md", "Tier 4")} · {P("altar/tier5.md", "Tier 5")}
- {P("altar/dagger_of_sacrifice.md", "Dagger of Sacrifice")}
- {P("altar/soul_network.md", "Soul Network")} and {P("altar/blood_orbs.md", "Blood Orbs")}
- {P("altar/slates.md", "Tiers of Slates")}
- {P("altar/automation.md", "Automation")} and {P("altar/redstone.md", "Redstone")}
- {P("altar/runes/index.md", "Blood Runes")}
""")

page("altar/blood_altar.md", "The Blood Altar", "bloodmagic:altar", ["bloodmagic:altar"], f"""
# The Blood Altar

The {I("altar")} is the central block of the mod. It turns raw blood into pure **Life Essence**.

It starts small, but its strength and size grow with you: it is the cornerstone of your power.

{scene("altar_tier1", 4)}

{R("blood_altar")}
""")

page("altar/using_altar.md", "Crafting in the Altar", "bloodmagic:altar", body=f"""
# Crafting in the Altar

- **Use** the altar with an item to put one item from your hand inside.
- **Use** it with an empty hand to take the item back out.
- It tries to craft as soon as a player puts an item in (or every 5 seconds).

While it crafts, the LP inside slowly drains (red particles) and transforms the item. With no LP, gray smoke shows that it is **losing** progress instead.

Once enough LP is used (the cost times the stack size), the whole stack is transformed.

Your first craft should be a {I("weakbloodorb")}: a diamond plus 2,000 LP in a Tier 1 altar. See {P("altar/blood_orbs.md", "Blood Orbs")}.
""")

page("altar/sacrificial_knife.md", "Sacrificial Knife", "bloodmagic:sacrificialdagger", ["bloodmagic:sacrificialdagger"], f"""
# Sacrificial Knife

LP is added to the altar with a {I("sacrificialdagger")}.

- **Use** it while aiming at the air: one heart of yours becomes **200 LP** in a nearby altar.
- The altar holds 10,000 LP at first; the blood level in its basin shows how full it is.
- A {P("alchemy_array/sigils/divination.md", "Divination Sigil")} shows the exact numbers.

10% of what the altar holds goes to a hidden internal tank, used for piping Life Essence in and out.

{R("sacrificial_dagger")}
""")

page("altar/tier2.md", "Tier 2 Altar", "bloodmagic:blankrune", ["bloodmagic:blankrune"], f"""
# Tier 2 Altar

To upgrade the altar, place **Blood Runes** around it. Better runes give the altar different effects; see {P("altar/runes/index.md", "Blood Runes")}.

The {I("blankrune")} gives no upgrade: it only raises the altar's tier.

- Place **8 runes** in a ring one block below the altar.
- The runes on the sides can be upgrade runes; the corner runes only count from Tier 3 on.

{scene("altar_tier2", 4)}

{R("blood_rune_blank")}
""")

page("altar/dagger_of_sacrifice.md", "Dagger of Sacrifice", "bloodmagic:daggerofsacrifice", ["bloodmagic:daggerofsacrifice"], f"""
# Dagger of Sacrifice

With a Tier 2 altar you can get Life Essence from something other than yourself.

- The {I("daggerofsacrifice")} instantly kills any mob (monster or passive) within 2 blocks of your altar for a decent sum of LP.
- Different mobs give different amounts.
- {P("altar/runes/sacrifice.md", "Runes of Sacrifice")} raise the LP per kill.

*Slaughtering villagers for fun and profit!*

{R("altar/daggerofsacrifice")}
""")

page("altar/tier3.md", "Tier 3 Altar", "minecraft:glowstone", body=f"""
# Tier 3 Altar

28 runes in total: 20 more than Tier 2, 5 on each side.

- Place **5 runes** per side, one block down and two blocks out from the first ring.
- In each corner, starting above the new ring, place **two blocks** (any non-air block) and cap each pillar with **Glowstone**.
- Check the tier with a {P("alchemy_array/sigils/divination.md", "Divination Sigil")}.

{scene("altar_tier3", 2)}
""")

page("altar/tier4.md", "Tier 4 Altar", "bloodmagic:largebloodstonebrick", body=f"""
# Tier 4 Altar

56 runes in total: 28 more than Tier 3, 7 on each side.

- Place **7 runes** per side, one block down and two blocks out from the previous ring.
- In each corner, starting above the new ring, place **four solid blocks**.
- Cap each pillar with {P("utility/bloodstone_bricks.md", "Bloodstone Bricks")} or Large Bloodstone Bricks.

{scene("altar_tier4", 1.5)}
""")

page("altar/tier5.md", "Tier 5 Altar", "bloodmagic:dungeon_metal", body=f"""
# Tier 5 Altar

108 runes in total: 52 more than Tier 4, 13 on each side.

- Place **13 runes** per side, one block down and three blocks out from the previous ring.
- Leave a one-block gap at each end, and put a **Hellforged Block** ({I("dungeon_metal")}) at each corner.

Hellforged Blocks are made from Hellforged Ingots; see {P("dungeons/demonite.md", "Demonite")}.

{scene("altar_tier5", 1)}
""")

page("altar/soul_network.md", "Soul Network", "bloodmagic:weakbloodorb", body=f"""
# Soul Network

Your **Soul Network** connects your soul to all of your bound items, rituals and blocks: a global store of LP unique to each player.

- The first time you **use** a bindable item, it binds to you and is labelled as owned by you.
- Its LP costs then drain from your Soul Network.
- If the network can't pay, some items take the cost from your **health** instead.
- An active ritual that drains your network dry gives you unceasing nausea until it is stopped or the network is refilled.

Fill your network with a {P("altar/blood_orbs.md", "Blood Orb")}.
""")

page("altar/blood_orbs.md", "Blood Orbs", "bloodmagic:weakbloodorb",
     ["bloodmagic:weakbloodorb", "bloodmagic:apprenticebloodorb", "bloodmagic:magicianbloodorb",
      "bloodmagic:masterbloodorb", "bloodmagic:archmagebloodorb"], f"""
# Blood Orbs

A Blood Orb charges your {P("altar/soul_network.md", "Soul Network")} in two ways:

- **Use** it to sacrifice one heart: **200 LP** to the bound network.
- Put it in a {P("altar/blood_altar.md", "Blood Altar")} holding Life Essence: it absorbs it as fast as the altar's Speed Runes allow.

There is one orb per altar tier:

- {I("weakbloodorb")}: 5k LP
- {I("apprenticebloodorb")}: 25k LP
- {I("magicianbloodorb")}: 150k LP
- {I("masterbloodorb")}: 1M LP
- {I("archmagebloodorb")}: 10M LP

Need more? Try {P("altar/runes/orb.md", "Runes of the Orb")}.

{R("altar/weakbloodorb", "altar/apprenticebloodorb", "altar/magicianbloodorb", "altar/masterbloodorb", "altar/archmagebloodorb")}
""")

page("altar/slates.md", "Tiers of Slates", "bloodmagic:blankslate",
     ["bloodmagic:blankslate", "bloodmagic:reinforcedslate", "bloodmagic:infusedslate",
      "bloodmagic:demonslate", "bloodmagic:etherealslate"], f"""
# Tiers of Slates

The altar's main use is making **Slates**. Each tier needs the slate before it and a stronger altar.

{R("altar/slate", "altar/reinforcedslate", "altar/imbuedslate", "altar/demonicslate", "altar/etherealslate")}
""")

page("altar/automation.md", "Automation", "minecraft:hopper", body=f"""
# Automation

Items and LP can be piped in and out of the altar, with a few caveats.

- A **Hopper** can put items in, but the altar won't stop it adding more than one: it will happily craft 64 slates at once, for 64 times the LP.
- The altar doesn't tell inputs from outputs: without a filter, items are pulled in and out as fast as your pipes go. {P("demon_will/routing/routing_nodes.md", "Routing Nodes")} help.

Life Essence can also be piped to and from an external tank:

- The transfer is slow by default: use {P("altar/runes/acceleration.md", "Acceleration")} and {P("altar/runes/displacement.md", "Displacement")} Runes.
- It moves through the hidden internal tank, which holds up to 10% of the altar's capacity.
""")

page("altar/redstone.md", "Redstone", "minecraft:comparator", body=f"""
# Redstone

- A **comparator** on the side reads how much Life Essence the altar holds, like a chest.
- With a {I("bloodstonebrick")} under the altar, the comparator reads the **Soul Network** of the owner of the orb inside instead.
- That signal depends on the orb's size, not the network's maximum: with 500,000 LP a Weak Blood Orb reads full, a Master Blood Orb half full.
- Use it to switch rituals off before you run out of LP.
- A **Redstone Lamp** under the altar makes it give a redstone signal when a craft finishes.
""")

# ---------------------------------------------------------------- runes
RUNES = [
    ("speed", "Speed Rune", "speedrune", "blood_rune_speed", "blood_rune_speed_2", "arc/reversion/speed",
     "Speeds up all crafting in the altar (and the loss of progress when it is empty): **+20%** per rune, additive.",
     "The upgraded rune gives **+40%** per rune."),
    ("sacrifice", "Rune of Sacrifice", "sacrificerune", "blood_rune_sacrifice", "blood_rune_sac_2", "arc/reversion/sac",
     "More Life Essence from taking health from mobs (not players): **+10%** per rune, additive.",
     "The upgraded rune gives **+20%** per rune."),
    ("self_sacrifice", "Rune of Self Sacrifice", "selfsacrificerune", "blood_rune_self_sacrifice", "blood_rune_self_sac_2", "arc/reversion/self_sac",
     "More Life Essence from a player's own health: **+10%** per rune, additive.",
     "The upgraded rune gives **+20%** per rune."),
    ("capacity", "Rune of Capacity", "altarcapacityrune", "blood_rune_capacity", "blood_rune_capacity_2", "arc/reversion/capacity",
     "Raises the altar's capacity by **+20%** per rune, additive.",
     "The upgraded rune gives **+40%** per rune."),
    ("aug_capacity", "Rune of Augmented Capacity", "bettercapacityrune", "blood_rune_aug_capacity", "blood_rune_aug_capacity_2", "arc/reversion/aug_capacity",
     "Raises the altar's capacity by **+7.5%** per rune, multiplicative. Applied *after* Runes of Capacity.",
     "The upgraded rune gives **+15%** per rune."),
    ("orb", "Rune of the Orb", "orbcapacityrune", "blood_rune_orb", "blood_rune_orb_2", "arc/reversion/orb_rune",
     "Raises the capacity of the Blood Orb inside the altar by **+2%** per rune, additive, while it is inside.",
     "The upgraded rune gives **+4%** per rune."),
    ("displacement", "Displacement Rune", "dislocationrune", "blood_rune_displacement", "blood_rune_displacement_2", "arc/reversion/displacement",
     "Speeds up Life Essence flowing between the altar and an external tank: **+20%** per rune, multiplicative.",
     "The upgraded rune gives **+40%** per rune."),
    ("acceleration", "Acceleration Rune", "accelerationrune", "blood_rune_acceleration", "blood_rune_acceleration_2", "arc/reversion/acceleration",
     "Charging and Displacement Runes act every 20 ticks; each Acceleration Rune removes one tick of that delay, down to every tick.",
     "The upgraded rune removes **two** ticks per rune, freeing other slots around the altar."),
]

page("altar/runes/index.md", "Blood Runes", "bloodmagic:speedrune", body=f"""
# Blood Runes

Runes placed around the {P("altar/blood_altar.md", "Blood Altar")} upgrade it. Mix and match to find what works best for you.

Each rune has an upgraded version made with **Netherite Scrap** and {I("hellforgedparts")}. It doubles the rune's power, and the ARC can undo it.

""" + "\n".join(f"- {P(f'altar/runes/{k}.md', t)}" for k, t, *_ in RUNES) + f"\n- {P('altar/runes/charging.md', 'Charging Rune')}\n")

for key, title, rid, r1, r2, rev, text, up in RUNES:
    page(f"altar/runes/{key}.md", title, f"bloodmagic:{rid}", [f"bloodmagic:{rid}", f"bloodmagic:{rid}2"], f"""
# {title}

{I(rid)}: {text}

{up}

{R(r1, r2)}

Changed your mind? The {P("utility/arc/index.md", "ARC")} reverts the upgraded rune:

{R(rev)}
""")

page("altar/runes/charging.md", "Charging Rune", "bloodmagic:chargingrune", ["bloodmagic:chargingrune", "bloodmagic:chargingrune2"], f"""
# Charging Rune

While the altar is neither crafting nor filling a Blood Orb, the {I("chargingrune")} syphons LP from it into an internal buffer.

The next item put in the altar instantly uses that charge, 1:1, for its craft.

- A charging tick happens every 20 ticks, one less per {P("altar/runes/acceleration.md", "Acceleration Rune")}.
- Per tick: **10 LP x Charging Runes x (1 + Speed Runes / 10)**.
- Maximum charge: **1,000 LP per Charging Rune**, times (altar capacity / 20,000) if that is above 1.

{R("blood_rune_charging", "blood_rune_charging_2")}

The upgraded rune doubles both the capacity and the speed. The {P("utility/arc/index.md", "ARC")} reverts it:

{R("arc/reversion/charging")}
""")

# ================================================================ ALCHEMY TABLE
page("alchemy_table/index.md", "Alchemy Table", "bloodmagic:alchemytable", body=f"""
# Alchemy Table

A versatile part of a sanguimancer's equipment: it doubles ores, makes basic ingredients from less useful items, and more.

- {P("alchemy_table/alchemy_table.md", "The Alchemy Table")}
- {P("alchemy_table/sides.md", "Side Settings")}
- {P("alchemy_table/errors.md", "Errors")}
- {P("alchemy_table/basics.md", "Basic Recipes")}
- {P("alchemy_table/oils.md", "Oils and Powders")}
- {P("alchemy_table/more.md", "More Recipes")}
- {P("alchemy_table/anointments/index.md", "Anointments")}
- {P("alchemy_table/flasks/index.md", "Alchemy Flasks")}
""")

page("alchemy_table/alchemy_table.md", "The Alchemy Table", "bloodmagic:alchemytable", ["bloodmagic:alchemytable"], f"""
# The Alchemy Table

The {I("alchemytable")} crafts with LP from a {P("altar/soul_network.md", "Soul Network")}.

- The **Blood Orb** in the slot on the right picks the network and the tier of recipes you can make.
- It makes a handful of Blood Magic components, and other recipes for some vanilla items.
- Hover over the arrow in a recipe (in JEI) to see its time, LP drain and tier.

{scene("alchemy_table")}

{R("alchemy_table")}
""")

page("alchemy_table/sides.md", "Side Settings", "minecraft:hopper", body=f"""
# Side Settings

The buttons on the right are **D**own, **U**p, **N**orth, **S**outh, **W**est and **E**ast.

1. Click any slot of the table to select it.
2. Click a button to allow or block hoppers and pipes on that face for that slot.
3. Click the slot again to deselect it.

The icon in the slot shows whether it takes inputs or gives outputs. For example, allow only **D** on the output slot and pipes can take finished items only from below.
""")

page("alchemy_table/errors.md", "Errors", "minecraft:barrier", body=f"""
# Errors

The table tells you when something is wrong. The two usual reasons:

- **Orb Error**: there is no Blood Orb in its slot, or the orb's tier is too low for this recipe.
- **Soul Network Error**: the orb is fine, but it isn't bound to you (**use** it while holding it), or your network lacks the LP.
""")

page("alchemy_table/basics.md", "Basic Recipes", "minecraft:grass_block", body=f"""
# Basic Recipes

Grass, leather, bread, clay, string and cobweb:

{R("alchemytable/grass_block", "alchemytable/leather_from_flesh", "alchemytable/bread", "alchemytable/clay_from_sand", "alchemytable/string", "alchemytable/cobweb")}
""")

page("alchemy_table/oils.md", "Oils and Powders", "bloodmagic:plantoil", ["bloodmagic:plantoil", "bloodmagic:coalsand", "bloodmagic:explosivepowder"], f"""
# Oils and Powders

{I("plantoil")} from crops, {I("coalsand")} and {I("explosivepowder")}:

{R("alchemytable/plantoil_from_wheat", "alchemytable/plantoil_from_carrots", "alchemytable/plantoil_from_taters", "alchemytable/plantoil_from_beets", "alchemytable/sand_coal", "alchemytable/explosive_powder")}
""")

page("alchemy_table/more.md", "More Recipes", "minecraft:gunpowder", ["bloodmagic:saltpeter"], f"""
# More Recipes

Flint, {I("saltpeter")} and gunpowder:

{R("alchemytable/flint_from_gravel", "alchemytable/saltpeter", "alchemytable/gunpowder")}

Lava and water buckets: the {P("alchemy_array/sigils/lava.md", "Lava")} and {P("alchemy_array/sigils/water.md", "Water")} Sigils are not used up. The Water Sigil can also stand in for a Water Bucket in any Alchemy Table recipe.

{R("alchemytable/sigil_lava_bucket", "alchemytable/sigil_water_bucket")}
""")

# ================================================================ ALCHEMY ARRAYS
SIGILS = [
    # key, title, item, reagent recipe, array recipe, reagent item, body
    ("divination", "Divination Sigil", "divinationsigil", None, "array/divinationsigil", None, None),
    ("water", "Water Sigil", "watersigil", "alchemytable/reagent_water", "array/watersigil", "reagentwater", None),
    ("lava", "Lava Sigil", "lavasigil", "alchemytable/reagent_lava", "array/lavasigil", "reagentlava", None),
    ("void", "Void Sigil", "voidsigil", "alchemytable/reagent_void", "array/voidsigil", "reagentvoid",
     "**Use** it on any fluid to destroy it, for **50 LP** per block. Good for clearing irksome lava flows without placing and breaking blocks one by one."),
    ("air", "Air Sigil", "airsigil", "alchemytable/reagent_air", "array/airsigil", "reagentair",
     "Throws you the way you are facing, for **50 LP** per use.\n\nIt gives no feather falling, so be careful when you land! Many an unwary mage has run out of LP while flying miles above the countryside."),
    ("blood_light", "Sigil of the Blood Lamp", "bloodlightsigil", "alchemytable/reagent_blood_light", "array/bloodlightsigil", "reagentbloodlight",
     "For miners, delvers and anyone who dislikes dark patches but finds torches in the way.\n\n**Use** it to launch a Blood Light. Where it hits a block, it leaves a nearly invisible light source, for **10 LP**."),
    ("green_grove", "Sigil of the Green Grove", "growthsigil", "alchemytable/reagent_growth", "array/growthsigil", "reagentgrowth",
     "- **Use** it on a growable block: the bonemeal effect, for **150 LP**.\n- **Sneak + use** in the air to switch it on: it lights up and costs **150 LP** every 5 seconds.\n- While on, every block in a 7x7x5 volume around you gets growth ticks. Good for farming taters!"),
    ("holding", "Sigil of Holding", "sigilofholding", "alchemytable/reagent_holding", "array/holdingsigil", "reagentholding",
     "Holds up to **5 other sigils**, giving you their passive effects and letting you use them on a whim.\n\n- Press the **Open Sigil of Holding** key while holding it to open its inventory.\n- Press the **cycle** keys to move forwards or backwards, or hold **sneak** and scroll."),
    ("frozen_lake", "Sigil of the Frozen Lake", "icesigil", "alchemytable/reagent_frost", "array/frostsigil", "reagentfrost",
     "Inspired by boots of frost walking: it freezes the water under your feet.\n\nIt can be toggled, so you won't freeze your farmland every time you walk near it."),
    ("magnetism", "Sigil of Magnetism", "sigilofmagnetism", "alchemytable/reagent_magnetism", "array/magnetismsigil", "reagentmagnetism",
     "Raises your item pickup range to **7 blocks** while active.\n\n- Toggle it with **sneak + use** while holding it.\n- Costs **50 LP** every 5 seconds while active."),
    ("fast_miner", "Sigil of the Fast Miner", "miningsigil", "alchemytable/reagent_fastminer", "array/fastminersigil", "reagentfastminer",
     "Switch it on with **sneak + use**: it gives you **Haste** for **100 LP** every 5 seconds, so you mine, dig and cut faster."),
    ("seer", "Seer's Sigil", "seersigil", "alchemytable/reagent_sight", "array/seersigil", "reagentsight", None),
    ("suppression", "Sigil of Suppression", "sigilofsuppression", "alchemytable/reagent_suppression", "array/suppressionsigil", "reagentsuppression",
     "**Use** it to make all fluids within about 6 blocks of you vanish for a while. They come back a short time after you move away.\n\nThe lava oceans of the Nether get much easier, but beware of jumping into deep water with it on!"),
    ("teleposition", "Teleposition Sigil", "telepositionsigil", "alchemytable/reagent_teleposition", "array/telepositionsigil", "reagentteleposition",
     "Takes you to a linked {T} for **1,000 LP** per use.\n\n**Sneak + use** it on a Teleposer to record where it is, for a quick escape home. Just don't move that Teleposer by accident..."),
]

page("alchemy_array/index.md", "Alchemy Arrays", "bloodmagic:arcaneashes", body=f"""
# Alchemy Arrays

Simple effects drawn on the ground with {P("alchemy_array/arcane_ash.md", "Arcane Ashes")}. They are simple to make and use.

- {P("alchemy_array/arcane_ash.md", "Alchemy Array Basics")}
- {P("alchemy_array/base_and_catalyst.md", "Base and Catalyst")}
- {P("alchemy_array/crafting_array.md", "Crafting with Arrays")}
- {P("alchemy_array/sigils/index.md", "Sigils")}
- {P("alchemy_array/living/index.md", "Living Equipment")}
- {P("alchemy_array/effect_arrays/index.md", "Effect Arrays")}
""")

page("alchemy_array/arcane_ash.md", "Alchemy Array Basics", "bloodmagic:arcaneashes", ["bloodmagic:arcaneashes", "bloodmagic:alchemyarray"], f"""
# Alchemy Array Basics

{I("arcaneashes")} are pivotal for Alchemy Arrays. Make them in the {P("alchemy_table/alchemy_table.md", "Alchemy Table")} from early-game items.

- **Use** the ashes on a block to draw a plain Alchemy Array. Each array uses 1 of their 20 durability.
- **Use** the array with an item to put one item from your stack into it.
- Those items decide what the array does.

{R("alchemytable/arcane_ash")}
""")

page("alchemy_array/base_and_catalyst.md", "Base and Catalyst", "bloodmagic:arcaneashes", body=f"""
# Base and Catalyst

Each array effect needs two items:

1. The **base**: the first item you put in. If it is valid, the array's design changes.
2. The **catalyst**: the second item. The array activates.

Arrays range from simple {P("alchemy_array/crafting_array.md", "crafting arrays")} to more powerful effects.
""")

page("alchemy_array/crafting_array.md", "Crafting with Arrays", "bloodmagic:divinationsigil", body=f"""
# Crafting with Arrays

Alchemy Arrays of Crafting are the simplest kind. They inscribe the base onto the catalyst, turning both into a useful item after a small, pretty animation.

Some results need only {P("alchemy_array/sigils/divination.md", "very simple ingredients")}; others need more steps first.
""")

page("alchemy_array/sigils/index.md", "Sigils", "bloodmagic:divinationsigil", body=f"""
# Sigils

Sigils are made with an {P("alchemy_array/crafting_array.md", "Alchemy Array")}, a **Reagent** and a {P("altar/slates.md", "Slate")}.

They draw LP from your {P("altar/soul_network.md", "Soul Network")} for a wide range of uses. Most reagents come from the {P("alchemy_table/alchemy_table.md", "Alchemy Table")}.

- {P("alchemy_array/sigils/hud.md", "The HUD")}

""" + "\n".join(f"- {P(f'alchemy_array/sigils/{k}.md', t)}" for k, t, *_ in SIGILS) + "\n")

TELEPOSER_LINK = P("utility/teleposer/index.md", "Teleposer")
for key, title, item, reagent, array, ritem, text in SIGILS:
    if text is None:
        continue
    text = text.replace("{T}", TELEPOSER_LINK)
    items = [f"bloodmagic:{item}"] + ([f"bloodmagic:{ritem}"] if ritem else [])
    page(f"alchemy_array/sigils/{key}.md", title, f"bloodmagic:{item}", items, f"""
# {title}

{I(item)}

{text}

Make the {I(ritem)} in the Alchemy Table, then inscribe it in an array:

{R(reagent, array)}
""")

page("alchemy_array/sigils/divination.md", "Divination Sigil", "bloodmagic:divinationsigil", ["bloodmagic:divinationsigil"], f"""
# Divination Sigil

Probably the first sigil you will want. Draw an {P("alchemy_array/arcane_ash.md", "Alchemy Array")}, then use **Redstone Dust** as the base and a {I("blankslate")} as the catalyst.

- **Use** it in the air: shows the LP in its owner's {P("altar/soul_network.md", "Soul Network")}.
- **Use** it on a {P("altar/blood_altar.md", "Blood Altar")}: shows the altar's tier, the Life Essence it holds and its capacity.
- Handy for the {P("utility/incense_altar/index.md", "Incense Altar")} too.

*Peer into the soul.*

{R("array/divinationsigil")}

Next: {P("alchemy_array/sigils/hud.md", "The HUD")}
""")

page("alchemy_array/sigils/hud.md", "The HUD", "bloodmagic:seersigil", body=f"""
# The HUD

Some items show readouts on your screen, in the top left unless noted.

- **Divination Sigil** in hand, looking at a {P("altar/blood_altar.md", "Blood Altar")}: its tier and the blood inside.
- **{P("alchemy_array/sigils/seer.md", "Seer's Sigil")}** in hand, looking at an altar: also its crafting progress, LP used per tick and stored charge.
- Either sigil, looking at an {P("utility/incense_altar/index.md", "Incense Altar")}: its Tranquility and your sacrifice bonus.
- Holding a {P("alchemy_array/sigils/holding.md", "Sigil of Holding")}: a bar of its five sigils near the bottom, the selected one framed. A sigil selected in it counts as held.
- The {P("demon_will/will/aura_gauge.md", "Demon Will Aura Gauge")} in your inventory: the Will in the Aura.
""")

page("alchemy_array/sigils/water.md", "Water Sigil", "bloodmagic:watersigil", ["bloodmagic:watersigil", "bloodmagic:reagentwater"], f"""
# Water Sigil

{I("watersigil")}

- **Use** it on a block to place a water source, for **100 LP**.
- Without enough LP, it takes the toll from your health instead.

*Infinite water, anyone?*

{R("alchemytable/reagent_water", "array/watersigil")}

In the {P("alchemy_table/alchemy_table.md", "Alchemy Table")} it makes Water Buckets, and isn't used up:

{R("alchemytable/sigil_water_bucket")}
""")

page("alchemy_array/sigils/lava.md", "Lava Sigil", "bloodmagic:lavasigil", ["bloodmagic:lavasigil", "bloodmagic:reagentlava"], f"""
# Lava Sigil

The sister of the {P("alchemy_array/sigils/water.md", "Water Sigil")}.

- **Use** it to place a lava source, for **1,000 LP**.
- Without enough LP, it drains **5 hearts** from you.

*HOT! DO NOT EAT*

{R("alchemytable/reagent_lava", "array/lavasigil")}

In the {P("alchemy_table/alchemy_table.md", "Alchemy Table")} it makes Lava Buckets, and isn't used up:

{R("alchemytable/sigil_lava_bucket")}
""")

page("alchemy_array/sigils/seer.md", "Seer's Sigil", "bloodmagic:seersigil", ["bloodmagic:seersigil", "bloodmagic:reagentsight"], f"""
# Seer's Sigil

A more advanced {P("alchemy_array/sigils/divination.md", "Divination Sigil")}. See also {P("alchemy_array/sigils/hud.md", "The HUD")}.

Looking at a {P("altar/blood_altar.md", "Blood Altar")}, it shows, top to bottom:

- The altar's tier.
- The Life Essence inside and the capacity (10,000 by default; more with Runes of Capacity).
- The crafting progress, if any.
- The LP the altar uses per tick while crafting.
- The LP stored in its {P("altar/runes/charging.md", "Charging Runes")}.

{R("alchemytable/reagent_sight", "array/seersigil")}
""")

# ---------------------------------------------------------------- living equipment
page("alchemy_array/living/index.md", "Living Equipment", "bloodmagic:livingplate", body=f"""
# Living Equipment

With some Arcane Ashes and a handful of Binding Reagent, a whole world of defense and utility opens up before you.

- {P("alchemy_array/living/basics.md", "Living Equipment Basics")}
- {P("alchemy_array/living/binding.md", "Ritual of Binding")}
- {P("alchemy_array/living/tome.md", "Upgrade Tomes")}
- {P("alchemy_array/living/gilded.md", "Gilded")}
- {P("alchemy_array/living/storm_trooper.md", "Storm Trooper")}
- {P("alchemy_array/living/downgrades.md", "Downgrades")}
""")

page("alchemy_array/living/basics.md", "Living Equipment Basics", "bloodmagic:reagentbinding", ["bloodmagic:reagentbinding"], f"""
# Living Equipment Basics

You need:

- **Iron Armour**
- {P("alchemy_array/arcane_ash.md", "Arcane Ashes")}
- {I("reagentbinding")}
- At least a {P("demon_will/will/tartaric_gems.md", "Common Tartaric Gem")} to hold the Demon Will the reagent needs.

Living Equipment has the durability of Diamond Armour. Repair it in an **Anvil** with more Binding Reagent.

*It clings to me tightly...*

{R("alchemytable/reagent_binding")}
""")

page("alchemy_array/living/binding.md", "Ritual of Binding", "bloodmagic:livingplate",
     ["bloodmagic:livinghelmet", "bloodmagic:livingplate", "bloodmagic:livingleggings", "bloodmagic:livingboots"], f"""
# Ritual of Binding

1. Draw an array with Arcane Ashes and add the Binding Reagent.
2. Put in an Iron Helmet, Chestplate, Leggings or Boots.
3. Stand back and watch the show.

- It starts out like iron, but has **Upgrade Points** (100 to start) that train it in specific ways.
- It's alive, and it's learning from you. Be careful what you teach it!
- Hold **sneak** while hovering it to see what it has learned.

{R("array/living_helmet", "array/living_plate", "array/living_leggings", "array/living_boots")}
""")

# ================================================================ DEMON WILL
page("demon_will/index.md", "Demon Will", "bloodmagic:basemonstersoul", body=f"""
# Demon Will

**Demon Will** is one of the first things you can gather in Blood Magic. Once you have some from a {P("demon_will/will/soul_snare.md", "Soul Snare")}, a whole new branch opens up.

- {P("demon_will/will/index.md", "Will Manipulation")}
- {P("demon_will/items/index.md", "Demonic Items")}
- {P("demon_will/routing/index.md", "Item Routing")}
""")

page("demon_will/will/index.md", "Will Manipulation", "bloodmagic:soulgemgreater", body=f"""
# Will Manipulation

Untapped, Demon Will gathers around creatures. It can be tapped, harnessed and controlled.

- {P("demon_will/will/soul_snare.md", "Your First Will")}
- {P("demon_will/will/demon_will.md", "Demon Will")}
- {P("demon_will/will/soul_forge.md", "Hellfire Forge")}
- {P("demon_will/will/tartaric_gems.md", "Tartaric Gems")} and {P("demon_will/will/gem_upgrades.md", "Better Gems")}
- {P("demon_will/will/aura.md", "Demon Will Aura")} and {P("demon_will/will/aura_chunks.md", "Moving the Aura")}
- {P("demon_will/will/aura_gauge.md", "Demon Will Aura Gauge")}
- {P("demon_will/will/crystallized_will.md", "Crystallized Will")}
- {P("demon_will/will/aspected_will.md", "Will Aspects")} and {P("demon_will/will/sentient_aspects.md", "Aspects on Sentient Tools")}
- {P("demon_will/will/crystal_clusters.md", "Crystal Clusters")} and {P("demon_will/will/will_catalysts.md", "Will Catalysts")}
""")

page("demon_will/will/soul_snare.md", "Your First Will", "bloodmagic:soulsnare", ["bloodmagic:soulsnare"], f"""
# Your First Will

{I("soulsnare")}s are your gateway into Demon Will.

- Craft a good number and throw them at **hostile mobs**.
- White particles appear around a snared mob: now go in for the kill.
- On death it drops a {P("demon_will/will/demon_will.md", "Demon Will")}. Looting raises the amount.

With a little Will, make a {P("demon_will/items/sentient_sword.md", "Sentient Sword")} and a {P("demon_will/will/tartaric_gems.md", "Tartaric Gem")}: they make collecting much easier.

{R("altar/soul_snare")}
""")

page("demon_will/will/demon_will.md", "Demon Will", "bloodmagic:basemonstersoul",
     ["bloodmagic:basemonstersoul", "bloodmagic:basemonstersoul_corrosive", "bloodmagic:basemonstersoul_destructive",
      "bloodmagic:basemonstersoul_steadfast", "bloodmagic:basemonstersoul_vengeful"], f"""
# Demon Will

Once you have a Blood Altar, gather some {I("basemonstersoul")}. Two ways:

- Kill a mob hit by a {P("demon_will/will/soul_snare.md", "Soul Snare")} while white particles show.
- Kill a hostile mob with a {P("demon_will/items/sentient_sword.md", "Sentient Sword")}.

Demon Will powers the {P("demon_will/will/soul_forge.md", "Hellfire Forge")}. In Blood Magic's lore, it is what is left when a demon imbues its will into the dead or other monsters.

Too much clutter? A {P("demon_will/will/tartaric_gems.md", "Tartaric Gem")} stores it.
""")

page("demon_will/will/soul_forge.md", "Hellfire Forge", "bloodmagic:soulforge", ["bloodmagic:soulforge"], f"""
# Hellfire Forge

The {I("soulforge")} is a core crafting block, next to the {P("altar/blood_altar.md", "Blood Altar")}. It crafts with your {P("demon_will/will/demon_will.md", "Demon Will")}:

- {P("demon_will/items/index.md", "Sentient Tools")}
- {P("demon_will/will/tartaric_gems.md", "Tartaric Gems")}
- Reagents, {P("alchemy_array/arcane_ash.md", "Arcane Ashes")} and more.

{scene("soul_forge")}

{R("soul_forge")}

Next: {P("demon_will/will/soul_forge_sides.md", "Hoppers and Pipes")}
""")

page("demon_will/will/soul_forge_sides.md", "Hoppers and Pipes", "minecraft:hopper", body=f"""
# Hoppers and Pipes

All of the Hellfire Forge's slots are reachable from any side, but each side prefers certain slots:

- Each of the four sides fills its own input slot first.
- The top fills the gem slot first.
- Items never go into the output slot.
- The bottom only takes from the output slot.
""")

page("demon_will/will/tartaric_gems.md", "Tartaric Gems", "bloodmagic:soulgempetty", ["bloodmagic:soulgempetty"], f"""
# Tartaric Gems

The Will you gather is weak on its own. A Tartaric Gem stores it, and absorbs Demon Will you drop on the floor.

- The {I("soulgempetty")} holds **64 Will**.
- To move Will between gems, hold **use** with the gem to empty: it fills the first valid gem in your inventory.

{R("soulforge/pettytartaricgem")}

Next: {P("demon_will/will/gem_upgrades.md", "Better Gems")}
""")

page("demon_will/will/gem_upgrades.md", "Better Gems", "bloodmagic:soulgemgreater",
     ["bloodmagic:soulgemlesser", "bloodmagic:soulgemcommon", "bloodmagic:soulgemgreater"], f"""
# Better Gems

Each upgrade quadruples the storage:

- {I("soulgemlesser")}: **256 Will**. Diamond, Lapis and Redstone.
- {I("soulgemcommon")}: **1,024 Will**. Needs an {P("altar/slates.md", "Imbued Slate")}, a Diamond and a Block of Gold.
- {I("soulgemgreater")}: **4,096 Will**. Needs a Demonic Slate, a {I("weakbloodshard")} and a {P("demon_will/will/crystallized_will.md", "Demon Will Crystal")}.

You only need one gem to upgrade: the forge takes Will from the gem it crafts before the gem in its Gem Slot. Leftover Will stays in the new gem.

{R("soulforge/lessertartaricgem", "soulforge/commontartaricgem", "soulforge/greatertartaricgem")}
""")

page("demon_will/will/aura.md", "Demon Will Aura", "bloodmagic:demoncrucible", ["bloodmagic:demoncrucible"], f"""
# Demon Will Aura

Will also exists in the world around you. Burn it in a {I("demoncrucible")} to release it into the **Aura**.

- Put in a charged {P("demon_will/will/tartaric_gems.md", "Tartaric Gem")}, Demon Will or Demon Crystals.
- **Crystals** are used up when the chunk's Will dips below 50.
- **Demon Will** (as items or from a gem) is used a bit at a time, as needed.

Some rituals benefit from Will in the Aura, and it lets you grow {P("demon_will/will/crystallized_will.md", "Will Crystals")}.

{scene("demon_crucible")}

{R("soulforge/demon_crucible")}
""")

page("demon_will/will/aura_chunks.md", "Moving the Aura", "bloodmagic:demonpylon", ["bloodmagic:demonpylon"], f"""
# Moving the Aura

The Aura is **per chunk**: Will you burn fills the chunk you burn it in, up to **100 of each type**. Measure it with the {P("demon_will/will/aura_gauge.md", "Aura Gauge")}.

- A {I("demonpylon")} draws all kinds of Will from the adjacent chunks (not diagonals).
- Chain several pylons to move Will further.
- A Tartaric Gem in a {P("demon_will/will/soul_forge.md", "Hellfire Forge")} quickly absorbs Will from its chunk. With an aspect of Will in the chunk and an **empty** gem, the gem fills with that aspect.

{R("soulforge/demon_pylon")}
""")

page("demon_will/will/aura_gauge.md", "Demon Will Aura Gauge", "bloodmagic:demonwillgauge", ["bloodmagic:demonwillgauge"], f"""
# Demon Will Aura Gauge

While the {I("demonwillgauge")} is in your inventory, a HUD in the top left shows the Will in the local {P("demon_will/will/aura.md", "Aura")}.

Bars, top to bottom: **Raw**, **Corrosive**, **Steadfast**, **Destructive**, **Vengeful**.

Hold **sneak** to see the number for each aspect, from 1 to 100 (a chunk's maximum per aspect).

{R("soulforge/demon_will_gauge")}
""")

page("demon_will/will/crystallized_will.md", "Crystallized Will", "bloodmagic:defaultcrystal",
     ["bloodmagic:demoncrystallizer", "bloodmagic:defaultcrystal"], f"""
# Crystallized Will

Put Will into the {P("demon_will/will/aura.md", "Aura")}, then build a {I("demoncrystallizer")}. It slowly uses Will from the Aura to grow {I("defaultcrystal")} spires.

- The first spire costs **100 Will**; each next one **45**.
- A spire burns for **50** in a Demon Crucible: a net gain of 5.
- A cluster grows up to **7 spires**.

Harvesting:

- With more than **512 Will** in your inventory (in any gems, of one type), **use** the cluster with an empty hand: all but the central spire come off.
- Or break the whole thing with a pickaxe.

{R("soulforge/demon_crystallizer")}
""")

page("demon_will/will/aspected_will.md", "Will Aspects", "bloodmagic:vengefulcrystal",
     ["bloodmagic:steadfastcrystal", "bloodmagic:destructivecrystal", "bloodmagic:vengefulcrystal", "bloodmagic:corrosivecrystal"], f"""
# Will Aspects

Besides **Raw** Will, there are four aspects of Crystallized Will:

- {I("steadfastcrystal")}
- {I("destructivecrystal")}
- {I("vengefulcrystal")}
- {I("corrosivecrystal")}

The {P("rituals/list/crystal_split.md", "Resonance of the Faceted Crystal")} splits a Raw cluster into aspected ones.

Burn them in a Demon Crucible like Raw Will to release them into the Aura, where rituals can use them.

To fill a gem with an aspect: put an **empty** Tartaric Gem in a Hellfire Forge in the same chunk as a Demon Crucible, then feed the crucible crystals of that aspect.

The forge accepts any kind of Will for crafting, so you needn't juggle aspects across gems.
""")

page("demon_will/will/sentient_aspects.md", "Aspects on Sentient Tools", "bloodmagic:soulsword", body=f"""
# Aspects on Sentient Tools

Aspects change how your {P("demon_will/items/index.md", "Sentient Tools")} behave:

- **Raw**: more damage.
- **Corrosive**: like Raw, and attacks may poison or wither.
- **Vengeful**: less damage than Raw, faster attacks, and a speed buff that grows with your Will.
- **Steadfast**: less damage than Raw, and Absorption after a kill.
- **Destructive**: the most damage of all, but slower attacks.

Tools take the aspect you carry the **most** of: 10 Corrosive in one gem and 1,000 Raw in another leaves your sword Raw. **Use** a tool to refresh it.
""")

page("demon_will/will/crystal_clusters.md", "Crystal Clusters", "bloodmagic:rawdemoncrystal",
     ["bloodmagic:rawdemoncrystal", "bloodmagic:steadfastdemoncrystal", "bloodmagic:destructivedemoncrystal",
      "bloodmagic:vengefuldemoncrystal", "bloodmagic:corrosivedemoncrystal"], f"""
# Crystal Clusters

Gathering Will by hand is slow. To automate it, start with 4 Will Crystals of one kind and forge a **Crystal Cluster**.

- Place it in any chunk and supply the chunk with Will of the same type.
- New spires grow, as on a Demon Crystallizer.
- Collect broken crystals with the {P("rituals/list/zephyr.md", "Call of the Zephyr")}, and feed them back into a Demon Crucible with {P("demon_will/routing/routing_nodes.md", "Routing Nodes")}.

The {P("rituals/list/crystal_harvest.md", "Crack of the Fractured Crystal")} breaks off the new spires for you.

It is slow: about 1 Will per minute per spire.

{scene("crystal_clusters", 2)}

{R("soulforge/raw_crystal_block", "soulforge/steadfast_crystal_block", "soulforge/destructive_crystal_block", "soulforge/vengeful_crystal_block", "soulforge/corrosive_crystal_block")}
""")

page("demon_will/will/will_catalysts.md", "Will Catalysts", "bloodmagic:rawcatalyst",
     ["bloodmagic:rawcatalyst", "bloodmagic:steadfastcatalyst", "bloodmagic:destructivecatalyst",
      "bloodmagic:vengefulcatalyst", "bloodmagic:corrosivecatalyst"], f"""
# Will Catalysts

**Use** a catalyst on a Crystal Cluster of the same type to turbocharge it:

- Each spire costs **25 Will** instead of 45.
- Growth is **ten times** faster.
- One dose lasts **10 spires**: a net bonus of 200 Will per catalyst.
- A second dose makes it last 20 growths, with no other benefit.

The {P("rituals/list/forsaken_soul.md", "Gathering of the Forsaken Souls")} applies catalysts for you.

{R("soulforge/raw_catalyst", "soulforge/steadfast_catalyst", "soulforge/destructive_catalyst", "soulforge/vengeful_catalyst", "soulforge/corrosive_catalyst")}
""")

# ---------------------------------------------------------------- demonic items
page("demon_will/items/index.md", "Demonic Items", "bloodmagic:soulsword", body=f"""
# Demonic Items

From the functional to the deadly, Demon Will unlocks powerful tools.

- {P("demon_will/items/sentient_sword.md", "Sentient Sword")}
- {P("demon_will/items/sentient_pickaxe.md", "Sentient Pickaxe")}
- {P("demon_will/items/sentient_axe.md", "Sentient Axe")}
- {P("demon_will/items/sentient_shovel.md", "Sentient Shovel")}
- {P("demon_will/items/sentient_scythe.md", "Sentient Scythe")}
- {P("demon_will/items/charges/index.md", "Explosive Charges")}

All Sentient Tools are highly enchantable and are repaired with {P("demon_will/will/crystallized_will.md", "Crystallized Will")} in an Anvil.
""")

page("demon_will/items/sentient_sword.md", "Sentient Sword", "bloodmagic:soulsword", ["bloodmagic:soulsword"], f"""
# Sentient Sword

The {I("soulsword")} collects {P("demon_will/will/demon_will.md", "Demon Will")} far better than Soul Snares.

- It seems weak at first: it is powered by the Will you carry, so a {P("demon_will/will/tartaric_gems.md", "Tartaric Gem")} is a must.
- **Use** it to update its stats, after gaining a lot of Will or trying a new {P("demon_will/will/sentient_aspects.md", "aspect")}.

{R("soulforge/sentientsword")}
""")

for key, title, item, rid, text in [
    ("sentient_pickaxe", "Sentient Pickaxe", "soulpickaxe", "soulforge/sentientpickaxe",
     "Improves with Will, cutting through stone with ease.\n\n- With no Will, only slightly better than the Iron Pickaxe it came from.\n- With a full enough Tartaric Gem, it surpasses even Netherite."),
    ("sentient_axe", "Sentient Axe", "soulaxe", "soulforge/sentientaxe",
     "A clear improvement on its iron counterpart, with much more damage: a fearsome, if unwieldy, weapon.\n\n- With no Will, only slightly better than an Iron Axe.\n- With a full enough Tartaric Gem, it surpasses even Netherite."),
    ("sentient_shovel", "Sentient Shovel", "soulshovel", "soulforge/sentientshovel",
     "A clear improvement on its iron counterpart, even without Will.\n\n- With no Will, only slightly better than an Iron Shovel.\n- With a full enough Tartaric Gem, it surpasses even Netherite."),
    ("sentient_scythe", "Sentient Scythe", "soulscythe", "soulforge/sentientscythe",
     "Will has made this hoe a fearsome weapon.\n\n- Slow and not as strong as the others, but each swing deals full damage to **all** enemies in range: great for crowds.\n- With no Will it is blunt; with a full enough Tartaric Gem it is devastating.\n- It still works as a hoe."),
]:
    page(f"demon_will/items/{key}.md", title, f"bloodmagic:{item}", [f"bloodmagic:{item}"], f"""
# {title}

{I(item)}

{text}

{R(rid)}
""")

# ---------------------------------------------------------------- routing
page("demon_will/routing/index.md", "Item Routing", "bloodmagic:masterroutingnode", body=f"""
# Item Routing

Who needs hoppers? Blood Magic has its own item routing network, with filters to sort what you need.

- {P("demon_will/routing/routing_nodes.md", "Routing Nodes")}
- {P("demon_will/routing/master_node.md", "Master Routing Node")}
- {P("demon_will/routing/nodes.md", "Input and Output Nodes")}
- {P("demon_will/routing/node_router.md", "Node Router")}
- {P("demon_will/routing/setup.md", "Setting Up a Network")}
- {P("demon_will/routing/filter_parts.md", "Filter Parts")}
- {P("demon_will/routing/standard_filter.md", "Standard Item Filter")}
- {P("demon_will/routing/tag_filter.md", "Tag Item Filter")}
- {P("demon_will/routing/mod_filter.md", "Mod Item Filter")}
- {P("demon_will/routing/enchant_filter.md", "Enchantments Item Filter")}
- {P("demon_will/routing/upgrades.md", "Upgrades")}
""")

page("demon_will/routing/routing_nodes.md", "Routing Nodes", "bloodmagic:masterroutingnode", body=f"""
# Routing Nodes

Hauling items by hand is fine for some, but you are a sanguimancer with Demon Will. **Routing Nodes** move, sort and filter items, sending them magically through the air.

A network has three parts:

- {I("inputroutingnode")}s take items **out** of the inventories next to them.
- {I("outputroutingnode")}s put items **into** the inventories next to them.
- Exactly one {I("masterroutingnode")}.

Every node must trace a route back to the master, directly or through other nodes.

{scene("routing_nodes", 3)}
""")

page("demon_will/routing/master_node.md", "Master Routing Node", "bloodmagic:masterroutingnode", ["bloodmagic:masterroutingnode"], f"""
# Master Routing Node

The {I("masterroutingnode")} controls and directs the network: its brain. It takes the network's {P("demon_will/routing/upgrades.md", "upgrades")}.

{R("soulforge/master_routing_node")}
""")

page("demon_will/routing/nodes.md", "Input and Output Nodes", "bloodmagic:inputroutingnode",
     ["bloodmagic:inputroutingnode", "bloodmagic:outputroutingnode", "bloodmagic:itemroutingnode"], f"""
# Input and Output Nodes

- {I("inputroutingnode")}s draw items into the network.
- {I("outputroutingnode")}s export them out again.
- Plain {I("itemroutingnode")}s extend the network past the 16-block reach of one link.

A placed Input or Output Node connects to **all adjacent inventories**, but does nothing without a **filter** in at least one side's slot.

{R("soulforge/routing_node", "soulforge/input_routing_node", "soulforge/output_routing_node")}
""")

page("demon_will/routing/node_router.md", "Node Router", "bloodmagic:noderouter", ["bloodmagic:noderouter"], f"""
# Node Router

The {I("noderouter")} links nodes into a network.

1. **Sneak + use** it on a node.
2. Do the same on another node within **16 blocks**. They are now linked.

To deselect a node, **use** it on any other block.

*A slightly magical stick.*

{R("soulforge/node_router")}
""")

page("demon_will/routing/setup.md", "Setting Up a Network", "bloodmagic:itemrouterfilterexact", body=f"""
# Setting Up a Network

1. Link your Input and Output Nodes to a network with exactly one Master Routing Node, using the {P("demon_will/routing/node_router.md", "Node Router")}.
2. Open a node and put a filter in the slot of each side that faces an inventory. Each side holds one filter.
3. Items now move by the rules in your filters.

Example: a {P("demon_will/routing/standard_filter.md", "Standard Item Filter")} for Iron Ore on top of a furnace, one for Coal on its side, and an Input Node below set to Iron Ingots.

Nodes don't have to link to the master directly: any node on the network will do.
""")

page("demon_will/routing/filter_parts.md", "Filter Parts", "bloodmagic:componentframeparts", ["bloodmagic:componentframeparts"], f"""
# Filter Parts

{I("componentframeparts")} go into every filter. They have no use on their own.

{R("alchemytable/component_frame_parts")}
""")

page("demon_will/routing/standard_filter.md", "Standard Item Filter", "bloodmagic:itemrouterfilterexact", ["bloodmagic:itemrouterfilterexact"], f"""
# Standard Item Filter

The {I("itemrouterfilterexact")} picks up to **9 items** to take from, or put into, the inventory beside a node.

- Each item has a quantity; blank means **all**.
- In an **Input Node**, the quantity is how many to leave in the inventory; anything above it goes into the network.
- In an **Output Node**, the quantity is how many to fill the inventory up to; the rest stays in the network.

{R("alchemytable/router_filter")}
""")

page("demon_will/routing/upgrades.md", "Upgrades", "bloodmagic:mastercore", ["bloodmagic:mastercore", "bloodmagic:mastercorespeed"], f"""
# Upgrades

Upgrades go in the Master Routing Node.

- {I("mastercore")} (Basic Routing Logic Upgrade): the network moves 16 items per operation; each upgrade adds **8**. Stacks to 16: up to **144** items a second, split over several stacks if needed.
- {I("mastercorespeed")} (Basic Routing Speed Upgrade): one operation every 20 ticks by default; each upgrade removes **1 tick**. Up to 19: every tick.

{R("soulforge/master_node_upgrade", "soulforge/master_node_upgrade_speed")}
""")

# ================================================================ RITUALS
page("rituals/index.md", "Rituals", "bloodmagic:masterritualstone", body=f"""
# Rituals

Rituals use LP from your {P("altar/soul_network.md", "Soul Network")} for all kinds of tasks.

- {P("rituals/basics.md", "Getting Started")}
- {P("rituals/building.md", "Building a Ritual")}
- {P("rituals/troubleshooting.md", "Troubleshooting")}
- {P("rituals/activation_crystals.md", "Activation Crystals")}
- {P("rituals/ritual_stones.md", "Ritual Stones")}
- {P("rituals/ritual_diviner.md", "The Ritual Diviner")}
- {P("rituals/inscription_tools.md", "Inscription Tools")}
- {P("rituals/ritual_tinkerer.md", "Ritual Tinkerer")}
- {P("rituals/list/index.md", "List of Rituals")}
""")

page("rituals/basics.md", "Getting Started", "bloodmagic:activationcrystalweak", body=f"""
# Getting Started

Once your {P("altar/blood_altar.md", "Blood Altar")} is at **Tier 3**, rituals open up. You need:

- An {P("rituals/activation_crystals.md", "Activation Crystal")}. At Tier 3 only the Weak one is available.
- A {I("masterritualstone")}: every ritual has exactly one at its centre.
- Enough {P("rituals/ritual_stones.md", "Ritual Stones")} to build it.
- Recommended: a {P("rituals/ritual_diviner.md", "Ritual Diviner")}, which makes building much easier.

{scene("master_ritual_stone", 4)}
""")

page("rituals/building.md", "Building a Ritual", "bloodmagic:ritualdiviner", body=f"""
# Building a Ritual

1. **Sneak + use** the Ritual Diviner until it shows the ritual you want. Hover it and hold **sneak** to see how many runes it needs.
2. Place a Master Ritual Stone.
3. Hold **use** on it with the Diviner until all stones are placed and painted.
4. **Use** the Master Ritual Stone with your Activation Crystal.

If all is right, you get the message *"A rush of energy flows through the ritual!"*: the ritual is active.
""")

page("rituals/troubleshooting.md", "Troubleshooting", "minecraft:barrier", body=f"""
# Troubleshooting

- *"You feel a push, but are too weak to complete this ritual"*: your Soul Network lacks the LP to start it.
- *"You feel that these runes are not configured correctly..."*: a rune is wrong. Check for blockages and build it again. Some rituals reach several blocks above and below the stone.
- No message at all: bind the crystal to a network by **using** it.

The crystal needn't be bound to **your** network: anyone holding another player's crystal starts rituals with that player's LP. Guard yours well!

All rituals respond to **redstone**: a lever on the Master Ritual Stone turns it off. With {P("altar/redstone.md", "the altar's comparator")}, rituals can shut down before your network runs dry.
""")

page("rituals/activation_crystals.md", "Activation Crystals", "bloodmagic:activationcrystalweak",
     ["bloodmagic:activationcrystalweak", "bloodmagic:activationcrystalawakened", "bloodmagic:activationcrystalcreative"], f"""
# Activation Crystals

A ritual needs an effort of will to open a channel from your Soul Network. The {I("activationcrystalweak")} lets you focus enough to do it.

**Use** a bound crystal on a Master Ritual Stone to start the ritual it belongs to, if it is built right.

{R("weak_activation_crystal")}
""")

page("rituals/ritual_stones.md", "Ritual Stones", "bloodmagic:waterritualstone",
     ["bloodmagic:ritualstone", "bloodmagic:masterritualstone", "bloodmagic:waterritualstone", "bloodmagic:fireritualstone",
      "bloodmagic:earthritualstone", "bloodmagic:airritualstone", "bloodmagic:duskritualstone", "bloodmagic:lightritualstone"], f"""
# Ritual Stones

{I("ritualstone")}s are the canvas for your rituals. They look nifty too.

Paint them by hand with the {P("rituals/inscription_tools.md", "Inscription Tools")}, which now last forever: decorate your base with Fire Ritual Stones to your heart's content.

{scene("ritual_stones", 3)}

{R("ritual_stone_blank", "ritual_stone_master")}
""")

page("rituals/ritual_diviner.md", "The Ritual Diviner", "bloodmagic:ritualdiviner", ["bloodmagic:ritualdiviner", "bloodmagic:ritualdivinerdusk"], f"""
# The Ritual Diviner

The {I("ritualdiviner")} builds rituals for you.

- **Sneak + use** or **sneak + attack**: cycle through the rituals either way.
- **Use** in the air: change the way the ritual faces (only a few care, like the {P("rituals/list/speed.md", "Ritual of Speed")}).
- **Use** on a Master Ritual Stone: build the selected ritual from the Ritual Stones you carry.

It breaks replaceable blocks (tall grass, snow) but not solid ones: clear the area first.

The basic Diviner builds only the simpler rituals. The {I("ritualdivinerdusk")} needs Dusk Inscription Tools from a Tier 4 altar. Neither ever runs out.

{R("ritual_diviner_0", "ritual_diviner_1")}
""")

page("rituals/inscription_tools.md", "Inscription Tools", "bloodmagic:waterscribetool",
     ["bloodmagic:airscribetool", "bloodmagic:firescribetool", "bloodmagic:waterscribetool",
      "bloodmagic:earthscribetool", "bloodmagic:duskscribetool"], f"""
# Inscription Tools

- The basic Diviner needs one of each of the four elemental tools: **1,000 LP** each in a **Tier 3** altar.
- The Dusk Diviner needs two Dusk tools: **2,000 LP** each in a **Tier 4** altar.

You can also inscribe runes by hand, but that is slow and inaccurate: best kept for decoration.

{R("altar/air_tool", "altar/fire_tool", "altar/water_tool", "altar/earth_tool", "altar/dusk_tool")}
""")

page("rituals/ritual_tinkerer.md", "Ritual Tinkerer", "bloodmagic:ritualtinkerer", ["bloodmagic:ritualtinkerer"], f"""
# Ritual Tinkerer

The {I("ritualtinkerer")} gets the most out of your rituals. **Sneak + use** cycles its three modes:

- **Information**: describes the ritual, like the Ritual Diviner.
- **Set Will Consumed**: picks which kinds of Demon Will the ritual uses from the {P("demon_will/will/aura.md", "Aura")}. Carry one Demon Will Crystal in your hotbar per kind you want.
- **Define Area**: sets and shows the ritual's zone. With several zones, **sneak + use** on the Master Ritual Stone cycles them. Bigger areas cost more LP.

{R("ritual_reader")}
""")

# ---------------------------------------------------------------- ritual list
# (key, name, lang key, icon, dusk?, description, extra lines)
RIT = [
    ("water", "Ritual of the Full Spring", "water", "waterRitual", "minecraft:water_bucket", False, []),
    ("lava", "Serenade of the Nether", "lava", "lavaRitual", "minecraft:lava_bucket", False, []),
    ("green_grove", "Ritual of the Green Grove", "green_grove", "greenGroveRitual", "minecraft:bone_meal", False, []),
    ("jumping", "Ritual of the High Jump", "jumping", "jumpRitual", "minecraft:diamond_boots", False, []),
    ("magnetism", "Ritual of Magnetism", "magnetism", "magneticRitual", "minecraft:iron_ore", False,
     ["By default it searches down to bedrock, 3 blocks out from the Master Ritual Stone. A block under the stone widens that:",
      "- Block of Iron: 7 blocks\n- Block of Gold: 15 blocks\n- Block of Diamond: 31 blocks"]),
    ("zephyr", "Call of the Zephyr", "zephyr", "zephyrRitual", "minecraft:hopper", False, []),
    ("felling", "Crash of the Timberman", "felling", "fellingRitual", "minecraft:oak_sapling", False, []),
    ("placer", "Domain of the Filler", "placer", "placerRitual", "minecraft:dispenser", False, []),
    ("full_stomach", "Ritual of the Satiated Stomach", "full_stomach", "fullStomachRitual", "minecraft:cake", False, []),
    ("harvest", "Reap of the Harvest Moon", "harvest", "harvestRitual", "minecraft:wheat", True, []),
    ("animal_growth", "Ritual of the Shepherd", "animal_growth", "animalGrowthRitual", "minecraft:white_wool", True, []),
    ("regeneration", "Ritual of Regeneration", "regeneration", "regenerationRitual", "minecraft:golden_apple", True,
     ["Vampirism needs Corrosive Will."]),
    ("speed", "Ritual of Speed", "speed", "speedRitual", "minecraft:sugar", True, []),
    ("feathered_knife", "Ritual of the Feathered Knife", "feathered_knife", "featheredKnifeRitual", "bloodmagic:sacrificialdagger", True, []),
    ("well_of_suffering", "Well of Suffering", "well_of_suffering", "wellOfSufferingRitual", "bloodmagic:daggerofsacrifice", True,
     ["Put a Blood Orb in the altar, and maybe a few Runes of Sacrifice, and you need never worry about LP again, as long as you supply the mobs.",
      "It links to one altar at a time. Mobs still drop their non-player-kill drops."]),
    ("ellipsoid", "Focus of the Ellipsoid", "ellipsoid", "ellipseRitual", "minecraft:bucket", True,
     ["Purely aesthetic: for the budding, yet lazy, builder. Great for complex shapes, like the mighty gold dome above your Evil Lair."]),
    ("sphere", "Dawn of the New Moon", "sphere", "sphereRitual", "minecraft:ender_pearl", True, []),
    ("condor", "Reverence of the Condor", "condor", "condorRitual", "minecraft:feather", True,
     ["The flight works like the {FLIGHT} effect."]),
    ("grounding", "The Sinner's Burden", "grounding", "groundingRitual", "minecraft:dirt", False, []),
    ("crushing", "Ritual of the Crusher", "crushing", "crushingRitual", "minecraft:iron_pickaxe", True,
     ["With Vengeful Will it compresses the chest: Coal into Blocks of Coal, Redstone Dust into Blocks of Redstone, and so on."]),
    ("geode", "Ritual of the Geode's Bounty", "geode", "geode", "minecraft:amethyst_cluster", False, []),
    ("yawning_void", "Yawning of the Void", "yawning_void", "yawningVoidRitual", "minecraft:black_stained_glass", True,
     ["For a filter, put a {STD}, {TAG} or {MOD} Item Filter into the linked chest. It uses the first one it finds. Deny lists work too!"]),
    ("crystal_harvest", "Crack of the Fractured Crystal", "crystal_harvest", "crystalHarvestRitual", "bloodmagic:defaultcrystal", True, []),
    ("crystal_split", "Resonance of the Faceted Crystal", "crystal_split", "crystalSplitRitual", "bloodmagic:vengefulcrystal", True,
     ["It takes a Raw Crystal Cluster with **at least 5 spires**, 2 blocks above the Master Ritual Stone, and splits it into single spires of each aspect above the 4 elemental Ritual Stones.",
      "The spacing fits a Demon Crystallizer on top of the Master Ritual Stone."]),
    ("forsaken_soul", "Gathering of the Forsaken Souls", "forsaken_soul", "forsakenSoulRitual", "bloodmagic:rawcatalyst", False,
     ["See {CAT}."]),
    ("armour_evolve", "Ritual of Living Evolution", "armour_evolve", "armourEvolveRitual", "bloodmagic:livingplate", True,
     ["Stand on the Master Ritual Stone wearing {LIVING} to use it."]),
    ("upgrade_remove", "Sound of the Cleansing Soul", "upgrade_remove", "upgradeRemoveRitual", "bloodmagic:upgradetome", True,
     ["Stand on the Master Ritual Stone wearing your {LIVING}. See {TOMES}."]),
    ("downgrade", "Penance of the Leaden Soul", "downgrade", "downgradeRitual", "bloodmagic:upgradescraps", True,
     ["Put Upgrade Tomes (or Upgrade Scraps) and one **key item** per level into the linked chest while wearing your Living Armour. See {DOWN}."]),
]
# Activation cost and upkeep, as the port's ritual.rs (from Java's rituals) has them.
COST = {"water": (500, 25, 1), "well_of_suffering": (40000, 2, 25), "feathered_knife": (25000, 20, 20),
        "jumping": (5000, None, 1), "full_stomach": (100000, 100, 20), "placer": (5000, 50, 5), "zephyr": (1000, 1, 1),
        "felling": (20000, 10, 1), "magnetism": (5000, 50, 40), "regeneration": (25000, 100, 50), "speed": (1000, 5, 1),
        "green_grove": (5000, 20, 20), "lava": (10000, 500, 1), "harvest": (20000, 20, 5), "ellipsoid": (20000, 10, 1),
        "sphere": (20000, 10, 1), "animal_growth": (10000, 2, 20),
        "condor": (1000000, 5, 10), "crystal_harvest": (40000, 50, 25), "forsaken_soul": (40000, 2, 25),
        "grounding": (5000, "up to its range's volume / 10,000 in LP (at least 1), every tick", 1),
        "yawning_void": (5000, 10, 10), "crushing": (5000, 7, 40), "geode": (50000, 50, 20), "crystal_split": (20000, 1000, 20),
        "armour_evolve": (50000, 0, 1), "upgrade_remove": (25000, 0, 1), "downgrade": (10000, 10, 1)}
RIT_LINKS = {
    "{FLIGHT}": P("alchemy_table/flasks/effects/flight.md", "Flight"),
    "{STD}": P("demon_will/routing/standard_filter.md", "Standard"),
    "{TAG}": P("demon_will/routing/tag_filter.md", "Tag"),
    "{MOD}": P("demon_will/routing/mod_filter.md", "Mod"),
    "{CAT}": P("demon_will/will/will_catalysts.md", "Will Catalysts"),
    "{LIVING}": P("alchemy_array/living/index.md", "Living Armour"),
    "{TOMES}": P("alchemy_array/living/tome.md", "Upgrade Tomes"),
    "{DOWN}": P("alchemy_array/living/downgrades.md", "Downgrades"),
}
LANG = json.load(open(sys.argv[2], encoding="utf-8"))
ORDER = ["info", "default", "corrosive", "destructive", "steadfast", "vengeful"]


def ritual_lines(key):
    pre = f"ritual.bloodmagic.{key}"
    out = {}
    for k, v in LANG.items():
        if k == pre + ".info":
            out["info"] = v
        elif k.startswith(pre + ".") and k.endswith(".info"):
            out[k[len(pre) + 1:-5]] = v.replace("%%", "%")
    return out


page("rituals/list/index.md", "List of Rituals", "bloodmagic:masterritualstone", body=f"""
# List of Rituals

Simpler rituals are open to you with a Tier 3 altar; the advanced ones need **Dusk** runes, and so a Tier 4 altar.

""" + "\n".join(f"- {P(f'rituals/list/{k}.md', n)}" for k, n, *_ in RIT) + "\n")

for key, name, rid, lkey, icon, dusk, extra in RIT:
    lines = ritual_lines(lkey)
    desc = lines.pop("info")
    act, cost, every = COST[rid]
    for k, v in RIT_LINKS.items():
        extra = [e.replace(k, v) for e in extra]
    if cost is None:
        upkeep = "up to the height of its Power area in LP (5 by default), every tick"
    elif isinstance(cost, str):
        upkeep = cost
    elif cost == 0:
        upkeep = "none"
    else:
        upkeep = f"up to {cost:,} LP every tick" if every == 1 else f"up to {cost:,} LP every {every} ticks"
    diviner = P("rituals/ritual_diviner.md", "Dusk Ritual Diviner" if dusk else "Ritual Diviner")
    will, areas = [], []
    for k in ORDER[1:]:
        v = lines.pop(k, None)
        if v and not v.endswith(")") and "Unimplemented" not in v:
            will.append(v)
    for k, v in lines.items():
        if "Unimplemented" not in v and v not in will:
            areas.append(v)

    def fmt(v, area=False):
        if v.startswith("(") and ")" in v:
            tag, rest = v[1:].split(")", 1)
            if area and tag in ("Raw", "Corrosive", "Destructive", "Steadfast", "Vengeful"):
                tag += " Will area"
            return f"- **{tag}**: {rest.strip()}"
        return f"- {v}"
    body = f"# {name}\n\n{desc}\n\n- Activation: **{act:,} LP**\n- Running cost: {upkeep}\n- Build it with a {diviner}\n"
    if extra:
        body += "\n" + "\n\n".join(extra) + "\n"
    if areas:
        body += "\nAreas (set with the " + P("rituals/ritual_tinkerer.md", "Ritual Tinkerer") + "):\n\n" + "\n".join(fmt(a, True) for a in areas) + "\n"
    if will:
        body += "\nDemon Will in the Aura:\n\n" + "\n".join(fmt(w) for w in will) + "\n"
    page(f"rituals/list/{key}.md", name, icon, body=body)

# ================================================================ DUNGEONS (blocks)
page("dungeons/index.md", "Demon Realm Blocks", "bloodmagic:dungeon_eye", body=f"""
# Demon Realm Blocks

The blocks of the **Demon Realm**: its stone, its metal and its strange fixtures.

- {P("dungeons/demon_stone.md", "Demon Stone")}
- {P("dungeons/demon_stone_aspects.md", "Aspected Demon Stone")}
- {P("dungeons/demonite.md", "Demonite")}
- {P("dungeons/hellforged_block.md", "Hellforged Blocks")}
- {P("dungeons/dungeon_eye.md", "Demon Eyes")}
- {P("dungeons/dungeon_emitter.md", "Dungeon Emitter")}
- {P("dungeons/tau.md", "Tau Fruit")}
""")

page("dungeons/demon_stone.md", "Demon Stone", "bloodmagic:dungeon_stone", ["bloodmagic:dungeon_stone"], f"""
# Demon Stone

The Demon Realm is built of an odd pale-blue material, aptly named **Demon Stone**. It is stone infused with a little Will.

It is aggressive to material from our world: mix Demon Stone with regular stone and you just get more Demon Stone.

Cut it in a **stonecutter** into all kinds of patterns.

{scene("demon_stone", 3)}

{R("dungeon_stone", "dungeon_stone_spread")}
""")

page("dungeons/demon_stone_aspects.md", "Aspected Demon Stone", "bloodmagic:dungeon_stone_vengeful",
     ["bloodmagic:dungeon_stone_corrosive", "bloodmagic:dungeon_stone_destructive",
      "bloodmagic:dungeon_stone_steadfast", "bloodmagic:dungeon_stone_vengeful"], f"""
# Aspected Demon Stone

Stone with **Corrosive**, **Destructive**, **Steadfast** or **Vengeful** Will makes coloured Demon Stone. Like the raw kind, it spreads, and cuts into every pattern in a stonecutter.

{R("dungeon_stone_corrosive", "dungeon_stone_destructive", "dungeon_stone_steadfast", "dungeon_stone_vengeful")}

{R("dungeon_stone_corrosive_spread", "dungeon_stone_destructive_spread", "dungeon_stone_steadfast_spread", "dungeon_stone_vengeful_spread")}
""")

page("dungeons/demonite.md", "Demonite", "bloodmagic:dungeon_ore",
     ["bloodmagic:dungeon_ore", "bloodmagic:rawdemonite", "bloodmagic:ingot_hellforged", "bloodmagic:sand_hellforged",
      "bloodmagic:demonitefragment", "bloodmagic:demonitegravel", "bloodmagic:rawdemoniteblock"], f"""
# Demonite

{I("dungeon_ore")} makes {I("ingot_hellforged")}s and {I("sand_hellforged")}.

- Mined with Silk Touch, the ore drops itself.
- Otherwise it drops {I("rawdemonite")}.

{R("smelting/ingot_from_demonite", "smelting/ingot_from_raw_hellforged", "smelting/ingot_hellforged")}

In the {P("utility/arc/index.md", "ARC")}:

{R("arc/dustsfrom_gravel_hellforged", "arc/dustsfrom_ore_hellforged", "arc/dustsfrom_raw_hellforged", "arc/fragmentshellforged", "arc/gravelshellforged")}
""")

page("dungeons/hellforged_block.md", "Hellforged Blocks", "bloodmagic:dungeon_metal",
     ["bloodmagic:dungeon_metal", "bloodmagic:dungeon_metal_corrosive", "bloodmagic:dungeon_metal_destructive",
      "bloodmagic:dungeon_metal_steadfast", "bloodmagic:dungeon_metal_vengeful"], f"""
# Hellforged Blocks

Nine Hellforged Ingots make a {I("dungeon_metal")}, the corner block of a {P("altar/tier5.md", "Tier 5 altar")}.

- A stonecutter makes decorative variants tainted with Corrosive, Destructive, Steadfast or Vengeful Will.
- Each crafts back into 9 Hellforged Ingots.

{R("hellforged_block", "raw_hellforged_block")}
""")

page("dungeons/dungeon_eye.md", "Demon Eyes", "bloodmagic:dungeon_eye",
     ["bloodmagic:dungeon_eye", "bloodmagic:dungeon_eye_corrosive", "bloodmagic:dungeon_eye_destructive",
      "bloodmagic:dungeon_eye_steadfast", "bloodmagic:dungeon_eye_vengeful"], f"""
# Demon Eyes

A {I("dungeon_eye")} is a light-emitting block of the Demon Realm, in five colours.

{R("dungeon_eye", "dungeon_eye_corrosive", "dungeon_eye_destructive", "dungeon_eye_steadfast", "dungeon_eye_vengeful")}
""")

page("dungeons/dungeon_emitter.md", "Dungeon Emitter", "bloodmagic:dungeon_emitter", ["bloodmagic:dungeon_emitter"], f"""
# Dungeon Emitter

The {I("dungeon_emitter")} gives a constant, steady redstone signal, like a Redstone Block.

{R("dungeon_emitter")}
""")

# ================================================================ UTILITY
page("utility/index.md", "Utility Blocks & Items", "bloodmagic:lavacrystal", body=f"""
# Utility Blocks & Items

The "miscellaneous" bin: general information, and anything that doesn't fit another category.

- {P("utility/getting_started/index.md", "Getting Started")}
- {P("utility/arc/index.md", "Alchemical Reaction Chamber")}
- {P("utility/hydration/index.md", "ARC Hydration")}
- {P("utility/ore_processing/index.md", "Ore Processing")}
- {P("utility/incense_altar/index.md", "Incense Altar")}
- {P("utility/teleposer/index.md", "Teleposers")}
- {P("utility/lava_crystal.md", "Lava Crystal")}
- {P("utility/bloodstone_bricks.md", "Bloodstone Bricks")}
- {P("utility/experience_tome.md", "Tome of Peritia")}
""")

# ---------------------------------------------------------------- getting started
page("utility/getting_started/index.md", "Getting Started", "bloodmagic:sacrificialdagger", body=f"""
# Getting Started

A quick overview of how to progress in Blood Magic, tier by tier.

- {P("utility/getting_started/tier1.md", "Tier 1: The Altar")}
- {P("utility/getting_started/tier1_crafting.md", "Tier 1: Crafting Blocks")}
- {P("utility/getting_started/tier2.md", "Tier 2")}
- {P("utility/getting_started/tier3.md", "Tier 3")}
- {P("utility/getting_started/tier4.md", "Tier 4")}
- {P("utility/getting_started/tier5.md", "Tier 5")}
""")

page("utility/getting_started/tier1.md", "Tier 1: The Altar", "bloodmagic:altar", body=f"""
# Tier 1: The Altar

Build a {P("altar/blood_altar.md", "Blood Altar")} and a {P("altar/sacrificial_knife.md", "Sacrificial Knife")}, and make LP by sacrificing yourself.

Use that LP to make:

- A {P("altar/blood_orbs.md", "Weak Blood Orb")}
- Several {P("altar/slates.md", "Blank Slates")}
- A few {P("demon_will/will/soul_snare.md", "Soul Snares")}
""")

page("utility/getting_started/tier1_crafting.md", "Tier 1: Crafting Blocks", "bloodmagic:alchemytable", body=f"""
# Tier 1: Crafting Blocks

- The {P("alchemy_table/alchemy_table.md", "Alchemy Table")} crafts with LP from the bound Blood Orb inside: {P("alchemy_array/arcane_ash.md", "Arcane Ashes")}, sigil reagents, 2x ore processing and other odds and ends.
- An **Alchemy Array**, drawn with Arcane Ashes, takes 2 items and crafts something, such as a {P("alchemy_array/sigils/divination.md", "Divination Sigil")}.
- The {P("demon_will/will/soul_forge.md", "Hellfire Forge")} crafts with {P("demon_will/will/demon_will.md", "Demon Will")}: Tartaric Gems, Sentient Tools and more. Your first Will comes from Soul Snares; a Sentient Sword is better.
""")

page("utility/getting_started/tier2.md", "Tier 2", "bloodmagic:daggerofsacrifice", body=f"""
# Tier 2

- Make a {P("altar/dagger_of_sacrifice.md", "Dagger of Sacrifice")} to slaughter mobs for more LP.
- {P("altar/runes/index.md", "Upgrade Runes")} become available for your altar.
- More {P("alchemy_array/sigils/index.md", "Sigils")} open up.

As before, keep upgrading your altar.
""")

page("utility/getting_started/tier3.md", "Tier 3", "bloodmagic:ritualdiviner", body=f"""
# Tier 3

- Build your first {P("rituals/basics.md", "Rituals")}.
- Make {P("alchemy_array/living/index.md", "Living Armour")}: very versatile, though you'll work hard to unlock it all.
- Keep upgrading your altar, and your {P("rituals/ritual_diviner.md", "Ritual Diviner")}, for stronger rituals.
""")

page("utility/getting_started/tier4.md", "Tier 4", "bloodmagic:duskscribetool", body=f"""
# Tier 4

- The {P("rituals/ritual_diviner.md", "Dusk Ritual Diviner")} opens more advanced rituals, such as the {P("rituals/list/well_of_suffering.md", "Well of Suffering")} to automate your LP.
- Look into the {P("rituals/ritual_tinkerer.md", "Ritual Tinkerer")} and the {P("demon_will/will/aspected_will.md", "Will Aspects")}: they refine your rituals and change how your Sentient Tools work.
""")

page("utility/getting_started/tier5.md", "Tier 5", "bloodmagic:ingot_hellforged", body=f"""
# Tier 5

The top tier: everything Blood Magic offers is open to you.

- Hellforged Blocks cap the corners of the altar, and make the {I("archmagebloodorb")}.
- {I("hellforgedparts")} and Netherite Scrap double the power of each of your altar's {P("altar/runes/index.md", "Runes")}.
""")

# ---------------------------------------------------------------- ARC
page("utility/arc/index.md", "Alchemical Reaction Chamber", "bloodmagic:alchemicalreactionchamber", ["bloodmagic:alchemicalreactionchamber"], f"""
# Alchemical Reaction Chamber

The {I("alchemicalreactionchamber")} (ARC):

- works as a **furnace**,
- triples ores (see {P("utility/ore_processing/index.md", "Ore Processing")}),
- reverts Blood Orbs, Netherite and upgraded Runes.

Most of its tools wear out, but take Unbreaking or Mending.

- {P("utility/arc/tools.md", "ARC Tools")}
- {P("utility/arc/ore_chain.md", "The Ore Chain")}
- {P("utility/arc/sanguine_reverter.md", "Sanguine Reverter")}
- {P("utility/arc/automation.md", "Automation")}
- {P("utility/hydration/index.md", "Hydration")}

{scene("arc")}

{R("arc")}
""")

page("utility/arc/sanguine_reverter.md", "Sanguine Reverter", "bloodmagic:sanguinereverter", ["bloodmagic:sanguinereverter"], f"""
# Sanguine Reverter

With the {I("sanguinereverter")} as its tool, the ARC reverts Blood Orbs, Netherite and upgraded Runes to what they were made from.

{R("soulforge/sanguine_reverter")}

{R("arc/reversion/weak_blood_orb", "arc/reversion/apprentice_blood_orb", "arc/reversion/magician_blood_orb", "arc/reversion/master_blood_orb", "arc/reversion/netherite_ingot")}

Every upgraded Rune reverts like this one:

{R("arc/reversion/speed")}
""")

page("utility/arc/automation.md", "Automation", "minecraft:hopper", body=f"""
# Automation

The ARC is **sided**, like a furnace:

- **Top**: tools in and out.
- **Sides**: inputs.
- **Bottom**: outputs.

Keep that in mind when placing Hoppers or {P("demon_will/routing/routing_nodes.md", "Routing Nodes")}.
""")

# ---------------------------------------------------------------- hydration
page("utility/hydration/index.md", "ARC Hydration", "bloodmagic:primitive_hydration_cell", ["bloodmagic:primitive_hydration_cell"], f"""
# ARC Hydration

With a {I("primitive_hydration_cell")} the ARC hydrates and moisturizes all sorts of things. Don't forget to give it **water**!

Hydration Cells wear out, but take Unbreaking or Mending.

- {P("utility/hydration/clay.md", "Clay and Mud")}
- {P("utility/hydration/dye.md", "Removing Dye")}
- {P("utility/hydration/concrete.md", "Concrete")}
- {P("utility/hydration/moss.md", "Spreading Moss")}
- {P("utility/hydration/copper.md", "Oxidising Copper")}

{R("primitive_hydration_cell")}
""")

page("utility/hydration/clay.md", "Clay and Mud", "minecraft:clay_ball", body=f"""
# Clay and Mud

Clay, the cornerstone of balance, from sand or terracotta; and mud from dirt.

{R("arc/clay_from_sand", "arc/clay_from_terracotta", "arc/mud_from_dirt")}
""")

page("utility/hydration/dye.md", "Removing Dye", "minecraft:white_wool", body=f"""
# Removing Dye

Wash the dye out of beds, wool, carpet, glass and glass panes.

{R("arc/wash_bed", "arc/wash_wool", "arc/wash_carpet", "arc/wash_glass", "arc/wash_glass_pane")}
""")

COLORS = ["white", "light_gray", "gray", "black", "brown", "red", "orange", "yellow", "lime", "green", "cyan",
          "light_blue", "blue", "purple", "magenta", "pink"]
page("utility/hydration/concrete.md", "Concrete", "minecraft:white_concrete", body=f"""
# Concrete

Hydrate concrete powder of any colour into concrete.

{R(*[f"arc/solidify_{c}_concrete" for c in COLORS])}
""")

page("utility/hydration/moss.md", "Spreading Moss", "minecraft:mossy_cobblestone", body=f"""
# Spreading Moss

Cobblestone and stone bricks, with their stairs, slabs and walls, turn mossy.

{R("arc/mossify_cobblestone", "arc/mossify_cobblestone_stairs", "arc/mossify_cobblestone_slab", "arc/mossify_cobblestone_wall", "arc/mossify_stone_bricks", "arc/mossify_stone_brick_stairs", "arc/mossify_stone_brick_slab", "arc/mossify_stone_brick_wall")}
""")

page("utility/hydration/copper.md", "Oxidising Copper", "minecraft:exposed_copper", body=f"""
# Oxidising Copper

Each pass ages copper one step: exposed, weathered, then oxidized.

{R("arc/oxidize/copper_block_to_exposed_copper", "arc/oxidize/exposed_copper_to_weathered_copper", "arc/oxidize/weathered_copper_to_oxidized_copper",
   "arc/oxidize/cut_copper_to_exposed_cut_copper", "arc/oxidize/exposed_cut_copper_to_weathered_cut_copper", "arc/oxidize/weathered_cut_copper_to_oxidized_cut_copper",
   "arc/oxidize/cut_copper_stairs_to_exposed_cut_copper_stairs", "arc/oxidize/exposed_cut_copper_stairs_to_weathered_cut_copper_stairs", "arc/oxidize/weathered_cut_copper_stairs_to_oxidized_cut_copper_stairs",
   "arc/oxidize/cut_copper_slab_to_exposed_cut_copper_slab", "arc/oxidize/exposed_cut_copper_slab_to_weathered_cut_copper_slab", "arc/oxidize/weathered_cut_copper_slab_to_oxidized_cut_copper_slab")}
""")

# ---------------------------------------------------------------- ore processing
page("utility/ore_processing/index.md", "Ore Processing", "bloodmagic:basiccuttingfluid", body=f"""
# Ore Processing

Get more out of your mining with the power of blood:

- The {P("alchemy_table/alchemy_table.md", "Alchemy Table")} doubles ores.
- The {P("utility/arc/index.md", "ARC")} gives **2.5 ingots** per Raw Ore, or **4.5** per ore block.

Steps:

- {P("utility/ore_processing/cutting_fluid.md", "Cutting Fluid")}
- {P("utility/ore_processing/metal_sand.md", "Metal Sand")}
- {P("utility/ore_processing/explosives.md", "Explosive Powder")}
- {P("utility/ore_processing/resonators.md", "Resonators")}
- {P("utility/ore_processing/corrupted_dust.md", "Corrupted Dust")}
- {P("utility/ore_processing/fuel_cell.md", "Fuel Cell")}
""")

page("utility/ore_processing/cutting_fluid.md", "Cutting Fluid", "bloodmagic:basiccuttingfluid",
     ["bloodmagic:basiccuttingfluid", "bloodmagic:intermediatecuttingfluid", "bloodmagic:advancedcuttingfluid"], f"""
# Cutting Fluid

**Cutting Fluid** is the second-to-last step of ore processing. In the ARC it makes **3 Ore Sand** per ore block, or **1.5** per Raw Ore on average.

- {I("basiccuttingfluid")}: a Bottle of Water works instead of the Water Sigil shown.
- {I("intermediatecuttingfluid")}: lasts 8 times as long and crafts 50% faster. Needs {I("tauoil")}.
- {I("advancedcuttingfluid")}: lasts 16 times as long, crafts twice as fast and doubles the chance of bonus outputs. Needs {P("dungeons/demonite.md", "Hellforged Sand")}.

{R("alchemytable/basic_cutting_fluid_sigil", "alchemytable/intermediate_cutting_fluid_sigil", "alchemytable/advance_cutting_fluid_sigil")}
""")

page("utility/ore_processing/metal_sand.md", "Metal Sand", "bloodmagic:ironsand",
     ["bloodmagic:ironsand", "bloodmagic:goldsand", "bloodmagic:coppersand", "bloodmagic:sand_netherite"], f"""
# Metal Sand

The Alchemy Table makes {I("ironsand")} and {I("goldsand")}:

{R("alchemytable/sand_iron", "alchemytable/sand_gold")}

With the ARC and Cutting Fluid, every ore gives **3 sand**:

{R("arc/dustsfrom_ore_iron")}

Smelt the sand into ingots:

{R("smelting/ingot_iron", "smelting/ingot_gold")}
""")

page("utility/ore_processing/explosives.md", "Explosive Powder", "bloodmagic:explosivepowder",
     ["bloodmagic:hellforged_explosive_cell", "bloodmagic:primitive_explosive_cell", "bloodmagic:sulfur",
      "bloodmagic:ironfragment", "bloodmagic:goldfragment", "bloodmagic:copperfragment", "bloodmagic:fragment_netherite_scrap"], f"""
# Explosive Powder

With {I("explosivepowder")} as its tool, the ARC turns:

- Ores into **4.5 Ore Fragments** on average,
- Raw Ores into **2.25** on average,
- Ingots into their sand,
- Netherrack into {I("sulfur")} and 50 mB of lava.

The {I("hellforged_explosive_cell")} lasts longer and crafts faster.

{R("alchemytable/explosive_powder", "alchemytable/hellforged_explosive_cell")}

{R("arc/fragmentsiron", "arc/fragmentsfrom_ore_iron", "arc/netherrack_to_sulfer")}
""")

page("utility/ore_processing/resonators.md", "Resonators", "bloodmagic:resonator",
     ["bloodmagic:resonator", "bloodmagic:primitive_crystalline_resonator", "bloodmagic:hellforged_resonator",
      "bloodmagic:irongravel", "bloodmagic:goldgravel", "bloodmagic:coppergravel", "bloodmagic:gravel_netherite_scrap"], f"""
# Resonators

The {I("resonator")} turns Ore Fragments into **Gravel**, and makes Tiny Corrupted Dust. Cutting Fluid then turns the gravel into sand.

- {I("primitive_crystalline_resonator")}: 4x durability.
- {I("hellforged_resonator")}: 16x durability, and doubles any bonus outputs.

{R("soulforge/resonator", "soulforge/primitive_resonator", "soulforge/hellforged_resonator")}

{R("arc/gravelsiron", "arc/dustsfrom_gravel_iron")}
""")

page("utility/ore_processing/corrupted_dust.md", "Corrupted Dust", "bloodmagic:corrupted_dust",
     ["bloodmagic:corrupted_dust", "bloodmagic:corrupted_tinydust"], f"""
# Corrupted Dust

{I("corrupted_tinydust")} combines into {I("corrupted_dust")}, which boosts the yield of other ores in the Alchemy Table.

{R("corrupted_dust")}

{R("alchemytable/corrupted_coal", "alchemytable/corrupted_iron", "alchemytable/corrupted_netherite")}
""")

page("utility/ore_processing/fuel_cell.md", "Fuel Cell", "bloodmagic:furnacecell_primitive", ["bloodmagic:furnacecell_primitive"], f"""
# Fuel Cell

As a furnace, the ARC takes only a {I("furnacecell_primitive")} or a {P("utility/lava_crystal.md", "Lava Crystal")} as fuel.

- The Primitive Fuel Cell lasts **128 uses**: more than the Block of Coal it is made from (60).
- It only loses durability when a craft finishes, so no fuel is wasted.

{R("primitive_furnace_cell")}
""")

# ---------------------------------------------------------------- incense
page("utility/incense_altar/index.md", "Incense Altar", "bloodmagic:incensealtar", ["bloodmagic:incensealtar"], f"""
# Incense Altar

The {I("incensealtar")} boosts your self-sacrifice at a Blood Altar. Stand near it and it calms your soul by the area's total **Tranquility**, for much more LP.

- {P("utility/incense_altar/setup.md", "Basic Setup")}
- {P("utility/incense_altar/bonus.md", "The Bonus")}
- {P("utility/incense_altar/paths.md", "Paths")}
- {P("utility/incense_altar/path_rules.md", "Path Rules")}
- {P("utility/incense_altar/tranquility.md", "Tranquility")}
- {P("utility/incense_altar/caps.md", "Bonus Caps")}

{scene("incense_altar")}

{R("incense_altar")}
""")

page("utility/incense_altar/setup.md", "Basic Setup", "bloodmagic:incensealtar", body=f"""
# Basic Setup

The Tier 1 setup is the altar itself.

- Place it anywhere. A 3x3 platform under it helps later.
- Stay within **5 blocks** of it.
- While it works, flames rise from its top and your {P("altar/sacrificial_knife.md", "Sacrificial Knife")} changes.
- Once the knife shines, hold and release **use** near a Blood Altar: you sacrifice **90%** of your health at once.
""")

page("utility/incense_altar/bonus.md", "The Bonus", "bloodmagic:divinationsigil", body=f"""
# The Bonus

The area's Tranquility also gives a bonus to the LP added to the Blood Altar.

- Look at the Incense Altar with a {P("alchemy_array/sigils/divination.md", "Divination")} or {P("alchemy_array/sigils/seer.md", "Seer's")} Sigil: the top number is the Tranquility, the bottom the bonus.
- A sacrifice gives the normal LP times **(1 + bonus / 100)**.
- The HUD shows in the top left by default.
""")

page("utility/incense_altar/paths.md", "Paths", "bloodmagic:woodbrickpath",
     ["bloodmagic:woodbrickpath", "bloodmagic:woodtilepath", "bloodmagic:stonebrickpath", "bloodmagic:stonetilepath",
      "bloodmagic:wornstonebrickpath", "bloodmagic:wornstonetilepath", "bloodmagic:obsidianbrickpath", "bloodmagic:obsidiantilepath"], f"""
# Paths

To raise Tranquility, lay paths out from the Incense Altar: three blocks wide, from the 3x3 of solid blocks, in all four directions.

Each type only works so far out:

- Wooden paths: 3 rings
- Stone paths: 5 rings
- Worn stone paths: 7 rings
- Obsidian paths: 9 rings

{scene("paths", 3)}

{R("path/path_wood", "path/path_woodtile", "path/path_stone", "path/path_stonetile", "path/path_wornstone", "path/path_wornstonetile", "path/path_obsidian", "path/path_obsidiantile")}
""")

page("utility/incense_altar/path_rules.md", "Path Rules", "bloodmagic:stonebrickpath", body=f"""
# Path Rules

Each new **ring** of path blocks follows these rules:

- All path blocks of a ring are at the same height.
- A ring may be at most **5 blocks** higher or lower than the one before.
- Blocks at the ring's height, and up to two blocks above it, count towards Tranquility.

Your setup can be as steep or as shallow as you like, within those rules. Different path types can be mixed.
""")

page("utility/incense_altar/tranquility.md", "Tranquility", "minecraft:oak_leaves", body=f"""
# Tranquility

Not just any cobble will do. The kinds of Tranquility are **Plants, Crops, Trees, Earthen, Water, Fire and Lava**.

The altar adds up each kind among the blocks in range, then adds together the **square roots** of each kind. So many different kinds beat a lot of one.

Blocks that count: Lava, Water (and most waterlogged blocks), Life Essence, Netherrack, Dirt, Farmland, Potatoes, Carrots, Wheat, Nether Wart, Beetroots, Leaves, Logs, Fire and Grass.
""")

page("utility/incense_altar/caps.md", "Bonus Caps", "bloodmagic:obsidianbrickpath", body=f"""
# Bonus Caps

The bonus is capped by the size of the setup, and so by the path type:

- No path: 20%
- Wooden path: 60%
- Stone path: 120%
- Worn stone path: 200%
- Obsidian path: 300%
""")

# ---------------------------------------------------------------- teleposer
page("utility/teleposer/index.md", "Teleposers", "bloodmagic:teleposer", ["bloodmagic:teleposer"], f"""
# Teleposers

The {I("teleposer")} gives redstone-controlled teleportation.

1. Make a {P("utility/teleposer/foci.md", "Teleposition Focus")} and bind it to the target Teleposer.
2. Put it in another Teleposer.
3. Power that Teleposer with redstone.

Everything above the two Teleposers (blocks, items, mobs, players) swaps places.

It costs **1 LP** per two blocks travelled, per block or entity, up to **1,000 LP** each and **10,000 LP** in total.

- {P("utility/teleposer/foci.md", "Foci")}
- {P("utility/teleposer/linking.md", "Linking and Power")}

{scene("teleposer")}

{R("teleposer")}
""")

page("utility/teleposer/foci.md", "Foci", "bloodmagic:teleposerfocus",
     ["bloodmagic:teleposerfocus", "bloodmagic:enhancedteleposerfocus", "bloodmagic:reinforcedteleposerfocus"], f"""
# Foci

- {I("teleposerfocus")}: swaps a 1x1x1 area above the Teleposers.
- {I("enhancedteleposerfocus")}: a 3x3x3 area centred above them.
- {I("reinforcedteleposerfocus")}: a 5x5x5 area centred above them.

{R("altar/teleposer_focus", "altar/enhanced_teleposer_focus", "enhanced_teleposer_focus")}
""")

page("utility/teleposer/linking.md", "Linking and Power", "minecraft:repeater", body=f"""
# Linking and Power

Teleposers can link:

- **One way**: power at the far end does nothing.
- **Two ways**: each holds a focus linked to the other, and power at either end sends you across.
- In a **chain**: A to B to C and back to A.

From elevators to underground labyrinths, go nuts!

Not working? A Teleposer must be **strongly** powered: redstone dust or a repeater pointing into it, or a lever or button on it. A Redstone Block beside it is not enough, so it won't misfire.
""")

# ---------------------------------------------------------------- small blocks
page("utility/lava_crystal.md", "Lava Crystal", "bloodmagic:lavacrystal", ["bloodmagic:lavacrystal"], f"""
# Lava Crystal

The {I("lavacrystal")} is a source of great heat that never cools.

- **Use** it on any block to set it alight, for **100 LP**.
- In a **furnace's** fuel slot it is endless fuel: **50 LP** burns 10 seconds, one item's worth.

{R("lava_crystal")}
""")

page("utility/bloodstone_bricks.md", "Bloodstone Bricks", "bloodmagic:largebloodstonebrick",
     ["bloodmagic:bloodstonebrick", "bloodmagic:largebloodstonebrick", "bloodmagic:weakbloodshard"], f"""
# Bloodstone Bricks

{I("largebloodstonebrick")}s and {I("bloodstonebrick")}s are decorative, and cap the pillars of a {P("altar/tier4.md", "Tier 4 altar")}.

They need {I("weakbloodshard")}s.

{scene("bloodstone", 4)}

{R("largebloodstonebrick", "bloodstonebrick")}
""")


# ================================================================ FOLLOW-UP: anointments, charges, filters, ARC
# (key, item, recipe base, title, effect, valid items, effect name, unit, level II text, level III text)
ANOINT = [
    ("melee", "melee_anointment", "melee_damage_anointment", "Honing Oil",
     "Adds **+3** melee damage.", "Tools, Swords", "Whetstone", "hits", "+6 damage", "+9 damage"),
    ("holy_water", "holy_water_anointment", "holy_water_anointment", "Holy Water",
     "Adds **+5** melee damage against undead mobs.", "Tools, Swords", "Holy Light", "hits", "+10", "+15"),
    ("looting", "looting_anointment", "looting_anointment", "Plunderer's Glint",
     "More drops from killed mobs. Stacks with Looting.", "Tools, Swords", "Plundering", "hits", "more drops", "even more drops"),
    ("fortune", "fortune_anointment", "fortune_anointment", "Fortuna Extract",
     "More yield from some harvested blocks. Stacks with Fortune.", "Tools, Swords, Charges", "Fortunate", "blocks", "more yield", "even more yield"),
    ("silk_touch", "silk_touch_anointment", "silk_touch_anointment", "Soft Coating",
     "Harvested blocks drop as with **Silk Touch**. Doesn't stack with the enchantment.", "Tools, Swords, Charges", "Soft Touch", "blocks", None, None),
    ("smelting", "smelting_anointment", "smelting_anointment", "Slow-burning Oil",
     "Harvested blocks are **smelted**.", "Tools, Swords, Charges", "Heated Tool", "blocks", None, None),
    ("voiding", "voiding_anointment", "voiding_anointment", "Void Essence",
     "Simple blocks (stone, dirt, netherrack) are **deleted** when mined.", "Tools, Swords, Charges", "Voiding", "blocks", None, None),
    ("hidden_knowledge", "hidden_knowledge_anointment", "hidden_knowledge_anointment", "Miner's Secrets",
     "Blocks that drop experience drop **+2** more. Used up only when extra experience drops.", "Tools, Swords", "Miner's Secrets", "experience-dropping blocks", "+4", "+6"),
    ("weapon_repair", "weapon_repair_anointment", "weapon_repair_anointment", "Repairing Salve",
     "Repairs the tool by **1** point when it is used.", "Tools, Swords", "Regular Maintenance", "blocks", "2 points per point of damage", "3 points per point of damage"),
    ("quick_draw", "quick_draw_anointment", "quick_draw_anointment", "Dexterity Alkahest",
     "Bows and crossbows draw **33%** faster.", "Bows, Crossbows", "Deft Hands", "shots", "50% faster", "67% faster"),
    ("bow_power", "bow_power_anointment", "bow_power_anointment", "Iron Tip",
     "Arrows deal **25%** more damage. Stacks with enchantments.", "Bows, Crossbows", "Heavy Shot", "shots", "+50%", "+75%"),
    ("bow_velocity", "bow_velocity_anointment", "bow_velocity_anointment", "Archer's Polish",
     "Arrows fly **50%** faster, and hit harder to match. Stacks with enchantments.", "Bows, Crossbows", "Sniping", "shots", "+100%", "+150%"),
]

page("alchemy_table/anointments/index.md", "Anointments", "bloodmagic:smelting_anointment", body=f"""
# Anointments

**Anointments** are potions for your tools, weapons and {P("demon_will/items/charges/index.md", "Charges")}.

- Hold the anointment in one hand and **use** it: it goes onto the item in your other hand, if it fits.
- Or use a **Smithing Table**, with the anointment as the template: handy for two-handed items.
- They aren't timed: they wear off a bit with each use of the item.
- Every flask is made in the {P("alchemy_table/alchemy_table.md", "Alchemy Table")}. **L** flasks last 4 times longer, **XL** 16 times.

- {P("alchemy_table/anointments/slate_vial.md", "Slate-infused Vial")}
""" + "\n".join(f"- {P(f'alchemy_table/anointments/{k}.md', t)}" for k, _, _, t, *_ in ANOINT) + "\n")

page("alchemy_table/anointments/slate_vial.md", "Slate-infused Vial", "bloodmagic:slate_vial", ["bloodmagic:slate_vial"], f"""
# Slate-infused Vial

The {I("slate_vial")} is a sturdy vial that holds otherwise uncontainable mixtures: every anointment starts with one.

{R("alchemytable/slate_vial")}
""")

for key, item, rbase, title, effect, valid, ench, unit, two, three in ANOINT:
    items = [f"bloodmagic:{item}{s}" for s in ("", "_l", "_xl", "_2", "_3") if f"bloodmagic:{item}{s}" in PORTED]
    body = f"""# {title}

{I(item)}: {effect}

- Works on: {valid}.
- Applies **{ench} I** for 256 {unit}; **L** 1,024; **XL** 4,096.
"""
    if two and f"bloodmagic:{item}_2" in PORTED:
        body += f"- Level II flask ({I(item + '_2')}): {two}. Level III ({I(item + '_3')}): {three}.\n"
    rids = [f"alchemytable/{rbase}{s}" for s in ("", "_l", "_xl", "_2", "_3")
            if os.path.isfile(os.path.join(RECIPES, "alchemytable", f"{rbase}{s}.json"))]
    body += f"\n{R(*rids)}\n"
    page(f"alchemy_table/anointments/{key}.md", title, f"bloodmagic:{item}", items, body)

# ---------------------------------------------------------------- charges
page("demon_will/items/charges/index.md", "Explosive Charges", "bloodmagic:shaped_charge", body=f"""
# Explosive Charges

Mining and foresting are fine for those who refuse to dream big. You have devised some devious little devices instead.

- Place a charge on a tree, rock or whatever else you wish to cease to be: it lights itself and goes off a few seconds later.
- Everything it clears drops as if mined with a diamond pickaxe; unbreakable blocks stay.
- Broken by hand, a charge drops itself.
- All are made in the {P("demon_will/will/soul_forge.md", "Hellfire Forge")}.

- {P("demon_will/items/charges/shaped.md", "Shaped Charges")}
- {P("demon_will/items/charges/deforester.md", "Deforester Charges")}
- {P("demon_will/items/charges/controlled.md", "Controlled Charges")}
- {P("demon_will/items/charges/fungal.md", "Fungal Charges")}
""")

page("demon_will/items/charges/shaped.md", "Shaped Charges", "bloodmagic:shaped_charge",
     ["bloodmagic:shaped_charge", "bloodmagic:aug_shaped_charge", "bloodmagic:shaped_charge_deep"], f"""
# Shaped Charges

Each clears a block of space facing the side it sits on. They even break Obsidian, with a most satisfying *KABOOM*.

- {I("shaped_charge")}: a 5x5x5 cube.
- {I("aug_shaped_charge")}: a 7x7x7 cube.
- {I("shaped_charge_deep")} (Tunnelling): a 5x5x20 tunnel. Good for mining.

{R("soulforge/shaped_charge", "soulforge/aug_shaped_charge", "soulforge/shaped_charge_deep")}
""")

page("demon_will/items/charges/deforester.md", "Deforester Charges", "bloodmagic:deforester_charge",
     ["bloodmagic:deforester_charge", "bloodmagic:deforester_charge_2"], f"""
# Deforester Charges

For felling trees. Place it on logs or leaves: it fells all but the mightiest trees and neatly strips the leaves.

- {I("deforester_charge")}: up to **128 logs** (two stacks). Even giant jungle trees fall in seconds.
- {I("deforester_charge_2")}: up to **512 logs**. Excellent for a clearing in a Dark Oak forest or Jungle.

{R("soulforge/deforester_charge", "soulforge/deforester_charge_2")}
""")

page("demon_will/items/charges/controlled.md", "Controlled Charges", "bloodmagic:veinmine_charge",
     ["bloodmagic:veinmine_charge", "bloodmagic:veinmine_charge_2"], f"""
# Controlled Charges

A Controlled Charge only breaks blocks **identical to the one it sits on**, seeking outwards from it (diagonals too).

- {I("veinmine_charge")}: up to **128 blocks**.
- {I("veinmine_charge_2")}: up to **512 blocks**.

{R("soulforge/vein_charge", "soulforge/vein_charge_2")}
""")

page("demon_will/items/charges/fungal.md", "Fungal Charges", "bloodmagic:fungal_charge",
     ["bloodmagic:fungal_charge", "bloodmagic:fungal_charge_2"], f"""
# Fungal Charges

For felling giant mushrooms, in the Overworld and the Nether: stems and caps alike.

- {I("fungal_charge")}: up to three stacks of blocks.
- {I("fungal_charge_2")}: up to eight stacks of mushroomy goodness. Why would you ever need this?

{R("soulforge/fungal_charge", "soulforge/fungal_charge_2")}
""")

# ---------------------------------------------------------------- filters
page("demon_will/routing/tag_filter.md", "Tag Item Filter", "bloodmagic:itemrouterfilteroredict", ["bloodmagic:itemrouterfilteroredict"], f"""
# Tag Item Filter

The {I("itemrouterfilteroredict")} picks up to **9 items** and matches by their **tags**.

- Like the {P("demon_will/routing/standard_filter.md", "Standard Item Filter")}, it has a quantity (blank means **all**) and allow/deny.
- For each item, match **one specific tag** or **any of its tags**.
- Example: send everything tagged `c:ores` to your furnace.

{R("alchemytable/tag_router_filter")}
""")

page("demon_will/routing/mod_filter.md", "Mod Item Filter", "bloodmagic:itemrouterfiltermoditems", ["bloodmagic:itemrouterfiltermoditems"], f"""
# Mod Item Filter

The {I("itemrouterfiltermoditems")} picks up to **9 items**; each matches **any item from the same mod**.

- Like the {P("demon_will/routing/standard_filter.md", "Standard Item Filter")}, it has a quantity (blank means **all**) and allow/deny.
- Handy for sorting all your Blood Magic items into their own super-special chest, to name an example at random.

{R("alchemytable/mod_router_filter")}
""")

# ---------------------------------------------------------------- ARC tools and ore chain
page("utility/arc/tools.md", "ARC Tools", "bloodmagic:basiccuttingfluid", body=f"""
# ARC Tools

The tool in the ARC's top slot decides what it does. Most wear out; Unbreaking and Mending help.

- **Cutting Fluids**: ore, raw ore and gravel into sand. {I("basiccuttingfluid")}, {I("intermediatecuttingfluid")}, {I("advancedcuttingfluid")}. See {P("utility/ore_processing/cutting_fluid.md", "Cutting Fluid")}.
- **Explosives**: ores and raw ores into fragments, ingots into sand, netherrack into sulfur. {I("explosivepowder")}, {I("hellforged_explosive_cell")}. See {P("utility/ore_processing/explosives.md", "Explosive Powder")}.
- **Resonators**: fragments into gravel. {I("resonator")}, {I("primitive_crystalline_resonator")}, {I("hellforged_resonator")}. See {P("utility/ore_processing/resonators.md", "Resonators")}.
- **Fuel**: {I("furnacecell_primitive")} or a {I("lavacrystal")} make it a furnace. See {P("utility/ore_processing/fuel_cell.md", "Fuel Cell")}.
- **Hydration**: {I("primitive_hydration_cell")}, with water. See {P("utility/hydration/index.md", "ARC Hydration")}.
- **Reversion**: {I("sanguinereverter")}. See {P("utility/arc/sanguine_reverter.md", "Sanguine Reverter")}.

{R("alchemytable/basic_cutting_fluid", "alchemytable/explosive_powder", "alchemytable/hellforged_explosive_cell", "soulforge/resonator", "primitive_furnace_cell", "primitive_hydration_cell", "soulforge/sanguine_reverter")}
""")

METALS = [("iron", "Iron", "ironfragment", "irongravel", "ironsand"),
          ("gold", "Gold", "goldfragment", "goldgravel", "goldsand"),
          ("copper", "Copper", "copperfragment", "coppergravel", "coppersand"),
          ("netherite_scrap", "Netherite Scrap", "fragment_netherite_scrap", "gravel_netherite_scrap", "sand_netherite"),
          ("hellforged", "Hellforged", "demonitefragment", "demonitegravel", "sand_hellforged")]

page("utility/arc/ore_chain.md", "The Ore Chain", "bloodmagic:ironfragment", body=f"""
# The Ore Chain

Each step uses a different {P("utility/arc/tools.md", "tool")}; each step multiplies your ore:

1. **Explosives**: ore or raw ore into **Fragments**.
2. **Resonator**: fragments into **Gravel** (and Tiny Corrupted Dust).
3. **Cutting Fluid**: gravel into **Sand**.
4. **Furnace**: smelt the sand into ingots.

Shortcuts: Cutting Fluid also turns ore or raw ore straight into sand, and explosives turn ingots into sand.

""" + "\n".join(f"- {P(f'utility/arc/chain_{k}.md', n)}" for k, n, *_ in METALS) + "\n")

for key, name, frag, grav, sand in METALS:
    rs = [f"arc/{p}" for p in (f"fragments{key}", f"fragmentsfrom_ore_{key}", f"gravels{key}", f"dustsfrom_gravel_{key}",
                               f"dustsfrom_raw_{key}", f"dustsfrom_ore_{key}", f"dustsfrom_ingot_{key}")
          if os.path.isfile(os.path.join(RECIPES, "arc", p + ".json"))]
    smelt = "smelting/ingot_" + key if key != "hellforged" else "smelting/ingot_hellforged"
    page(f"utility/arc/chain_{key}.md", f"{name} Chain", f"bloodmagic:{frag}", body=f"""
# {name} Chain

{I(frag)}, then {I(grav)}, then {I(sand)}.

{R(*rs, smelt)}
""")


# ================================================================ FOLLOW-UP 2: flasks, effects, tau, tomes
import glob as _glob

FLASKS = {}
for _f in sorted(_glob.glob(os.path.join(RECIPES, "flask", "*.json"))):
    FLASKS[os.path.basename(_f)[:-5]] = json.load(open(_f, encoding="utf-8"))

BM_EFFECTS = [
    ("flight", "Flight", "Creative-style flight. Higher levels fly faster."),
    ("gravity", "Gravity", "You fall faster and take more damage on landing. Jump height is unchanged."),
    ("heavy_heart", "Heavy Heart", "Drags you steadily downwards: flying and swimming get much harder."),
    ("grounded", "Grounded", "No jumping. Swimming is unaffected."),
    ("suspended", "Suspended", "No jumping, falling or gravity at all: you slide about as on an endless plane of ice."),
    ("passivity", "Passive", "The mob won't attack. Players are unaffected."),
    ("bounce", "Bounce", "Instead of taking fall damage you spring harmlessly off the ground. Whee! Crouch before impact to land normally."),
    ("obsidian_cloak", "Obsidian Cloak", "20% less damage from non-magical sources per level."),
    ("hard_cloak", "Hard Cloak", "+3 Armour Toughness per level."),
    ("spectral_sight", "Spectral Sight", "Nearby creatures glow: 24 blocks, 32 more per level."),
]
BM_NAMES = {f"bloodmagic:{k}": n for k, n, _ in BM_EFFECTS}


def eff_name(e):
    if e in BM_NAMES:
        return BM_NAMES[e]
    return e.split(":", 1)[1].replace("_", " ").title()


def eff_link(e):
    if e in BM_NAMES:
        return P(f"alchemy_table/flasks/effects/{e.split(':', 1)[1]}.md", BM_NAMES[e])
    return eff_name(e)


def ing(x):
    if isinstance(x, str) and x.startswith("#"):
        return f"`{x[1:]}`"
    if isinstance(x, str):
        return I(x)
    return f"`{json.dumps(x)}`"


def ings(d):
    return " + ".join(ing(x) for x in d.get("input", []))


def dur(ticks):
    s = int(round(ticks / 20))
    return f"{s // 60}:{s % 60:02d}"


def cost(d):
    return f"{d['syphon']:,} LP, orb tier {d['upgradeLevel']}"


BASE = {}
for d in FLASKS.values():
    if d["type"] == "bloodmagic:flask_potioneffect":
        BASE[d["effect"]] = d["baseDuration"]
    elif d["type"] == "bloodmagic:flask_potiontransform":
        for o in d["outputEffect"]:
            BASE.setdefault(o["effect"], o["baseDuration"])

ROMAN = {1: "I", 2: "II", 3: "III", 4: "IV"}


def flask_lines(effect):
    made, up = [], []
    for name, d in FLASKS.items():
        t = d["type"]
        if t == "bloodmagic:flask_potioneffect" and d["effect"] == effect:
            length = f"{dur(d['baseDuration'])}; " if d["baseDuration"] >= 20 else "instant; "
            made.append(f"- From an empty flask: {ings(d)} ({length}{cost(d)})")
        elif t == "bloodmagic:flask_potiontransform" and any(o["effect"] == effect for o in d["outputEffect"]):
            src = " and ".join(eff_link(e) for e in d["inputEffect"])
            made.append(f"- From a flask of {src}: {ings(d)} ({cost(d)})")
        elif t == "bloodmagic:flask_potionlength" and d["effect"] == effect:
            up.append((1, d["lengthDurMod"], f"- Lasts **{dur(BASE.get(effect, 3600) * d['lengthDurMod'])}**: {ings(d)} ({cost(d)})"))
        elif t == "bloodmagic:flask_potionpotency" and d["effect"] == effect:
            up.append((2, d["amplifier"], f"- **{eff_name(effect)} {ROMAN[d['amplifier'] + 1]}** ({dur(BASE.get(effect, 3600) * d['ampDurMod'])}): {ings(d)} ({cost(d)})"))
    return made, [u[2] for u in sorted(up)]


page("alchemy_table/flasks/index.md", "Alchemy Flasks", "bloodmagic:alchemy_flask", body=f"""
# Alchemy Flasks

Life Essence and some frankly ingenious sanguimancy turbocharge potion brewing: one flask holds far more than a bottle, and catalysts let several effects share it without cancelling out.

All flask brewing happens in the {P("alchemy_table/alchemy_table.md", "Alchemy Table")}: put the flask in with the other ingredients.

- {P("alchemy_table/flasks/flask.md", "The Alchemy Flask")}
- {P("alchemy_table/flasks/splash_lingering.md", "Splash and Lingering Flasks")}
- {P("alchemy_table/flasks/combining.md", "Several Effects")}
- {P("alchemy_table/flasks/catalysts.md", "Catalysts")}
- {P("alchemy_table/flasks/combinational.md", "Combinational Catalyst")}
- {P("alchemy_table/flasks/filling_cycling.md", "Filling and Cycling")}
- {P("alchemy_table/flasks/standard_catalysts.md", "Standard Catalysts")}
- {P("alchemy_table/flasks/effects/index.md", "Blood Magic Effects")}
- {P("alchemy_table/flasks/vanilla.md", "Vanilla Effects")}
""")

page("alchemy_table/flasks/flask.md", "The Alchemy Flask", "bloodmagic:alchemy_flask", ["bloodmagic:alchemy_flask"], f"""
# The Alchemy Flask

The {I("alchemy_flask")} is a sturdy flask, far more capacious than any measly bottle.

- It holds **8 drinks**, and a list of effects that each drink gives.
- Drinking takes a moment, like a potion.
- Used up? Wash it out with a Water Bucket for a fresh, empty flask.

{R("altar/alchemy_flask", "alchemy_flask")}
""")

page("alchemy_table/flasks/splash_lingering.md", "Splash and Lingering Flasks", "bloodmagic:alchemy_flask_throwable",
     ["bloodmagic:alchemy_flask_throwable", "bloodmagic:alchemy_flask_lingering"], f"""
# Splash and Lingering Flasks

Flasks have their own Splash and Lingering versions: throw them, and each throw uses a drink.

- {I("alchemy_flask_throwable")}: a flask with a Simple Catalyst and Gunpowder.
- {I("alchemy_flask_lingering")}: a flask with a Simple Catalyst and Dragon's Breath.

The flask keeps its effects. Put it in the Alchemy Table with:

{R("flask/flask_splash", "flask/flask_lingering")}
""")

page("alchemy_table/flasks/combining.md", "Several Effects", "bloodmagic:alchemy_flask", body=f"""
# Several Effects

To put several effects in one flask, brew a potion, then use that flask instead of an empty one for the next brew.

Example: a flask of {P("alchemy_table/flasks/effects/bounce.md", "Bounce")} brewed again into Night Vision gives an 8-drink flask of **Bounce and Night Vision** with every swig!

Catalysts and agents act on the **topmost** effect: the one added last. If it can't take them, they try the next one down.
""")

page("alchemy_table/flasks/catalysts.md", "Catalysts", "bloodmagic:simplecatalyst",
     ["bloodmagic:simplecatalyst", "bloodmagic:mundanepowercatalyst", "bloodmagic:mundanelengtheningcatalyst"], f"""
# Catalysts

- {I("simplecatalyst")}: the base of almost every alchemical potion, as Nether Wart is for normal ones. Stock up.
- {I("mundanepowercatalyst")}: raises the potency of the topmost effect and shortens it, like Glowstone.
- {I("mundanelengtheningcatalyst")}: makes the topmost effect last longer, like Redstone.

{R("alchemytable/simple_catalyst", "alchemytable/mundane_power", "alchemytable/mundane_lengthening")}
""")

page("alchemy_table/flasks/combinational.md", "Combinational Catalyst", "bloodmagic:combinationalcatalyst", ["bloodmagic:combinationalcatalyst"], f"""
# Combinational Catalyst

The {I("combinationalcatalyst")} takes two set effects and makes a third, related one from them.

Example: a flask with {P("alchemy_table/flasks/effects/suspended.md", "Suspended")} and Levitation becomes a flask of {P("alchemy_table/flasks/effects/flight.md", "Flight")}.

{R("alchemytable/combinational")}
""")

_fill = {d["input"][0].split(":")[1]: d for d in FLASKS.values() if d["type"] == "bloodmagic:flask_potionfill"}
_cyc = next(d for d in FLASKS.values() if d["type"] == "bloodmagic:flask_potioncycle")
page("alchemy_table/flasks/filling_cycling.md", "Filling and Cycling", "bloodmagic:weakfillingagent",
     ["bloodmagic:weakfillingagent", "bloodmagic:standardfillingagent", "bloodmagic:cyclingcatalyst"], f"""
# Filling and Cycling

**Filling Agents** refill a flask's drinks, but lose some effects:

- {I("weakfillingagent")}: keeps only the topmost effect ({cost(_fill['weakfillingagent'])}).
- {I("standardfillingagent")}: keeps up to {_fill['standardfillingagent']['max']} effects ({cost(_fill['standardfillingagent'])}).

The {I("cyclingcatalyst")} changes the order of the effects, so another catalyst or agent works on a different one ({cost(_cyc)}).

{R("alchemytable/weak_filling", "alchemytable/cycling_catalyst")}
""")

page("alchemy_table/flasks/standard_catalysts.md", "Standard Catalysts", "bloodmagic:strengthenedcatalyst",
     ["bloodmagic:strengthenedcatalyst", "bloodmagic:averagelengtheningcatalyst", "bloodmagic:averagepowercatalyst"], f"""
# Standard Catalysts

Glow Berries, Cobbled Deepslate and a sprinkling of {P("dungeons/demonite.md", "Hellforged Sand")} boost your flasks much further.

- {I("strengthenedcatalyst")}: a stronger base for stronger catalysts.
- {I("averagelengtheningcatalyst")}: takes the topmost effect from 3:00 to **21:20**. Times 8 drinks!
- {I("averagepowercatalyst")}: up to **level III**, at 0:45 a drink.

{R("alchemytable/strengthened_catalyst", "alchemytable/average_lengthening", "alchemytable/average_power")}
""")

page("alchemy_table/flasks/effects/index.md", "Blood Magic Effects", "bloodmagic:alchemy_flask", body=f"""
# Blood Magic Effects

Besides the well-known effects, sanguimancy has perfected some special ones:

""" + "\n".join(f"- {P(f'alchemy_table/flasks/effects/{k}.md', n)}: {t}" for k, n, t in BM_EFFECTS) + "\n")

for key, name, text in BM_EFFECTS:
    made, up = flask_lines(f"bloodmagic:{key}")
    body = f"# {name}\n\n{text}\n\nMade:\n\n" + "\n".join(made) + "\n"
    if up:
        body += "\nStronger or longer, with the flask:\n\n" + "\n".join(up) + "\n"
    page(f"alchemy_table/flasks/effects/{key}.md", name, "bloodmagic:alchemy_flask", body=body)

_vanilla = sorted({e for e in BASE if e.startswith("minecraft:")}, key=eff_name)
_vl = []
for e in _vanilla:
    made, up = flask_lines(e)
    _vl.append(f"**{eff_name(e)}**\n\n" + "\n".join(made))
page("alchemy_table/flasks/vanilla.md", "Vanilla Effects", "minecraft:potion", body=f"""
# Vanilla Effects

Flasks of the well-known effects. Most also take the Lengthening and Power {P("alchemy_table/flasks/catalysts.md", "Catalysts")}.

""" + "\n\n".join(_vl) + "\n")

# ---------------------------------------------------------------- tau
page("dungeons/tau.md", "Tau Fruit", "bloodmagic:weak_tau", ["bloodmagic:weak_tau", "bloodmagic:strong_tau", "bloodmagic:tauoil"], f"""
# Tau Fruit

{I("weak_tau")} is a crop of the Demon Realm, planted on farmland. Its life is a tad more complex than the humble potato's.

- It grows in light 9 or more, and bone meal does nothing.
- As it grows it **pricks** every creature within a block of it.
- A prick turns it into {I("strong_tau")} (Saturated Tau) **one time in five**. So grow it with a mob (a cow, say) standing on it.
- Strong Tau only grows when it pricks something.

Weak Tau makes {I("tauoil")}: it makes anointments last 4 times longer, and makes Intermediate Cutting Fluid.

*Tastes like a Blood Orange, except different.*

{R("alchemytable/tau_oil")}

In the {P("utility/arc/index.md", "ARC")}, Life Essence saturates Tau, and the Sanguine Reverter makes Strong Tau into Weak Blood Shards:

{R("arc/strengthen_tau", "arc/weakbloodshard_tau")}
""")

# ---------------------------------------------------------------- living tome and upgrades
page("alchemy_array/living/tome.md", "Upgrade Tomes", "bloodmagic:upgradetome", ["bloodmagic:upgradetome"], f"""
# Upgrade Tomes

An {I("upgradetome")} holds Living Armour upgrades and their experience. The {P("rituals/list/upgrade_remove.md", "Sound of the Cleansing Soul")} strips your armour's upgrades into tomes.

- **Use** it while wearing Living Armour: it teaches your chestplate **one level** of its upgrade, if there are points to spare.
- **Sneak + use**: it puts in **as much** as it can.
- What isn't used stays in the tome; with less than a level left, the tome is used up.

Focus training on what you want, or teach different chestplates different skills: one for mining, one for combat, one for exploring.
""")

page("alchemy_array/living/gilded.md", "Gilded", "minecraft:gold_ingot", body=f"""
# Gilded

A Living Armour upgrade.

- **Effect**: Piglins stay neutral, as if you wore Golden Armour.
- **Trained by**: handing a Piglin a **Gold Ingot** directly (dropping it on the ground doesn't count).
- **Maximum level**: 1
""")

page("alchemy_array/living/storm_trooper.md", "Storm Trooper", "minecraft:bow", body=f"""
# Storm Trooper

A Living Armour **downgrade**: it makes you wildly inaccurate with bows and crossbows.

Like all {P("alchemy_array/living/downgrades.md", "downgrades")}, its negative point cost leaves more room for upgrades.
""")


# ================================================================ FOLLOW-UP 3: arrays, enchant filter, tome, downgrades
def array_inputs(name):
    d = json.load(open(os.path.join(RECIPES, "array", name + ".json"), encoding="utf-8"))
    return f"base {ing(d['baseinput'])}, catalyst {ing(d['addedinput'])}"


page("alchemy_array/effect_arrays/index.md", "Effect Arrays", "minecraft:feather", body=f"""
# Effect Arrays

Not every array crafts: these keep working while their items stay in them, acting on whatever stands in the array. Draw them with {P("alchemy_array/arcane_ash.md", "Arcane Ashes")} and add the {P("alchemy_array/base_and_catalyst.md", "base and catalyst")}.

- {P("alchemy_array/effect_arrays/movement.md", "Movement Arrays")}
- {P("alchemy_array/effect_arrays/spike.md", "Spike Array")}
- {P("alchemy_array/effect_arrays/bounce.md", "Bounce Array")}
- {P("alchemy_array/effect_arrays/time.md", "Day and Night Arrays")}
""")

page("alchemy_array/effect_arrays/movement.md", "Movement Arrays", "minecraft:feather", body=f"""
# Movement Arrays

A pair of arrays that throw players, mobs and items. Both stop fall damage from the throw.

- **Speed Array** ({array_inputs("movement")}): throws things up and ahead, the way the array faces. Extra Redstone throws further; extra Glowstone, higher.
- **Updraft Array** ({array_inputs("updraft")}): throws things straight up. Extra Glowstone and Feathers throw higher.
""")

page("alchemy_array/effect_arrays/spike.md", "Spike Array", "minecraft:iron_ingot", body=f"""
# Spike Array

A simple array with one purpose: any living thing that steps in takes **a full heart** of damage. Good for mob traps, or for making your base a bit spikier.

- Inputs: {array_inputs("spike")}.
""")

page("alchemy_array/effect_arrays/bounce.md", "Bounce Array", "minecraft:slime_ball", body=f"""
# Bounce Array

Anything that falls onto it bounces back up instead of taking fall damage. Things that aren't alive bounce back a little slower. Sneak to land softly instead.

- Inputs: {array_inputs("bounce")}.
""")

page("alchemy_array/effect_arrays/time.md", "Day and Night Arrays", "minecraft:clock", body=f"""
# Day and Night Arrays

Arrays that control the time of day. They use up their items once they start turning the clock.

- **New Dawn** ({array_inputs("day")}): time moves on to the next sunrise.
- **True Twilight** ({array_inputs("night")}): time moves on to the next nightfall.
""")

page("demon_will/routing/enchant_filter.md", "Enchantments Item Filter", "bloodmagic:itemrouterfilterenchant", ["bloodmagic:itemrouterfilterenchant"], f"""
# Enchantments Item Filter

The {I("itemrouterfilterenchant")} sorts items by their **enchantments**. Quantity and allow/deny work as on the {P("demon_will/routing/standard_filter.md", "Standard Item Filter")}, plus two buttons:

- Match **every** enchantment of the item, **any** of them, or **one** particular enchantment.
- Match the **exact level** (Protection III) or **any level** (Protection).

An unenchanted item in the filter allows or denies **any** enchanted item. Any enchanted book works for the recipe.

{R("alchemytable/enchant_router_filter")}
""")

page("utility/experience_tome.md", "Tome of Peritia", "bloodmagic:experiencebook", ["bloodmagic:experiencebook"], f"""
# Tome of Peritia

The {I("experiencebook")} safely stores your **experience**.

- **Sneak + use**: store a level of XP (your progress in this level, or a whole level).
- **Use**: take back what your next level needs.
- Hold the button to store or take several levels.

{R("experience_tome")}
""")

DOWNGRADES = [("battle_hungry", "Battle Hungry", "Hunger when you haven't attacked anything lately; higher levels shorten the wait and worsen the hunger."),
              ("crippled_arm", "Crippled Arm", "No off-hand use: no torches, no shield."),
              ("dig_slowdown", "Leadened Pick", "Slower digging, up to 80% slower."),
              ("melee_decrease", "Dulled Blade", "Less melee damage, up to 80% less."),
              ("quenched", "Quenched", "No drinking potions."),
              ("slow_heal", "Diseased", "Weaker healing from every source, up to 80% weaker."),
              ("speed_decrease", "Limp Leg", "Much slower walking, up to 70% slower."),
              ("storm_trooper", "Storm Trooper", "Wildly inaccurate bows and crossbows."),
              ("swim_decrease", "Concrete Shoes", "Much slower swimming, up to 80% slower.")]


def down_key(k):
    return ing(json.load(open(os.path.join(RECIPES, "downgrade", k + ".json"), encoding="utf-8"))["input"])


page("alchemy_array/living/downgrades.md", "Downgrades", "bloodmagic:upgradescraps", ["bloodmagic:upgradescraps"], f"""
# Downgrades

The {P("rituals/list/downgrade.md", "Penance of the Leaden Soul")} puts downgrades on your worn Living Armour. They harshly limit you, but give you more Upgrade Points to spend.

- Put Upgrade Tomes or {I("upgradescraps")} (the points) and one **key item** per level (below) into its chest.
- Several key items give several downgrades at once.
- Points left over come back as Upgrade Scraps.

""" + "\n".join(f"- **{n}** (key: {down_key(k)}): {t}" for k, n, t in DOWNGRADES) + "\n")


# ---------------------------------------------------------------- write
def write_all():
    paths = {p[0] for p in PAGES}
    parents = {}
    for path, *_ in PAGES:
        if path == "index.md":
            continue
        d = posixpath.dirname(path)
        if posixpath.basename(path) == "index.md":
            d = posixpath.dirname(d)
        parents[path] = posixpath.join(d, "index.md") if d else "index.md"
    order = {}
    for i, (path, *_rest) in enumerate(PAGES):
        order[path] = i * 10
    import re
    for path, title, icon, items, body in PAGES:
        base = posixpath.dirname(path) or "."

        def rel(m):
            target = m.group(2)
            assert target in paths, (path, target)
            return f"[{m.group(1)}]({posixpath.relpath(target, base)})"
        body = re.sub(r"\[([^\]]+)\]\(@([^)]+)\)", rel, body)
        fm = ["---", "navigation:", f"  title: {title}"]
        if path in parents:
            fm.append(f"  parent: {parents[path]}")
        fm.append(f"  position: {order[path]}")
        if icon:
            fm.append(f"  icon: {icon}")
        if items:
            fm.append("item_ids:")
            fm += [f"  - {i}" for i in items]
        fm.append("---")
        full = os.path.join(OUT, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(fm) + "\n\n" + body + "\n")
    os.makedirs(os.path.join(OUT, "scenes"), exist_ok=True)
    for name, blocks in SCENES.items():
        with open(os.path.join(OUT, "scenes", name + ".json"), "w", encoding="utf-8", newline="\n") as f:
            json.dump({"blocks": blocks}, f)
    guide = {
        "title": "Blood Magic",
        "start": "index.md",
        "recipe_types": ["bloodmagic:altar", "bloodmagic:alchemytable", "bloodmagic:soulforge", "bloodmagic:array", "bloodmagic:arc",
                         "bloodmagic:flask_potionflasktransform"],
        "recipe_layouts": {
            # The only flask recipe with an item output; the flask going in isn't in its JSON, so it shows the
            # added ingredients, the table and the new flask.
            "bloodmagic:flask_potionflasktransform": {"machine": "bloodmagic:alchemytable",
                                                      "inputs": [f"input.{i}" for i in range(6)], "outputs": ["output"]},
            "bloodmagic:altar": {"machine": "bloodmagic:altar", "inputs": ["input"], "outputs": ["output"]},
            "bloodmagic:alchemytable": {"machine": "bloodmagic:alchemytable",
                                        "inputs": [f"input.{i}" for i in range(6)], "outputs": ["output"]},
            "bloodmagic:soulforge": {"machine": "bloodmagic:soulforge",
                                     "inputs": ["input0", "input1", "input2", "input3"], "outputs": ["output"]},
            "bloodmagic:array": {"machine": "bloodmagic:arcaneashes", "inputs": ["baseinput", "addedinput"], "outputs": ["output"]},
            "bloodmagic:arc": {"machine": "bloodmagic:alchemicalreactionchamber",
                               "inputs": ["input", "tool", "inputFluid"],
                               "outputs": ["output", "addedoutput.0.output", "addedoutput.1.output", "outputFluid"]},
        },
    }
    with open(os.path.join(OUT, "guide.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(guide, f, indent=1)
        f.write("\n")
    print(len(PAGES), "pages,", len(SCENES), "scenes")


write_all()
