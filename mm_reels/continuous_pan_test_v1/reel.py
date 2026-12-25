"""Continuous Pan Test V1 (10.0 s, 1080x1920 @ 30 fps) — Single Continuous Background Test.

Demonstrates:
  - One seamless 3240x2400 walnut tabletop (ZERO scene-to-scene background cuts)
  - Smooth MagnatesMedia-style camera panning (pan_right, pan_to, smooth_push, frame_shift, pull_out)
  - Continuous breathe() so the camera never freezes
  - Synced 10s Bangla voiceover + voice-aware SFX & music ducking + natural repeat SFX variation
  - Sequential object, −20% split-flap counter, and Bangla label pop-ins with zero placeholders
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
    for root in (os.getcwd(), os.path.dirname(here)):
        for dp, dn, fn in os.walk(root):
            if dp[len(root):].count(os.sep) > 3:
                dn[:] = []
            elif "mm_engine.py" in fn and os.path.basename(dp) == "scripts":
                cands.append(os.path.dirname(dp))
    for c in cands:
        if c and os.path.exists(os.path.join(c, "scripts", "mm_engine.py")):
            return c
    sys.exit("Can't find the skill folder (with scripts/mm_engine.py).")


SKILL = _find_skill()
sys.path.insert(0, os.path.join(SKILL, "scripts"))
import mm_engine  # noqa: E402
from mm_engine import *  # noqa: E402,F401

use_bangla_fonts("Goutomi-Unicode.ttf", "Kalpana-Unicode.ttf")

END = 10.0
R = Reel(END, name="continuous_pan_test_v1")
tl = R.tl
SH = [("shadow", 0, 4, 4, "#000", 0.35)]

# ===== Single Continuous Studio Canvas (3240 x 2400) — NO background swaps =====
S = R.canvas("walnut_desk_top.jpg", width=3240, height=2400)
particles(S, 0.15, END, n=18, box=(100, 1450, 3040, 650), rise=860, size=(18, 40), seed=11)

# --- Zone 1 (0.00 - 4.85): Hook around (580, 1240) ---
book1 = S.prop("P2_notebook_pen.png", 115, 960, 390, contact=True)
book1.depth = 1.1
phone1 = S.prop("P1_phone_facedown.png", 630, 950, 270, contact=True)
phone1.depth = 1.15
ring1 = S.stroke(points=circle_points(765, 1190, 205, -90), width=14, color="#E3243B", draw=0, filters=SH)
arrow12 = S.stroke("M 960 1180 C 1100 1090, 1250 1120, 1390 1155", width=14, color="#E3243B", draw=0, filters=SH, opacity=0)

# --- Zone 2 (4.85 - 7.05): Silent Phone around (1620, 1240) ---
phone2 = S.prop("P1b_phone_silent_screen.png", 1485, 810, 270, shadow="pw", opacity=0)
pill2 = S.pill("সাইলেন্ট", 1485, 1410, 270, size=42, stops=[(0, "#FE949F"), (1, "#E3243B")], color="#FFF8F8", opacity=0)
wave2a = S.stroke("M 1795 1010 Q 1835 1070 1795 1130", width=12, color="#FCEEDA", draw=0, filters=SH)
wave2b = S.stroke("M 1838 975 Q 1890 1070 1838 1165", width=12, color="#FCEEDA", draw=0, filters=SH)
slash2 = S.stroke("M 1780 1155 L 1890 985", width=16, color="#E3243B", draw=0, filters=SH)
arrow23 = S.stroke("M 1895 1200 C 2040 1140, 2140 1200, 2240 1230", width=14, color="#E3243B", draw=0, filters=SH, opacity=0)

# --- Zone 3 (6.95 - 10.00): IQ & Focus Drop around (2560, 1320) ---
brain3 = S.prop("P3_brain_3d.png", 2180, 1020, 325, shadow="soft", opacity=0)
pDrop = S.counter(2575, 1000, "−##", "%", opacity=0)
batLow3 = S.prop("P4b_battery_low.png", 2635, 1220, 250, contact=True, opacity=0)
pill3 = S.pill("ফোকাস কমে", 2205, 1430, 275, size=40, stops=[(0, "#FE949F"), (1, "#FD6272")], color="#FFF8F8", opacity=0)

# ===== Timeline =====
show(S, 0.00, END)
breathe(S, 0.00, END, s0=1.01, s1=1.05, pan_x=18, pan_y=-12)       # Continuous subtle camera life

# Zone 1
look(S, 0.00, 560, 1240, 1.06, 0.0)
slide_in(book1, 0.08, dx=-420, dy=180, dur=0.50, rot_from=-12)
smooth_push(S, 0.90, 420, 1200, s=1.14, dur=0.75)
drop(phone1, 2.16, -8, 0.42)
frame_shift(S, 2.20, 620, 1200, s=1.12, dur=0.60)
draw(ring1, 3.10, 0.45, "power2.out")
shake(S, 3.30, 8, 0.22)
title("টেবিলে উল্টো করে", "ফোন রাখো?", "gold", 0.15, 2.20, 4.82)

# Pan Right -> Zone 2
tl.set(arrow12, 4.85, opacity=1)
draw(arrow12, 4.85, 0.55, "cubic.inOut")
pan_right(S, 4.85, dx=1000, s=1.10, dur=0.75, ease="cubic.inOut")
pop_in(phone2, 5.20, dur=0.38)
pop_in(pill2, 5.75, dur=0.32)
draw(wave2a, 5.95, 0.20)
draw(wave2b, 6.05, 0.20)
draw(slash2, 6.25, 0.22)
title("ফোন সাইলেন্ট", "থাকলেও", "pink", 5.20, 5.95, 6.95)

# Pan Right + Down -> Zone 3
tl.set(arrow23, 6.95, opacity=1)
draw(arrow23, 6.95, 0.55, "cubic.inOut")
pan_to(S, 6.95, 2560, 1320, s=1.08, dur=0.75, ease="cubic.inOut")
pop_in(brain3, 7.35, dur=0.38)
pop_in(pDrop, 7.75, dur=0.35)
roll(pDrop, 20, 8.05, 0.70)
tl.set(batLow3, 8.30, opacity=1)
drop(batLow3, 8.30, 6, 0.36)
pop_in(pill3, 8.60, dur=0.30)
shake(S, 8.65, 9, 0.22)
pull_out(S, 8.95, 2550, 1310, s=1.02, dur=0.95)
title("আইকিউ আর ফোকাস", "কমতে থাকে!", "pink", 7.30, 8.25)

# ===== Audio: Real 10s Bangla Voiceover + Synced SFX + Music Bed =====
VOICE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "audio", "voiceover.wav")
if os.path.exists(VOICE):
    R.voice(VOICE, gain=1.15)

R.sfx("paper", 0.08, 0.38, 0.35)
R.sfx("whoosh", 2.16, 0.38, 0.45)
R.sfx("thud", 2.58, 0.34, 0.30)
R.sfx("click", 3.10, 0.28, 0.25)
R.sfx("whoosh", 4.85, 0.40, 0.65)
R.sfx("pop", 5.20, 0.30, 0.25)
R.sfx("pop", 5.75, 0.28, 0.25)
R.sfx("glitch", 6.25, 0.28, 0.24)
R.sfx("whoosh", 6.95, 0.40, 0.65)
R.sfx("pop", 7.35, 0.30, 0.25)
R.sfx("tick", 8.05, 0.24, 0.22)
R.sfx("thud", 8.66, 0.32, 0.28)
R.sfx("error_buzz", 8.68, 0.32, 0.32)

R.music(dark="suspense", switch=None, dark_vol=0.13, room_tone=0.012)

if __name__ == "__main__":
    R.run()
