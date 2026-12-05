//! The Sigil of Suppression (milestone 3): ItemSigilSuppression, BlockSpectral and TileSpectral.
//!
//! While on, the sigil turns every liquid block within 5.5 blocks of its holder (a ball about the player's position,
//! cast to whole numbers as Java's `(int)` does) into a spectral block that keeps the liquid, and keeps the ones
//! there from leaking. A spectral block is solid for 100 ticks, then leaking for 100, then gives its liquid back;
//! the sigil's touch turns a leaking one solid again. Its upkeep is 400 LP every 5 seconds.
//!
//! Scheduled ticks drive both decay stages. Refreshing a leaking block retains the pending tick as in Java.

use crate::util::*;
use mod_api::*;

pub const SPECTRAL: &str = "bloodmagic:spectral";
/// BlockSpectral.DECAY_RATE.
const DECAY: i32 = 100;

/// ItemSigilSuppression.onSigilUpdate.
pub fn suppress(host: &mut dyn ServerHost, p: PlayerRef) {
    let (Some(level), Some(at)) = (p.level(&*host), p.entity().position(&*host)) else { return };
    let centre = [at[0] as i32, at[1] as i32, at[2] as i32];
    let radius = 5;
    let limit = (radius as f32 + 0.5) * (radius as f32 + 0.5);
    for i in -radius..=radius {
        for j in -radius..=radius {
            for k in -radius..=radius {
                if (i * i + j * j + k * k) as f32 >= limit {
                    continue;
                }
                create_or_refresh(host, level, [centre[0] + i, centre[1] + j, centre[2] + k]);
            }
        }
    }
}

/// TileSpectral.createOrRefreshSpectralBlock.
fn create_or_refresh(host: &mut dyn ServerHost, level: LevelRef, pos: Pos) {
    let Some(state) = level.block_state(&*host, pos) else { return };
    if host.block_states().is_air(state).unwrap_or(true) {
        return;
    }
    let Some(id) = block_id(&*host, level, pos) else { return };
    if id == SPECTRAL {
        if state.property(&host.block_states(), "spectral") == Ok(Some("leaking"))
            && let Some(solid) = host.block_state_id("bloodmagic:spectral[spectral=solid]")
        {
            let _ = level.set_block(host, pos, solid, BlockUpdateFlags::from_bits_retain(0));
        }
        return;
    }
    // isFluidBlock: a LiquidBlock, the block of a fluid's own (not a waterlogged block).
    let states = host.block_states();
    let liquid = state.fluid_state(&states).is_some_and(|f| !f.is_empty() && host.fluid_states().legacy_block(f) == Some(state));
    if !liquid {
        return;
    }
    let Some(stored) = host.block_state_string(state) else { return };
    let Some(solid) = host.block_state_id("bloodmagic:spectral[spectral=solid]") else { return };
    if !matches!(level.set_block(host, pos, solid, BlockUpdateFlags::from_bits_retain(3)), Ok(true)) {
        return;
    }
    if let Some(entity) = host.block_entity(level, pos) {
        let mut tag = Compound::new();
        set_s(&mut tag, "bmBlock", &stored);
        if !schedule(host, level, pos, DECAY) {
            set_i(&mut tag, "bmTicks", 0);
        }
        let _ = entity.merge_data(host, tag);
    }
}

fn schedule(host: &mut dyn ServerHost, level: LevelRef, pos: Pos, delay: i32) -> bool {
    host.block_key(SPECTRAL).is_some_and(|block| {
        level.schedule_block_tick(host, pos, block, delay, TickPriority::Normal) == Ok(true)
    })
}

pub fn has_legacy_timer(nbt: &Compound) -> bool {
    nbt.contains_key(&java("bmTicks"))
}

/// A spectral block loaded from a save with the old timer needs its first queued tick.
pub fn migrate_timer(host: &mut dyn ServerHost, level: LevelRef, pos: Pos, fields: &mut item::containers::ModBlockEntityFields) {
    let remaining = DECAY - get_i(&fields.nbt, "bmTicks").clamp(0, DECAY - 1);
    if schedule(host, level, pos, remaining) {
        fields.nbt.remove(&java("bmTicks"));
    }
}

pub fn scheduled_tick(level: &mut dyn LevelWriteHost, block: BlockKey, pos: Pos, state: BlockState) {
    let Some(leaking) = level.block_state_id("bloodmagic:spectral[spectral=leaking]") else { return };
    if state != leaking {
        if level.set_block(pos, leaking, BlockUpdateFlags::from_bits_retain(3)) {
            level.schedule_block_tick(pos, block, DECAY);
        }
        return;
    }

    let Some(data) = level.block_entity(pos).and_then(|entity| level.block_entity_data(entity)) else { return };
    let saved = get_s(&data, "bmBlock");
    // Also accept the experimental block name written by the interim candidate.
    let stored = saved.strip_prefix("bloodmagic:life_essence_block")
        .filter(|suffix| suffix.is_empty() || suffix.starts_with('['))
        .map(|suffix| format!("bloodmagic:life_essence_fluid{suffix}"))
        .unwrap_or(saved);
    if let Some(back) = level.block_state_id(&stored) {
        level.set_block(pos, back, BlockUpdateFlags::from_bits_retain(3));
    }
}
