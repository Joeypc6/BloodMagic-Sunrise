//! A timing probe for the performance budget: off unless the file `Z:/AE2Converter-build/tmp/bm/probe-on`
//! exists when the mod loads. Each label's time and count add up, and every 4000 samples the totals (mean µs per
//! call) are appended to `probe.txt` beside it. A development aid only; it costs one atomic load when off.

use std::collections::BTreeMap;
use std::io::Write as _;
use std::sync::atomic::{AtomicU8, Ordering};
use std::sync::Mutex;
use std::time::Instant;

const DIR: &str = "Z:/AE2Converter-build/tmp/bm";

static STATE: AtomicU8 = AtomicU8::new(0); // 0 unknown, 1 off, 2 on
/// (label, phase) → (nanoseconds, calls), and the samples since the start.
type Totals = (u64, BTreeMap<(&'static str, &'static str), (u128, u64)>);
static TOTALS: Mutex<Totals> = Mutex::new((0, BTreeMap::new()));

pub fn on() -> bool {
    match STATE.load(Ordering::Relaxed) {
        1 => false,
        2 => true,
        _ => {
            let on = std::path::Path::new(&format!("{DIR}/probe-on")).exists();
            STATE.store(if on { 2 } else { 1 }, Ordering::Relaxed);
            on
        }
    }
}

/// Times `f` under `label` when the probe is on.
pub fn time<T>(label: &'static str, phase: &'static str, f: impl FnOnce() -> T) -> T {
    if !on() {
        return f();
    }
    let start = Instant::now();
    let out = f();
    add(label, phase, start.elapsed().as_nanos());
    out
}

pub fn add(label: &'static str, phase: &'static str, nanos: u128) {
    let mut guard = TOTALS.lock().unwrap_or_else(|e| e.into_inner());
    let e = guard.1.entry((label, phase)).or_insert((0, 0));
    e.0 += nanos;
    e.1 += 1;
    guard.0 += 1;
    if guard.0.is_multiple_of(4000) {
        let mut text = format!("== after {} samples\n", guard.0);
        for ((label, phase), (ns, n)) in &guard.1 {
            text += &format!("{label:50} {phase:10} {:9.2} us x {n}\n", *ns as f64 / 1000.0 / *n as f64);
        }
        if let Ok(mut f) = std::fs::OpenOptions::new().create(true).append(true).open(format!("{DIR}/probe.txt")) {
            let _ = f.write_all(text.as_bytes());
        }
        guard.1.clear();
    }
}
