"""Hearing Loss V3 (Bangla, 50.2 s) — Built with meanwhile-mayank-style-mobile-AST.

Fixes from V2 analysis:
  1. Clean AirPods & Ear cut-outs (no grey background/shadow blobs, no Gemini watermark).
  2. All pills, charts, circles, and props stay strictly inside 1080x1920 bounds (passes --check --strict).
  3. 1-hour brass clock uses real line() hands (hourH 30->60, minH 0->360) per SKILL.md §8.
  4. Distinct non-repeating backgrounds per scene + active motion in the 60-60 rule card scene.
  5. Pure Bengali on-screen text with Goutomi-Unicode / Kalpana-Unicode and exact align_voice.py beats.
"""
import os
import sys

SKILL_HINT = "/data/user/0/ai.antigem/files/home/projects/meanwhile-mayank-style-mobile-AST"


def _find_skill():
    here = os.path.dirname(os.path.abspath(__file__))
    cands, d = [os.environ.get("MM_SKILL"), SKILL_HINT], here
    for _ in range(6):
        cands.append(d)
        d = os.path.dirname(d)
    for c in cands:
        if c and os.path.exists(os.path.join(c, "scripts", "mm_engine.py")):
            return c
    sys.exit("Can't find the skill folder (with scripts/mm_engine.py).")


SKILL = _find_skill()
sys.path.insert(0, os.path.join(SKILL, "scripts"))
import mm_engine  # noqa: E402
from mm_engine import *  # noqa: E402,F401

use_bangla_fonts("Goutomi-Unicode.ttf", "Kalpana-Unicode.ttf")

END = 55.00
R = Reel(END)
tl = R.tl

SH = [("shadow", 0, 4, 4, "#000", 0.35)]
GLOW_G = [("glow", 8)]
GLOW_R = [("glow", 8)]
LIME_STOPS = [(0, "#B8F957"), (1, "#6BE126")]
PINK_STOPS = [(0, "#FE949F"), (1, "#FD6272")]
CYAN_STOPS = [(0, "#7AEFFF"), (1, "#2BC4E8")]

# ============================================================================
# SCENE 1 (0.00 - 5.86): Volume > 60% = Danger
# ============================================================================
S1 = R.scene("bg_grid_orange.jpg", name="s1_hook")
air1 = S1.prop("airpods.png", 120, 740, 420, contact=True, opacity=0)
ear1 = S1.prop("ear.png", 640, 680, 350, contact=True, opacity=0)
ring1 = S1.stroke(points=circle_points(830, 885, 195, -90), width=14, color="#E3243B", draw=0, filters=SH)

# 6-bar volume meter (strictly inside x=110..600, NO white threshold line)
bar_cols = ["#26D06C", "#26D06C", "#F6CE46", "#FA983A", "#FA6450", "#E3243B"]
bar_hs = [100, 175, 250, 325, 415, 510]
bars1 = []
for i, (col, bh) in enumerate(zip(bar_cols, bar_hs)):
    bx = 110 + i * 80
    by = 1740 - bh
    b = S1.shape("poly", [(bx, by), (bx + 58, by), (bx + 58, by + bh), (bx, by + bh)], col, filters=SH, opacity=0)
    b.allow_overlap = True
    bars1.append(b)
pill1 = S1.pill("ষাটের বেশি", 640, 1395, 330, size=44, stops=PINK_STOPS, color="#FFF8F8", opacity=0)
particles(S1, 0.1, 5.86, n=12, box=(80, 1300, 920, 450), rise=700, size=(16, 36), seed=11)

show(S1, 0.00, 5.86)
breathe(S1, 0.00, 5.86, s0=1.03, s1=1.13, pan_x=30, pan_y=-22)
tl.set(air1, 0.35, opacity=1)
drop(air1, 0.35, -4, 0.40)
tl.set(ear1, 0.60, opacity=1)
pop_in(ear1, 0.60, dur=0.40)
for idx, b in enumerate(bars1):
    t_b = 0.90 + idx * 0.25
    tl.fromTo(b, t_b, dict(sy=0.05, opacity=0), 0.28, "power3.out", sy=1.0, opacity=1.0)
pop_in(pill1, 2.00, dur=0.35)
draw(ring1, 3.20, 0.55, "power2.out")
smooth_push(S1, 3.40, 560, 960, s=1.05, dur=1.40)
tl.to(ear1, 4.70, 0.30, "power2.out", scale=1.06, yoyo=True, repeat=1)
title("ভলিউম ষাটের বেশি", "হলেই বিপদ !", "pink", 0.10, 1.15, 2.75)
title("কানের এক অংশ", "চিরতরে মরে", "pink", 2.85, 4.05, 5.75)

# ============================================================================
# SCENE 2 (5.86 - 11.81): How? Inside the Cochlea
# ============================================================================
S2 = R.scene("bg_teal_tunnel.jpg", name="s2_cochlea")
ear2 = S2.prop("ear.png", 120, 720, 330, contact=True, opacity=0)
coch2 = S2.prop("cochlea.png", 495, 660, 460, contact=True, opacity=0)
pill2 = S2.pill("ককলিয়া", 560, 1280, 350, size=48, stops=LIME_STOPS, color="#142A08", opacity=0)
particles(S2, 5.86, 11.81, n=12, box=(80, 1250, 920, 500), rise=720, size=(16, 36), seed=22)

show(S2, 5.86, 11.81)
whip_in(S2, 5.86, dur=0.32)
breathe(S2, 5.86, 11.81, s0=1.03, s1=1.13, pan_x=-30, pan_y=20)
tl.set(ear2, 6.20, opacity=1)
slide_in(ear2, 6.20, dx=-260, dur=0.45)
tl.set(coch2, 7.60, opacity=1)
pop_in(coch2, 7.60, dur=0.45)
pop_in(pill2, 9.10, dur=0.35)
smooth_push(S2, 9.40, 560, 960, s=1.05, dur=1.60)
tl.to(coch2, 10.60, 0.30, "power2.out", scale=1.06, yoyo=True, repeat=1)
title("কীভাবে ? উত্তর", "ককলিয়াতে !", "cyan", 6.25, 8.60, 11.65)

# ============================================================================
# SCENE 3 (11.81 - 21.02): Hair Cells -> Signal to Auditory Cortex
# ============================================================================
S3 = R.scene("bg_neural_glow.jpg", name="s3_signal")
coch3 = S3.prop("cochlea.png", 115, 650, 350, contact=True, opacity=0)
brain3 = S3.prop("brain.png", 505, 630, 470, contact=True, opacity=0)
cells3 = S3.prop("hair_cells_healthy.png", 0, 1480, 1080, contact=False, allow_clip=True, opacity=0)
pill3 = S3.pill("হেয়ার সেল", 120, 1290, 330, size=44, stops=LIME_STOPS, color="#142A08", opacity=0)
arrow3 = S3.stroke("M 430 1440 C 510 1320, 610 1190, 710 1050", width=16, color="#E3243B", draw=0, filters=SH)
head3 = S3.shape("poly", [(0, -24), (38, 0), (0, 24)], "#E3243B", transform=(718, 1040, -52), opacity=0, scale=0)
particles(S3, 11.81, 21.02, n=12, box=(80, 1250, 920, 500), rise=680, size=(16, 34), seed=33)

show(S3, 11.81, 21.02)
glide_in(S3, 11.81, dx=1080, dur=0.35)
breathe(S3, 11.81, 21.02, s0=1.03, s1=1.13, pan_x=30, pan_y=-20)
tl.set(coch3, 12.15, opacity=1)
pop_in(coch3, 12.15, dur=0.40)
tl.set(cells3, 12.60, opacity=1)
tl.fromTo(cells3, 12.60, dict(y=450, opacity=0), 0.50, "power3.out", y=0, opacity=1)
pop_in(pill3, 13.60, dur=0.35)
tl.to(cells3, 14.70, 0.30, "power2.out", scale=1.03, yoyo=True, repeat=1)
tl.set(brain3, 15.85, opacity=1)
pop_in(brain3, 15.85, dur=0.45)
draw(arrow3, 16.90, 0.75, "power2.out")
tl.to(head3, 17.60, 0.25, "back.out(3)", opacity=1, scale=1)
smooth_push(S3, 17.85, 550, 940, s=1.04, dur=1.60)
tl.to(brain3, 19.35, 0.35, "power2.out", scale=1.06, yoyo=True, repeat=1)
title("হাজার হাজার", "হেয়ার সেল !", "gold", 12.15, 13.50, 15.60, backdrop=True)
title("সিগন্যাল যায়", "অডিটরি কর্টেক্সে !", "violet", 15.85, 17.60, 20.85, backdrop=True)

# ============================================================================
# SCENE 4 (21.02 - 29.07): Loud Sound Breaks Hair Cells (Never Regrow)
# ============================================================================
S4 = R.scene("bg_wood_wave.jpg", name="s4_damage")
cells4_ok = S4.prop("hair_cells_healthy.png", 40, 840, 1000, contact=False, opacity=0)
cells4_bad = S4.prop("hair_cells_damaged.png", 40, 870, 1000, contact=False, opacity=0, allow_overlap=True)
wave4a = S4.stroke(points=circle_points(540, 1080, 180, -90), width=10, color="#E3243B", draw=0, filters=GLOW_R)
wave4b = S4.stroke(points=circle_points(540, 1080, 290, -90), width=8, color="#E3243B", draw=0, filters=GLOW_R)
x_a = S4.stroke("M 490 1540 L 590 1640", width=22, color="#E3243B", draw=0, filters=GLOW_R)
x_b = S4.stroke("M 590 1540 L 490 1640", width=22, color="#E3243B", draw=0, filters=GLOW_R)
particles(S4, 21.02, 29.07, n=12, box=(80, 1300, 920, 450), rise=700, size=(16, 36), seed=44)

show(S4, 21.02, 29.07)
whip_in(S4, 21.02, dur=0.32)
breathe(S4, 21.02, 29.07, s0=1.03, s1=1.13, pan_x=-30, pan_y=22)
tl.set(cells4_ok, 21.35, opacity=1)
pop_in(cells4_ok, 21.35, dur=0.45)
draw(wave4a, 22.40, 0.55, "power2.out")
draw(wave4b, 22.85, 0.55, "power2.out")
tl.to(cells4_ok, 24.00, 0.25, "power2.in", opacity=0)
tl.to(cells4_bad, 24.05, 0.30, "power2.out", opacity=1)
shake(S4, 24.10, 14, 0.30)
smooth_push(S4, 25.55, 540, 1120, s=1.06, dur=0.90)
draw(x_a, 27.10, 0.22)
draw(x_b, 27.28, 0.22)
title("জোরে শব্দের চাপে", "ভেঙে গেলে", "pink", 21.35, 23.85, 25.80)
title("আর কখনোই", "গজায় না !", "pink", 26.05, 27.10, 28.95)

# ============================================================================
# SCENE 5 (29.07 - 35.07): Hearing Ability Slowly Fades
# ============================================================================
S5 = R.scene("bg_faded_slate.jpg", name="s5_loss")
ear5 = S5.prop("ear.png", 110, 640, 335, contact=True, opacity=0)
cells5 = S5.prop("hair_cells_damaged.png", 485, 680, 490, contact=True, opacity=0)
bars5 = []
bar5_cols = ["#26D06C", "#26D06C", "#F6CE46", "#FA983A", "#E3243B"]
bar5_hs = [380, 310, 230, 145, 70]
for i, (col, bh) in enumerate(zip(bar5_cols, bar5_hs)):
    bx = 110 + i * 80
    by = 1720 - bh
    b = S5.shape("poly", [(bx, by), (bx + 58, by), (bx + 58, by + bh), (bx, by + bh)], col, filters=SH, opacity=0)
    b.allow_overlap = True
    bars5.append(b)
pill5 = S5.pill("শোনার ক্ষমতা", 540, 1480, 400, size=44, stops=PINK_STOPS, color="#FFF8F8", opacity=0)
particles(S5, 29.07, 35.07, n=12, box=(80, 1300, 920, 450), rise=680, size=(16, 36), seed=55)

show(S5, 29.07, 35.07)
glide_in(S5, 29.07, dx=1080, dur=0.35)
breathe(S5, 29.07, 35.07, s0=1.03, s1=1.13, pan_x=30, pan_y=-20)
tl.set(ear5, 29.40, opacity=1)
pop_in(ear5, 29.40, dur=0.40)
tl.set(cells5, 29.75, opacity=1)
pop_in(cells5, 29.75, dur=0.40)
for idx, b in enumerate(bars5):
    t_b = 30.60 + idx * 0.25
    tl.fromTo(b, t_b, dict(sy=0.05, opacity=0), 0.25, "power3.out", sy=1.0, opacity=1.0)
tl.to(ear5, 31.80, 1.40, "power1.inOut", gray=1.0, bright=0.72)
pop_in(pill5, 32.20, dur=0.35)
smooth_push(S5, 33.50, 540, 1080, s=1.05, dur=0.90)
title("শোনার ক্ষমতা", "ধীরে ধীরে কমে !", "pink", 29.40, 31.65, 34.90, backdrop=True)

# ============================================================================
# SCENE 6 (35.07 - 39.25): The Solution — 60-60 Rule (MUSIC SWITCH)
# ============================================================================
S6 = R.scene("bg_calm_sage.jpg", name="s6_rule")
card6 = source_card(S6, 130, 660, "নিরাপদ শোনার নিয়ম", "ষাট-ষাট নিয়ম", "ভলিউম ষাটের নিচে ও প্রতি ষাট মিনিটে বিরতি", 35.50)
pill6_a = S6.pill("কম ভলিউম", 130, 1140, 360, size=44, stops=LIME_STOPS, color="#142A08", opacity=0)
pill6_b = S6.pill("ষাট মিনিট", 590, 1140, 360, size=44, stops=LIME_STOPS, color="#142A08", opacity=0)
tick6 = S6.stroke("M 490 1400 L 540 1455 L 630 1340", width=26, color="#26D06C", draw=0, filters=GLOW_G)
particles(S6, 35.07, 39.25, n=12, box=(80, 1300, 920, 480), rise=720, size=(16, 36), seed=66)

show(S6, 35.07, 39.25)
glide_in(S6, 35.07, dx=1080, dur=0.35)
breathe(S6, 35.07, 39.25, s0=1.03, s1=1.12, pan_x=-24, pan_y=18)
pop_in(pill6_a, 36.80, dur=0.35)
pop_in(pill6_b, 37.50, dur=0.35)
draw(tick6, 38.10, 0.30)
smooth_push(S6, 38.30, 540, 1080, s=1.05, dur=0.80)
title("বাঁচার উপায় সহজ", "ষাট-ষাট নিয়ম !", "lime", 35.30, 37.10, 39.15, backdrop=True)

# ============================================================================
# SCENE 7 (39.25 - 45.11): Keep Volume < 60 & Take a Break Every 60 Min
# ============================================================================
S7 = R.scene("bg_warm_golden_studio.jpg", name="s7_clock_bars")
bars7 = []
bar7_hs = [100, 175, 250, 325]
for i, bh in enumerate(bar7_hs):
    bx = 120 + i * 82
    by = 1660 - bh
    b = S7.shape("poly", [(bx, by), (bx + 60, by), (bx + 60, by + bh), (bx, by + bh)], "#26D06C", filters=SH, opacity=0)
    b.allow_overlap = True
    bars7.append(b)
pill7_a = S7.pill("ষাট", 130, 1220, 260, size=46, stops=LIME_STOPS, color="#142A08", opacity=0)
tick7 = S7.stroke("M 230 1745 L 270 1790 L 340 1705", width=24, color="#26D06C", draw=0, filters=GLOW_G)

# 1-hour brass clock (12:00 -> 1:00 clockwise, centered at 230, 244 inside 460x481)
clock7 = S7.group(520, 740, 460, 460 * 944 / 903, shadow="pw", opacity=0)
clock7.prop("brass_clock_no_hands.png", 0, 0, 460, shadow=None)
hourH = clock7.line(230, 244, 230, 155, 10, "#1E1B16", pivot=(230, 244), rot=0)
minH = clock7.line(230, 244, 230, 110, 7, "#1E1B16", pivot=(230, 244), rot=0)
pill7_b = S7.pill("বিরতি দাও", 560, 1460, 380, size=44, stops=LIME_STOPS, color="#142A08", opacity=0)
particles(S7, 39.25, 45.11, n=12, box=(80, 1280, 920, 480), rise=680, size=(16, 36), seed=77)

show(S7, 39.25, 45.11)
whip_in(S7, 39.25, dur=0.32)
breathe(S7, 39.25, 45.11, s0=1.03, s1=1.12, pan_x=24, pan_y=-18)
for idx, b in enumerate(bars7):
    t_b = 39.55 + idx * 0.14
    tl.fromTo(b, t_b, dict(sy=0.05, opacity=0), 0.22, "power3.out", sy=1.0, opacity=1.0)
pop_in(pill7_a, 40.30, dur=0.30)
draw(tick7, 40.80, 0.30)

tl.set(clock7, 41.75, opacity=1)
pop_in(clock7, 41.75, dur=0.35)
tl.to(hourH, 42.20, 1.80, "power2.inOut", rot=30)
tl.to(minH, 42.20, 1.80, "power2.inOut", rot=360)
pop_in(pill7_b, 43.30, dur=0.35)
title("ভলিউম ষাটের নিচে", "রাখো !", "lime", 39.45, 40.50, 41.70, backdrop=True)
title("ষাট মিনিট পর", "বিরতি দাও !", "lime", 41.80, 43.10, 45.00, backdrop=True)

# ============================================================================
# SCENE 8 (45.11 - 49.55): গানও থাকুক, কানও থাকুক সারাজীবন
# ============================================================================
S8 = R.scene("bg_music_ear_cream.jpg", name="s8_lifelong")
air8 = S8.prop("airpods.png", 120, 760, 400, contact=True, opacity=0)
ear8 = S8.prop("ear.png", 610, 690, 350, contact=True, opacity=0)
pill8 = S8.pill("সুস্থ জীবন", 350, 1340, 380, size=46, stops=LIME_STOPS, color="#142A08", opacity=0)
tick8 = S8.stroke("M 475 1540 L 525 1595 L 615 1475", width=26, color="#26D06C", draw=0, filters=GLOW_G)
particles(S8, 45.11, 49.55, n=12, box=(80, 1280, 920, 480), rise=680, size=(16, 36), seed=88)

show(S8, 45.11, 49.55)
glide_in(S8, 45.11, dx=1080, dur=0.35)
breathe(S8, 45.11, 49.55, s0=1.03, s1=1.12, pan_x=-22, pan_y=16)
tl.set(air8, 45.55, opacity=1)
pop_in(air8, 45.55, dur=0.35)
tl.set(ear8, 46.95, opacity=1)
pop_in(ear8, 46.95, dur=0.35)
pop_in(pill8, 48.00, dur=0.30)
draw(tick8, 48.55, 0.30)
title("গান থাকুক কান থাকুক", "সারাজীবন !", "lime", 45.40, 48.20, 49.45, backdrop=True)

# ============================================================================
# SCENE 9 (49.55 - 55.00): Outro CTA — Like & Subscribe
# ============================================================================
S9 = R.scene("bg_outro_mint.jpg", name="s9_outro")
pill9_a = S9.pill("লাইক দিন", 130, 860, 360, size=48, stops=PINK_STOPS, color="#FFF8F8", opacity=0)
pill9_b = S9.pill("সাবস্ক্রাইব", 570, 860, 380, size=48, stops=PINK_STOPS, color="#FFF8F8", opacity=0)
pill9_c = S9.pill("পাশেই থাকুন", 320, 1140, 440, size=46, stops=LIME_STOPS, color="#142A08", opacity=0)
tick9 = S9.stroke("M 475 1380 L 525 1435 L 615 1315", width=28, color="#26D06C", draw=0, filters=GLOW_G)
particles(S9, 49.55, END, n=14, box=(80, 1280, 920, 480), rise=720, size=(16, 38), seed=99)

show(S9, 49.55, END)
whip_in(S9, 49.55, dur=0.32)
breathe(S9, 49.55, END, s0=1.03, s1=1.12, pan_x=20, pan_y=-16)
pop_in(pill9_a, 51.30, dur=0.35)
pop_in(pill9_b, 52.40, dur=0.35)
pop_in(pill9_c, 53.30, dur=0.35)
draw(tick9, 53.95, 0.30)
title("লাইক ও সাবস্ক্রাইব", "পাশেই থাকুন !", "pink", 49.85, 51.40, backdrop=True)

# ============================================================================
# SOUND: Voiceover + Tactile SFX + Suspense -> Calm Music Switch
# ============================================================================
VOICE = "assets/audio/voiceover.wav"
if os.path.exists(mm_engine.asset(VOICE)):
    R.voice(VOICE)

R.sfx("stamp", 0.35, 0.92)
R.sfx("pop", 0.60, 0.85)
R.sfx("tick", 1.15, 0.80)
R.sfx("tick", 1.65, 0.80)
R.sfx("pop", 2.10, 0.88)
R.sfx("click", 3.20, 0.85)

R.sfx("whoosh", 5.86, 0.95, 0.70)
R.sfx("pop", 7.60, 0.88)
R.sfx("pop", 9.10, 0.85)

R.sfx("whoosh", 11.81, 0.92, 0.70)
R.sfx("pop", 12.15, 0.85)
R.sfx("pop", 13.60, 0.85)
R.sfx("pop", 15.85, 0.88)
R.sfx("assets/audio/sfx_spark.wav", 17.20, 0.85, 0.90)
R.sfx("sparkle", 17.60, 0.90)

R.sfx("whoosh", 21.02, 0.95, 0.70)
R.sfx("assets/audio/sfx_impact.wav", 24.10, 1.00, 1.20)
R.sfx("assets/audio/sfx_snap.wav", 27.10, 0.92, 0.80)

R.sfx("whoosh", 29.07, 0.92, 0.70)
R.sfx("assets/audio/sfx_tinnitus.wav", 29.40, 0.50, 1.60)
R.sfx("tick", 30.85, 0.80)
R.sfx("pop", 32.20, 0.85)

R.sfx("whoosh", 35.07, 0.95, 0.70)
R.sfx("lock", 35.50, 0.88)
R.sfx("pop", 36.80, 0.85)
R.sfx("pop", 37.50, 0.85)
R.sfx("sparkle", 38.10, 0.92)

R.sfx("whoosh", 39.25, 0.92, 0.70)
R.sfx("pop", 40.30, 0.85)
R.sfx("sparkle", 40.80, 0.90)
R.sfx("assets/audio/sfx_clock.wav", 42.20, 0.92, 1.80)
R.sfx("pop", 43.30, 0.88)

R.sfx("whoosh", 45.11, 0.92, 0.70)
R.sfx("pop", 45.55, 0.85)
R.sfx("pop", 46.95, 0.85)
R.sfx("pop", 48.00, 0.88)
R.sfx("assets/audio/sfx_chime.wav", 48.55, 0.98, 1.60)

R.sfx("whoosh", 49.55, 0.92, 0.70)
R.sfx("pop", 51.30, 0.88)
R.sfx("pop", 52.40, 0.88)
R.sfx("pop", 53.30, 0.88)
R.sfx("sparkle", 53.95, 0.95)

R.music(dark="assets/audio/bgm_dark.wav", calm="assets/audio/bgm_calm.wav", switch=35.07, dark_vol=0.16, calm_vol=0.14, room_tone=0.012)

if __name__ == "__main__":
    R.run()
