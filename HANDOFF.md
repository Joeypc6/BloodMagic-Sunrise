# Blood Magic port: handoff (2026-11-26)

Write-up for a fresh session. Nothing has been committed, pushed, claimed or published. Do not commit in
`bloodmagic-fork/`.

## Task (from the coordinator)

Port Blood Magic (WayofTime, branch 1.20.1) to Sunrise as a native mod. This is milestone 1 only, matching Java
1:1: content, the Blood Altar (tiers, runes, crafting, LP storage, charging), the Sacrificial Dagger and
self-sacrifice, the Soul Network (works offline), blood orbs and binding, and the Divination, Water, Lava, Void and
Green Grove sigils. Required checks: `cargo sunrise-mod check` passes, unit tests for the altar maths and the soul
network, and clippy. Don't run the game. Keep the README's not-done list current.

## Licence (checked, passes)

`LICENSE.md` on the 1.20.1 branch is CC BY 4.0 for the whole repo. The README says the same ("Blood Magic:
Alchemical Wizardry by WayofTime is licensed under CC BY 4.0"), and `gradle.properties` has `mod_license=CC BY 4.0`.
I found no "All Rights Reserved" notes. The `mods.toml` credits are "MystChonky, StellaNera, VT-14, Wrincewind".

Attribution needed: credit WayofTime, link the licence, and say what changed. `NOTICE` and the `credits` field in
`sunrise-mod.toml` already do this. The credits field says "with art by MystChonky…", but those four are only known
to be credited contributors, not artists. Change it to "and contributors …". The port's own licence: the owner chose CC BY 4.0, as upstream (2026-11-26); `license = "CC-BY-4.0"` and
`license_url` are in `sunrise-mod.toml`.

## Where things are

- Port: `Z:\AE2 Converter\bloodmagic-fork\`
- Java source, read only: `Z:\AE2Converter-build\tmp\bloodmagic-java\src` (1.20.1, 646 .java). There is also
  `...\src-1.21.1`, a rewrite with different ids. Use it only as a reference for formats.
- SDK docs: `Z:\AE2Converter-build\sunrise`, `git show ba1f24e:docs/modding/src/...`. The API source is in
  `bloodmagic-fork\.sunrise\sdk\api\crates\` (generated host methods: `sunrise-mod-vocab\generated\mod_api_generated_host.rs`;
  hooks and parts: `mod_api_generated.rs`).
- My API lookup helper (scratchpad, may be gone):
  `C:\Users\joey_\AppData\Local\Temp\claude\1cab9b0de76626bf\55171b85-5b2a-49a4-95e4-af6eb0e300be\scratchpad\api.py`
  (`python -I api.py fn <name>` / `struct <Name>`). It's easy to rewrite: grep the crates above.
- Env helper, same scratchpad: `bm-env.sh`. It sources `Z:/AE2Converter-build/sunrise-env.sh`, sets
  `SUNRISE_MOD_CACHE='Z:/AE2Converter-build/sunrise-mod-cache'` and
  `CARGO_TARGET_DIR=/z/AE2Converter-build/rel-target/bloodmagic`, puts
  `Z:\AE2Converter-build\tools-f8a\mod-tool` on PATH, and defines
  `bm_lock() { until mkdir /z/AE2Converter-build/.cargo-lock; do sleep 15; done; echo "$$ $(date +%T) bloodmagic" > .../owner; "$@"; rc=$?; rm -rf .../.cargo-lock; return $rc; }`.
  Recreate it if it's gone. Always take the lock around cargo and sunrise-mod.

## Done

- Project made with `cargo sunrise-mod new bloodmagic-fork --template native --sunrise dev-2026-11-26-ba1f24e`.
  The pin is `sunrise = "ba1f24e4ad41246b558230aa665539dc768b1287"`. `sunrise-mod.toml` has been edited: id
  `bloodmagic`, version 3.3.8, authors `["Sunrise port: Joeypc6", "WayofTime"]`, credits, side both, no
  api/capabilities and no mixins pin (per docs/for-agents.md). `Cargo.toml` package is `mod-bloodmagic`. I removed
  the template's `.github/`, `page/` and `page.toml`.
- `tools/make_fork_content.py`: run it with `python -I` from outside the folder, optionally passing the Java
  checkout path. It writes 270 files into `assets/` and `data/`:
  - declarations for 22 blocks (altar, 19 runes, 2 bloodstone bricks), 17 items (5 orbs, dagger, 5 sigils, 5 slates,
    weak blood shard) and the `life_essence_fluid` fluid
  - blockstates, models (the altar OBJ, with `forge:obj` renamed to `neoforge:obj`) and the textures those models
    reach; item definitions (overrides become a `condition` on `bloodmagic:active` / `bloodmagic:incense`); the
    bucket as a `neoforge:fluid_container`; an atlas source for `textures/models`; `en_us` lang
  - loot tables, mineable/pickaxe tags, the `bloodmagic:sacrifice` damage type and its tags
  - 24 recipes converted to 26.3 format: 14 crafting and 10 altar. Forge tags become `c:`, the blood orb ingredient
    becomes `{"neoforge:ingredient_type":"bloodmagic:bloodorb","orb_tier":N}`, and recipes that name unported items
    are dropped.

  Manifest errors fixed along the way: `occludes` belongs inside `properties`; the fluid file takes only
  `sprite`, `tint`, `world` (`tick_delay`, `drop_off`, `slope_find_distance`, `source_conversion`, `bucket`),
  `temperature`, `density` and `viscosity`. There is no `flowing` and no `bucket_item`.
- Rust, in `src/` (all written, see the header docs in each file):
  - `tiers.rs`: AltarTier components for all six tiers, ComponentType, Rune/RUNE_BLOCKS, tier_of/upgrades_of/first_missing; tests.
  - `altar.rs`: BloodAltar field for field: read/write NBT under Java's keys, update, update_altar, start_cycle,
    check_tier/apply_tier (Java's f32/f64 casts), sacrificial_dagger_call, fill/drain, analog_signal. The world sits
    behind the `AltarWorld` trait. Many tests.
  - `network.rs`: SoulNetwork (add, syphon, syphon_and_damage, the hurt_hits float-loop quirk: 200 LP is 3 hits),
    16-ticket history, Networks (the BMWorldSavedData compound), the NETWORKS static, uuid helpers; tests.
  - `orbs.rs`: ORBS table, Binding in `minecraft:custom_data {binding:{id:[I;4 ints],name}}`, on_right_click (binds
    and raises the orb tier), use_orb, hurt_player, item_ticket; tests.
  - `sigils.rs`: Divination, Water/Lava (block-entity tanks, waterlog, place), Void, Green Grove (toggle, use_on
    bone meal, passive tick), tooltips.
  - `dagger.rs`: ItemSacrificialDagger.use.
  - `altar_block.rs`: AltarAt (implements AltarWorld), tick, the recipe cache (`recipes_of_type("bloodmagic:altar")`),
    component state sets, the structure scan, with_altar/read_altar/check_tier_at/find_and_fill_altar, right-click
    insert and take, comparator and output maps, and the in-memory running recipe per position (Java doesn't save it).
  - `lib.rs`: Hooks (register, ingredient, item_model_property, right_click_item, level_tick_post (networks
    loaded from and saved to the overworld `Holder::Level` attachment `bloodmagic:soul_networks`), server_stopped,
    tags_updated) and Parts (AltarPart block + block entity, RuneItem, OrbItem, DaggerItem, SigilItem), plus
    tick_on_fields/fields_of/write_fields (adapted from ironfurnaces util.rs).
  - `util.rs`: compound getters and setters, the CustomData component, item_key, block_id, relative/face_dir,
    Java-LCG next_int/next_float, roman; tests.
- `README.md` (layout, what's in milestone 1, not done, workarounds) and `NOTICE` are written.

## Milestone 1 report (2026-11-26): DONE

`cargo sunrise-mod check` passes, `cargo test` passes (38 of 38), `cargo clippy --all-targets -- -D warnings` is
clean, and `cargo sunrise-mod build` writes `target/sunrise-mod/bloodmagic.smod` (245 KB). Built through
`buildq/run.sh` on the shared ba1f24e target (`Z:\AE2Converter-build\mods-ba1f24e-target`): check under 1 min,
test 34 s, clippy 25 s, build 17 s. Scripts: `bm-batch.sh`/`bm-batch2.sh` in this session's scratchpad (easy to
rewrite from the commands above). Not run in game yet; nothing committed, pushed or published.

Fixes in this session:
- Tests: three expectations were wrong, the code was right. Java's `int * float` is a float product, so
  `10000 * 2.6f` rounds to 26000 (not 25999), `1000 * 2.6f` to 2600, and `10000 * 2.4038443f` gives 24038; the
  displacement test has no capacity runes, so its buffers hold 1000, not 1200. Checked with f32 arithmetic.
- Clippy: `allow(dead_code)` with reasons on Java API kept for later milestones (`fill_main_tank`,
  `request_pause_after_crafting`, `fill`, `drain`, `Component::key`, `first_missing`); a useless `.into()`;
  `isolate_lowest_one`; a collapsed `if let`; a struct-update initializer in a test.
- `credits` wording ("and contributors", not "with art by"); `license = "CC-BY-4.0"` and `license_url` (owner's choice).
- README: life essence's ids (block, bucket, flowing) and why; MISSING-APIS.md: the Blood Magic rows.

Check notes left as they are:
- "needed before release": `icon.png` and `page.toml` beside `sunrise-mod.toml` (for the first release, not M1).
- The check advises `..Default::default()` on the `ModContainer` and `ModBlockEntityFields` literals; every field is
  given, so clippy's `needless_update` would then fail `-D warnings`. Revisit if a later SDK adds fields.
  `AttachmentCodec` has no `Default`.

Fluid ids probe: with `bucket_item` and `world.flowing` in the fluid file, the 2026-11-23 mod tool says
`unknown field flowing`. The SDK in the pin supports them (sunrise #5181), so it's the tool's validator; switch to
Java's ids when a newer tool is used.

## Open problems / things to verify

- `ItemStack` must implement `PartialEq` and `Debug`, because `Altar`/`AltarRecipe` derive them and hold `Option<ItemStack>`.
  **Resolved 2026-11-26:** the SDK's `ItemStack` derives `Clone, Debug, PartialEq, Eq` (item_stack.rs:69).
- `level_tick_post`: does `Holder::Level` work with the host given there? `AttachmentKey::get_existing`/`set` take
  `&mut dyn Host`; passing `&mut dyn ServerHost` relies on trait upcasting.
  2026-11-26: `get_existing`/`set` are generic over `S: AttachmentStore + ?Sized`, so a `dyn ServerHost` works: backend.rs:278
  implements `AttachmentStore` for `dyn ServerHost` (resolved).
- `right_click_item` edits the held stack (binding) before `ItemPart::use_item`. `use_orb` re-reads the hand through
  `ItemPlace::PlayerHand`, so the first click should both bind and fill. Confirm this in game later.
- `InventoryTickEvent` has no player id, so Green Grove uses `host.players().acting_player()`. Check that it is set
  during inventory ticks.
- Altar comparator: `analog_output` reads a map that the tick fills, so it lags by a tick. `block_updated` is a
  no-op (no client sync or renderer).
- `credits` wording (see Licence).
- README claims to check: "24 recipes" (14 crafting + 10 altar, correct); "life essence's block id" (the generated
  flowing id is `bloodmagic:flowing_life_essence_fluid`, Java's was `life_essence_fluid_flowing`). Add that to the
  README's workarounds.

## Missing APIs (in MISSING-APIS.md since 2026-11-26)

1. (sunrise #979) No way to call `performBonemeal` without the `isBonemealSuccess` check. `LevelRef::bone_meal` is
   BoneMealItem.growCrop and posts event 1505. Green Grove's passive growth in Java calls performBonemeal directly.
2. (sunrise #980) No spawn-protection read (`MinecraftServer.isUnderSpawnProtection`), so `Level.mayInteract` checks only the world border.
3. (sunrise #4793, PR #4798) No server-wide or world SavedData for mods. `Holder::Level` is the level in place, so the networks go through the
   overworld's level attachment during the overworld tick.
4. (#5181 merged, the 2026-11-23 mod tool refuses it; block id: sunrise #6039) A mod fluid's flowing/bucket ids can
   be chosen since #5181, but the local tool rejects `world.flowing`/`bucket_item`; the block id (Java
   `life_essence_block`) is sunrise#6118 (merged, rollup 241 fdf9d341c1): run the generator with
   `BM_FLUID_BLOCK_ID=1` once the base is a Dev build that has it (writes `world.block`, drops the block rename,
   names the blockstate and lang key `life_essence_block`). Off on ba1f24e.
5. (not a gap) `TextStyle` is public as `mod_api::text::TextStyle` (the Elevator port uses it); only the root
   re-export is missing.
6. (sunrise #6038) There's no ChatUtil.sendNoSpam equivalent (deletable chat lines).

## Next steps

Milestone 1 is done (report above). Next is milestone 2, planned below.

## Milestone 2 progress (2026-11-26)

Step 1 done in code, not tested in game: Arcane Ashes and the alchemy array (`src/array.rs`, see its header).
Content: the `alchemyarray` block (no item, no collision, ENTITYBLOCK_ANIMATED), `arcaneashes` (20 uses), the four
reagents (water, lava, void, growth), the five sigil array recipes and their circle textures; the effect arrays and
the binding array are left out on purpose. The circle is drawn by `block_entity_submit` from the `texture` and the
counter the server sends on use (README, Workarounds).

Step 2 done in code, not tested in game: the Alchemy Table (`src/table.rs`, see its header). Content: the
`alchemytable` block (direction and invisible states, the OBJ model), its crafting recipe, the menu declaration
(8 slots, 12 data slots, output take-only), the GUI texture, a loot table for the visible half only, and 20 table
recipes (Arcane Ashes and the four reagents among them). Placing goes through the item's `use_on` (both halves);
either half going takes the other (`update_shape`, from states cached at server start since that hook gets only a
level). Hoppers and pipes reach the slots through `TableItems` (an `ITEMS` provider before the game's) with the
side settings. The screen is drawn with `MenuScreen` from the menu's data slots; side buttons are menu buttons
`slot * 6 + face`.

Results 2026-11-26: check, `cargo test` (55 of 55, 8 new), clippy and the `.smod` build pass.

To check in game first (each could not be tested offline): the table placing both halves and breaking as one; the
screen (texture coordinates, labels at Java's places, buttons drawn with `widget/button`); the side buttons and a
hopper following them; the orb and LP warnings; a reagent crafted end to end; the array's circle and a sigil
crafted on it; Arcane Ashes losing durability.

Step 3 done in code, not tested in game: the altar's renderer and client sync (`altar_block.rs`: `update_tag`,
`submit`; `AltarAt::block_updated` now syncs, and the tick sends a changed item as `renderItem`). Check, tests (55),
clippy and the `.smod` pass. To check in game: the blood level drawn in the basin (fluid_box with the life essence
sprite), the item turning above the altar, both following a craft and a right click.

Step 4 done in code, not tested in game: the altar's fluid capability (`altar_block.rs`, `AltarFluids`, a `FLUIDS`
provider before the game's; fills and drains are `merge_data` writes, rolled back with a simulated transfer).
Check, tests (55), clippy and the `.smod` pass. To check in game: a pipe or tank filling the altar's input buffer
(then the blood rises as the altar moves it in) and draining its output buffer.

Step 5 done in code, not tested in game: incense (`src/incense.rs`) and the Dagger of Sacrifice (`src/dagger.rs`).
Content: `incensealtar`, the eight path blocks (axe/pickaxe tags), `daggerofsacrifice` (altar recipe), the path and
incense altar recipes. The knife's `sacrifice` flag (custom data) drives its use (start using, Bow animation, 72000
ticks), its release (the held sacrifice) and its `bloodmagic:incense` model. Check, tests (61, 6 new), clippy and
the `.smod` pass. To check in game: the altar's incense rising with rings of path and plants; the knife's look
changing under incense; holding and letting go filling an altar; the Dagger of Sacrifice killing a cow into an
altar (1000 LP at 10 health). Possible gap to verify: the release of a use started on the server reaching
`release_using` (the hook notes say the client releases it when the button is up).

Next: the in-game pass (step 7) is due before more systems; the plan's step 6 is done.

## Milestone 3 progress (2026-11-26)

Step 1 done in code, not tested in game: the Seer's, Haste (`miningsigil`), Magnetism (`sigilofmagnetism`), Frost
(`icesigil`) and Air sigils with their five reagents, ten array recipes now (all sigils of the port), and the
Incense Altar reading on Divination/Seer's. `sigils.rs`: `toggleable`, `toggled_tick` (upkeep then the sigil's
update), `magnetism_update`, `frost_update`, `air_sigil`. Check, tests (61), clippy and the `.smod` pass. To check
in game: Haste's effect, Magnetism pulling drops, Frost over water, Air's fling and no fall damage.

Step 2 done in code, not tested in game: rituals (`src/ritual.rs`, see its header). Content: 7 ritual stones and the
master stone, 3 activation crystals, the Lava Crystal (item only), 5 inscription tools (durability 40), their
recipes, the `bloodmagic:ritual` damage type. Rituals: water, well_of_suffering, feathered_knife, jumping, all
without will. Check, tests (67, 6 new), clippy and the `.smod` pass. To check in game: build the Full Spring (four
water stones at the corners around the master) and start it with a bound weak crystal (500 LP); a cow in a Well of
Suffering filling an altar; redstone pausing a ritual; an inscription tool turning a blank stone.

Step 3 done in code, not tested in game: the Ritual Diviner, plain and dusk (`ritual.rs`, Diviner section): cycling
rituals (sorted by stone count, as RitualManager) and turns, building from the inventory every 4 ticks, the
tooltip with Shift. No hologram. Check, tests (69), clippy and the `.smod` pass. To check in game: a Full Spring
built by the diviner from 4 blank stones in the inventory, the dusk diviner building a Well of Suffering.

Step 4 done in code: 13 more rituals in
`ritual.rs` (zephyr, full_stomach, placer, felling, magnetism, regeneration, speed, green_grove, lava, harvest,
ellipsoid, sphere, animal_growth). Calls that were unverified before the build: `ItemEntityRef::with_stack`,
`host.item_entity`, `host.block_states().block_item`/`sound`, `level.block_property` (returns `Option<&str>`?),
`level.pop_resource`, `level.level_event`, `level.block_random_tick`. The tests were updated for the new ritual
order (sorted by stone count). Animal Growth added after (entity_nbt/merge_nbt for `Age`). The first build found 3
errors (fixed); the final batch (2026-11-26 18:42) passes check, `cargo test` (72), clippy and the `.smod` build.
None of the rituals is tested in game.

Step 5 done in code, not tested in game: demon will (`will.rs`: souls, gems, pickup into gems, the Soul Snare;
`forge.rs`: the Hellfire Forge and its menu). Its batch: check, tests (79), `.smod` pass.

Step 6 done in code: the will aura and the Demon Crucible (`aura.rs`; the chunk attachment `bloodmagic:will`). The
forge draws from the aura. Batch 25: check, tests (81), clippy, `.smod` pass.

Step 7 done in code: crystals (`crystal.rs`): the five clusters (block entity `bloodmagic:demoncrystal`, `age` and
`attached`, OBJ models, loot by age), the crystal items (the crucible burns them), the Demon Crystallizer and the
Demon Pylon; 9 Hellfire Forge recipes now kept (crystal blocks, crystallizer, pylon). Batch 26: check, tests (86),
`.smod` pass; clippy only flagged two unused constants (removed).

Step 8 done in code: the Teleposer (`teleposer.rs`; foci, Teleposition Sigil, menu, block swap with
`SKIP_BLOCK_ENTITY_SIDE_EFFECTS` so chests don't spill, blacklist tags) and the Blood Light (`bloodlight.rs`; the
block, the sigil with its cooldown, the thrown light spawned with `spawn_entity` + `set_no_gravity`, placing on
`projectile_impact`). Batch 29: check, tests (90), clippy and the `.smod` pass.

Step 9: a cluster's support is `block_face_sturdy` (isFaceSturdy, FULL) in placement and in `update_shape`, which
breaks the cluster when the block behind changes and no longer holds it; `covers_face` and the once-a-second
re-check are gone. In game: check that a cluster on a slab or a fence breaks when its support is swapped for one.

Step 10 done in code: the sentient sword, axe, pickaxe and shovel (`sentient.rs`): powers written to the stack in
Java's keys on attack, hit and use; `item_attribute_modifier` reads them; the hit's will drain (`will::consume`),
corrosive wither, steadfast absorption, will drops on `living_drops`, dig speed on `player_break_speed` (server). The
will-type item models (tools and gems) became `bloodmagic:type_<type>` condition chains. 108 recipes kept.
Batch 34: check, tests (93), clippy and the `.smod` pass.
In game: a sword with will in a gem hitting harder, its model's type, a kill filling the gem, the pickaxe's speed.

Step 11 done in code (the coordinator's API sweep): looting read from the weapon's `minecraft:enchantments` (one
more soul per level, 40% each, as Java); the tooltip counts the local player's will (`will::carried`, through
`PlayerRef::with_inventory`, both sides; `crystal::player_will` uses it too); the will-type models are one
`minecraft:range_dispatch` on `bloodmagic:type`, registered by `register_range_select_item_model_property`.
Not done: `schedule_block_tick` (sunrise#6215, for the Sigil of the Frost) isn't on the pinned SDK; the Teleposer's
scheduled tick stays dropped (sunrise#6125). In game: a looting sword's extra souls, the tooltip's pool, gem colours.

Step 12 (goal: Blood Magic feature-complete, set 2026-11-27 by the coordinator for the user): the Sentient Scythe
(`sentient.rs`: area strike on hit and on swing, `on_entity_swing`), the will gauge (`gauge.rs`: synced player
attachment `bloodmagic:aura_view`, client tick cache, GUI layer `bloodmagic:demon_will_aura`), the Ritual Tinkerer
(`ritual.rs`: three modes, Java's range limits, HashMap-ordered range list, will config `EnumWill<TYPE>` flags on
the master stone), demon will in the seven ported will rituals (Full Spring, Lava, Speed, Regeneration, Green Grove,
Animal Growth, Feathered Knife), and the four effects they give (`effects.rs`: Soul Fray, Soft Fall, Fire Fuse,
Sacrificial Lamb, ticked from `entity_tick_post`). Builds 36 to 38 failed on API names, a test and clippy (all
fixed); batch 39 passes check, tests (96), clippy and the `.smod`, with step 13 below. In game: the scythe's sweep, the gauge bars over a crucible's chunk, the Tinkerer's three modes and a
range change refused/accepted, a raw-will Full Spring filling a tank, a destructive Animal Growth lamb exploding.

To check in game (when the port is feature-complete): a crucible with a gem raising the chunk's will (the will
gauge shows it), a crystallizer making a cluster, a cluster growing and dropping
by age, a pylon pulling will, the Teleposer swapping a chest with its contents and a player, the Teleposition Sigil
across dimensions, the Blood Light's light level and the thrown light landing.

Step 13: the Sigil of Suppression (`spectral.rs`: the spectral block counts its two 100-tick stages in its block
entity, `bmTicks`, as no item hook can schedule a block tick; the liquid kept as `bmBlock`, its id and `level`).
Its reagent and array recipe are kept (113 recipes). Built in batch 39.

Step 14: the Sigil of Holding (`holding.rs`): `Items`/`currentSigil` under Java's keys, an `owned_slots` menu
(`bloodmagic:holding`, 5 slots, sigils only, the hand slot locked) filled in `player_container_open` and saved back
from `menu_removed`; three key mappings and sneak-scroll sent as payload `bloodmagic:holding`, applied in
`player_tick_post`; the inner sigil runs through `orbs::with_inner` (the hand and place lookups answer its copy).
Builds 40 to 43 fixed a custom model loader, a Flow return, a raw pointer and the menu key lookup (`MenuKey::id`).
In game: put sigils in, scroll through them, use a Water Sigil and a toggled Green Grove from inside it.

Step 15: Living Armour's core (`living.rs`, the upgrade table `living_data.rs` generated from the Java mod's
`living_armor/*.json`) and the binding array (`array.rs`, 300 ticks, visual bolts on Java's circle path), which
makes the four pieces (equipment asset `bloodmagic:living`). 120 recipes kept. Batch 46 passed check and tests (100);
clippy's dead constant fixed in batch 47. Batch 48 adds fire resistance, poison resistance and battle hungry (their
cooldowns in the chestplate's tag under Java's keys): check, tests (100), clippy and the `.smod` pass. Batches 49 and 50
add self sacrifice (the dagger and the Feathered Knife) and experienced (experience gained between ticks): both pass.
Batch 51 adds repair (`past_damage`, `repair_cooldown`; a random armour piece mended): passes.
Batch 52 adds sprint attack and melee damage training (`living_damage_post`), battle hungry's delay after a hit,
crippled arm and quenched (refused right clicks; the drinks by item id): passes. In game: craft a plate in the binding array, wear the set, heal, walk,
break blocks and take hits, and watch the tooltip's points and levels; the upgrades listed as not ported in the
README after.

Batch 53 drops grave digger, critical strike and arrow shot from the upgrade table: Java defines them but never
registers them (LivingArmorRegistrar.register), so they have no effect and their stats aren't kept there either.

Left of Living Armour: elytra and gilded (no elytra-flight or piglin-neutral hook seen), storm trooper (arrow
inaccuracy on a player's arrow joining the level), jump's bonuses, the tomes, the trainer, and the evolve and
downgrade rituals. The routing nodes are the biggest piece left: 50 Java files, about 6,400 lines (nodes, master
node, router, five filter kinds, their menus and the node renderer); plan them as their own milestone.

Step 16: item routing (`routing.rs`): the four node blocks with their arms (`on_place`, `update_shape` with
`block_face_sturdy`), links under Java's keys (`master`, `connections`, `prioritiesPeople`, `generalList`,
`inputList`, `outputList`), the Node Router, the master's transfer through the standard filter, and the node,
master and filter menus (the filter's ghost slots are an `owned_slots` menu, clicks taken in `menu_clicked`).
Batch 56 passes check, tests (101), clippy and the `.smod` on ba1f24e. Tests now run in their own target
(`Z:/AE2Converter-build/bm-test-target`): the shared one's vocab build pointed at another checkout. In game: link
an input node on a chest to a master and an output node on another chest, put a filter with an item in each
node's face slot, and watch the items move.

Base move: `Z:\AE2Converter-build\tmp\MOVE-TO-MAIN.md` (pin 8378c721) appeared 2026-11-27; the repin is the next
step (`repin-main6527.sh`, then `pack-main6527.sh` through the queue), then fixing what the #6527 split breaks.
Done 2026-11-27: repinned to 8378c721 (the old SDK kept in `.sunrise-old`); the only break was `LevelRef::clip`
(it takes a `CollisionContext` and returns a `ClipOutcome`), fixed in `sigils::pov_hit`. The pack passes with no
warnings and is copied to `Z:\AE2Converter-build\main-mods/bloodmagic.smod`. Check, test and clippy now go
through `Z:/AE2Converter-build/devtool-main.sh` (the ba1f24e batch scripts no longer apply). Not run in game on the
new base yet (`play-main6527.ps1` in the Terminal panel).
Repinned again 2026-11-28 to `0d6c8474` (main d11b3b9d8d + local commits; 8378c721 and 36b5ffe5 retired), the
pin `devtool-main.sh` and `repin-main6527.sh` now use. MOVE-TO-MAIN.md says mod block entity ticks were broken on
36b5ffe5 and 0d6c8474 carries the diagnostics; check it before trusting an in-game test of the altar or routing.
On the new base: check, tests (101; plain cargo with `CARGO_TARGET_DIR=Z:/AE2Converter-build/bm-main-test-target`)
and clippy pass (the script is the session's `bm-main-test.sh`: devtool-main check, then cargo test and clippy).

Done 2026-11-28 on pin 0d6c8474 (main d11b3b9d8d): `sigils::magnetism_update` calls `player_touch_item` and
`player_touch_orb` (sunrise#6305) as Java's playerTouch; the README's #6126 workaround line is gone.

sunrise#6215 (schedule_block_tick) is in pin cffe922e60 (main 70d397565a + local #6984 tick fix), repinned
2026-11-28: Frost's frosted ice now gets its first melt tick (`60 + next_int(61)`). The Teleposer needs nothing
(Java leaves pending ticks behind too). Still to do: spectral.rs could use real block ticks instead of `bmTicks`.
On this base `block_entity_part` also attaches the Part as the BlockPart of the type's blocks (parts/block_entities.rs),
so a separate `r.block_part(block, SamePart)` is refused at load ("attached to ... twice") and the game stops. The
ten such calls are gone; never add one for a Part that is already a block entity Part.

Next candidates (the goal's list): the rest of routing (the other filters, the amount box,
priorities, beams) and the rest of Living Armour; then the
shared-game test pass.

## Overnight 2026-11-28 (goal raised to 98%, tested, presentable; per-mod budget 0.1 ms/frame and /tick)

Pin 54595dff31 (main 8207f6d6aa, rollup 264 + #6984 tick fix; repinned 23:15 with `repin-main6527.sh`; the
#6898/#6939 recipe needed no edits here). Earlier tonight: cffe922e60. Batches, each built through the queue (`bm-main.sh` in the session
scratchpad: devtool check, cargo test/clippy on `bm-main-test-target`, pack) and load-tested offscreen, muted, on the
session's own profile `bmmain1` (`play-main6527.ps1` then `run-main6527.ps1`, Terminal panel):
- A: the demon dungeon's decorative blocks (stone, bricks, tiles, polished, eyes, metal, pillars, pillar caps with
  `PillarCapPart`, stairs/walls/slabs/gates on vanilla templates), Blood Magic's own and Forge's (`c:`) tags, and
  stonecutting/smelting/blasting recipes.
- B: the ore-processing materials (sands, fragments, gravels, dusts...), the catalysts and filling agents, the ARC tools
  (`max_damage`), and the Alchemical Reaction Chamber (`arc.rs`: tanks, recipes, furnace tools, bucket slots, screen).
- C: anointments (`anoint.rs`: 56 flasks with tinted liquid, holder tooltips on every tool/bow tag, all 13 effects
  through the global hooks).
- The W guide: `assets/bloodmagic/ae2guide/` (written by a helper from the Patchouli book; optional `guideme` dependency).
Recipes converted: 550 of 785 (was 130).
The 2026-11-28 silent exit-127 checks were the pause watchdog killing cargo-sunrise-mod (builds were paused for
the user's game), not a tool bug; `anoint_flasks.rs` stays split as a tidy file. Left: explosive charges, flasks/potions, Living Armour downgrades and tomes,
meteors, dungeon generation, the will-power anointment's effect, filters' composite/enchant kinds.

Pending API switch: sunrise#6158 (our #6038, main 1427a62e9c, rollup 269, after pin 54595dff31 = rollup 264):
client `chat_line_tagged(tag, line)` / `chat_remove_tagged(tag)` on ClientHost. ChatUtil.sendNoSpam's replacement: the
Divination/Seer readouts (sigils.rs, now plain server `tell`s) go to the client (a payload) and are written with one
tag per sigil, so a new readout replaces the last. Then drop the README's "plain tells" line.

## Milestone 2 plan (written 2026-11-26, session "Blood Magic")

Goal: everything milestone 1 has can be got in survival, and the altar looks and plays as in Java. Same rules as M1
(1:1 with the 1.20.1 Java, no mixins, `cargo sunrise-mod check` + tests + clippy, build by approval only).

1. **Arcane Ashes and alchemy arrays** (`ItemArcaneAshes`, `TileAlchemyArray`, `common/alchemyarray/*`): placing the
   array, adding the base and added items, `AlchemyArrayEffectCrafting` and `AlchemyArrayEffectBinding`, the
   `bloodmagic:array` recipes (reagent + blank slate gives the sigils). The array's circle renderers
   (`client/render/alchemyarray/*`) as a block-entity renderer. Unlocks survival recipes for the five M1 sigils.
2. **Alchemy Table** (`BlockAlchemyTable`, its tile, `ContainerAlchemyTable`, `ScreenAlchemyTable`, the
   `alchemytable` and filter-merge serializers): two-block structure, LP drawn from the bound orb, the menu and
   screen, the ~140 alchemy recipes whose items exist (reagents first).
3. **Altar renderer and client sync** (`RenderAltar`): the blood level and floating item, synced from the block
   entity; turns the comparator's one-tick lag into a non-issue.
4. **Altar fluid capability** (`VariableSizeFluidHandler`): pipes fill the input buffer and drain the output buffer.
5. **Incense and the Dagger of Sacrifice**: Incense Altar, tranquility blocks, the knife's held sacrifice; mob
   sacrifice with `sacrificialValues`.
6. Revisit the M1 workarounds when their APIs land: #979 (bone meal), #980 (spawn protection), #4793/#4798 (world
   saved data), the fluid ids (needs a mod-tool newer than 2026-11-23 for #5181).
7. First in-game test pass of M1 + M2 (the user starts the game and Agent Control; test-world rules apply).

## TOKEN PAUSE 2026-11-29

See Z:/AE2Converter-build/tmp/bm/PAUSE-STATE.md (done / next / blockers).
