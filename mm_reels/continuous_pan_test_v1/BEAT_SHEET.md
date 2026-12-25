# Continuous Pan Test V1 — Beat Sheet (10.0 s, Single Continuous Canvas)

Voice: `assets/audio/voiceover.wav` (10.00 s, aligned via `scripts/align_voice.py`).
Canvas: `walnut_desk_top.jpg` expanded as one seamless `3240x2400` continuous tabletop (ZERO room cuts).
Fonts: `Goutomi-Unicode.ttf` (Title / Bold), `Kalpana-Unicode.ttf` (Regular), `Anton` auto-fallback for Counter digits.

| # | Time (s) | Spoken | Title L1 / **L2** (colour) | Canvas Zone | What moves (beat) | Camera | SFX |
|---|---|---|---|---|---|---|---|
| Z1a | 0.00–2.16 | পড়তে বা কাজ করতে বসে | টেবিলে উল্টো করে | Zone 1 `(580, 1240)` | `P2_notebook_pen.png` slides onto desk | `breathe` + `look` -> `smooth_push` | `paper` |
| Z1b | 2.16–4.85 | ফোনটা কি এভাবেই টেবিলে উল্টো করে রাখো? | **ফোন রাখো?** (gold) | Zone 1 `(740, 1200)` | `P1_phone_facedown.png` drops, red ring draws + impact shake | `frame_shift` onto phone + `shake` | `whoosh`, `thud`, `click` |
| Z2 | 4.85–7.05 | ফোন সাইলেন্ট থাকলেও | ফোন সাইলেন্ট / **থাকলেও** (pink) | Zone 2 `(1620, 1240)` | Red arrow draws right; `P1b_phone_silent_screen.png` + `"সাইলেন্ট"` pill + crossed sound waves | `pan_right` (`cubic.inOut`) across same desk | `whoosh`, `pop`, `glitch` |
| Z3 | 6.95–10.00 | তোমার আইকিউ আর ফোকাস কিন্তু কমতে থাকে! | আইকিউ আর ফোকাস / **কমতে থাকে!** (pink) | Zone 3 `(2630, 1340)` | `P3_brain_3d.png`, `−20%` counter rolls, `P4b_battery_low.png` drops, `"ফোকাস কমে"` pill pops | `pan_to` (`cubic.inOut`) -> `shake` -> `pull_out` | `whoosh`, `pop`, `tick`, `error_buzz` |

- [x] Single continuous background (`R.canvas("walnut_desk_top.jpg", 3240, 2400)`), zero scene cuts.
- [x] Zero placeholder text.
- [x] Zero overlaps / zero camera-freeze (`reel.py --check --strict`).
