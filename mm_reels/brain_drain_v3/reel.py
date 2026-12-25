"""Brain Drain V3 (46 s, Bangla) — Retention, Pacing & Audio Mix Upgrade.

Pure Python engine (mm_engine.py + mm_audio.py), 9:16 1080x1920 @ 30 fps.
Fonts: Goutomi-Unicode (Title / Bold), Kalpana-Unicode (Regular).
Audio: assets/audio/voiceover.wav (45.28 s) + suspense -> uplift music switch at 36.61 s + 44 SFX cues.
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

# Custom Bangla fonts: Goutomi (Title / Bold) + Kalpana (Regular)
mm_engine.FONT_TITLE = os.path.join(SKILL, "assets", "fonts", "Goutomi-Unicode.ttf")
mm_engine.FONT_SERIF = os.path.join(SKILL, "assets", "fonts", "Kalpana-Unicode.ttf")
mm_engine.FONT_SERIF_BOLD = os.path.join(SKILL, "assets", "fonts", "Goutomi-Unicode.ttf")

END = 46.0
R = Reel(END, name="brain_drain_v3")
tl = R.tl

SH = [("shadow", 0, 4, 4, "#000", 0.35)]
GLOW_G = [("glow", 9)]
GLOW_C = [("glow", 7)]
TICK = "M 20 110 L 80 168 L 200 30"
CROSS1 = "M 20 20 L 80 80"
CROSS2 = "M 80 20 L 20 80"

# =========================================================================
# S1 (0.00 - 5.42): Hook — walnut_desk_top.jpg
# "পড়তে বা কাজ করতে বসে ফোনটা কি এভাবেই টেবিলে উল্টো করে রাখো?"
# =========================================================================
S1 = R.scene("walnut_desk_top.jpg")
book1 = S1.prop("P2_notebook_pen.png", 100, 820, 440, contact=True)
phone1 = S1.prop("P1_phone_facedown.png", 675, 790, 270, contact=True)
ring1 = S1.stroke(points=circle_points(810, 1065, 220, -90), width=14, color="#E3243B", draw=0, filters=SH)
particles(S1, 0.15, 5.40, n=12, box=(80, 1500, 920, 380), rise=840, size=(18, 42), seed=1)

show(S1, 0.00, 5.42)
tl.fromTo(book1, 0.08, dict(x=-650, y=500, rot=-18, opacity=0), 0.52, "power3.out", x=0, y=0, rot=0, opacity=1)
drift(S1, 0.00, 0.90, 540, 1080, 1.00, 1.10)
look(S1, 0.90, 360, 1070, 1.20, 0.85, "power2.out")
tl.fromTo(phone1, 2.15, dict(x=560, rot=18, opacity=0), 0.45, "power3.out", x=0, rot=0, opacity=1)
look(S1, 2.35, 760, 1075, 1.28, 0.95, "power2.inOut")
draw(ring1, 3.05, 0.50, "power2.out")
shake(S1, 3.25, 8, 0.22)
look(S1, 3.85, 730, 1075, 1.34, 1.15, "none")
whip_out(S1, 5.14)

title("টেবিলে উল্টো করে", "ফোন রাখো?", "gold", 0.10, 2.20, 5.10)

# =========================================================================
# S2 (5.14 - 8.10): Poke 1 — office_desk_blur.jpg
# "ফোন সাইলেন্ট থাকলেও"
# =========================================================================
S2 = R.scene("office_desk_blur.jpg")
phone2 = S2.prop("P1b_phone_silent_screen.png", 365, 720, 350, shadow="pw")
pill2 = S2.pill("সাইলেন্ট", 405, 1410, 270, size=44, stops=[(0, "#FF9CA6"), (1, "#E3243B")], color="#FFF8F8")
wave2a = S2.stroke("M 755 960 Q 795 1030 755 1100", width=12, color="#FCEEDA", draw=0, filters=SH)
wave2b = S2.stroke("M 800 925 Q 855 1030 800 1135", width=12, color="#FCEEDA", draw=0, filters=SH)
slash2 = S2.stroke("M 740 1125 L 855 935", width=16, color="#E3243B", draw=0, filters=SH)

show(S2, 5.14, 8.10)
whip_in(S2, 5.14)
drop(phone2, 5.40, -6, 0.40)
tl.fromTo(pill2, 6.10, dict(scale=0, opacity=0), 0.26, "back.out(2.5)", scale=1, opacity=1)
draw(wave2a, 6.45, 0.22); draw(wave2b, 6.55, 0.22)
draw(slash2, 6.82, 0.24)
tl.fromTo(phone2, 7.05, dict(rot=0), 0.12, "power2.inOut", rot=-3, yoyo=True, repeat=3)
drift(S2, 5.30, 7.82, 540, 1060, 1.00, 1.24)
tilt_out(S2, 7.82, 1920)

title("ফোন সাইলেন্ট", "থাকলেও", "pink", 5.40, 6.15, 7.80)

# =========================================================================
# S3 (7.82 - 11.20): Poke 2 — mustard_paper.jpg
# "তোমার আইকিউ আর ফোকাস কিন্তু কমতে থাকে!"
# =========================================================================
S3 = R.scene("mustard_paper.jpg", ruled=True)
brain3 = S3.prop("P3_brain_3d.png", 100, 790, 400, shadow="soft")
batFull3 = S3.prop("P4_battery_full.png", 615, 770, 340, contact=True)
batLow3 = S3.prop("P4b_battery_low.png", 615, 770, 340, contact=True, opacity=0)
glowRed3 = S3.blob(545, 740, 460, 520, [(0, "rgba(253,98,114,.65)"), (1, "rgba(253,98,114,0)")], opacity=0)
dropLine3 = S3.stroke("M 555 830 L 555 1105", width=16, color="#E3243B", draw=0, filters=SH)
dropHead3 = S3.shape("poly", [(26, 0), (-16, -22), (-16, 22)], "#E3243B", transform=(555, 1110, 90), filters=SH, opacity=0)

show(S3, 7.82, 11.20)
tilt_in(S3, 7.82, -1920)
tl.fromTo(brain3, 8.02, dict(x=-500, rot=-12, opacity=0), 0.45, "power3.out", x=0, rot=0, opacity=1)
drop(batFull3, 8.15, 6, 0.38)
draw(dropLine3, 8.75, 0.35)
tl.fromTo(dropHead3, 9.08, dict(opacity=0, scale=0.2), 0.16, "back.out(3)", opacity=1, scale=1)
tl.set(batFull3, 9.30, opacity=0)
tl.set(batLow3, 9.30, opacity=1)
tl.to(glowRed3, 9.30, 0.35, "power2.out", opacity=0.95)
tl.to(brain3, 9.35, 0.40, "power2.out", gray=0.50, bright=0.72)
shake(S3, 9.30, 12, 0.24)
look(S3, 8.35, 650, 1030, 1.24, 1.45, "power2.inOut")
tl.fromTo(batLow3, 9.95, dict(scale=1, rot=0), 0.28, "power2.out", scale=1.10, rot=-5, yoyo=True, repeat=1)
whip_out(S3, 10.92)

title("আইকিউ আর ফোকাস", "কমতে থাকে!", "pink", 8.02, 9.30, 10.88)

# =========================================================================
# S4 (10.92 - 17.15): Proof — B3_research_slate.jpg (ZERO card overlap!)
# "ইউনিভার্সিটি অব টেক্সাসের ২০১৭ সালের ব্রেইন ড্রেন গবেষণায় দেখা গেছে—"
# =========================================================================
S4 = R.scene("B3_research_slate.jpg")
glow4 = S4.blob(290, 595, 500, 500, [(0, "rgba(113,250,253,.45)"), (1, "rgba(113,250,253,0)")], opacity=0)
brain4 = S4.prop("P3_brain_3d.png", 345, 615, 380, shadow="soft")
card4 = source_card(
    S4, 150, 1075,
    "ইউনিভার্সিটি অব টেক্সাস, ২০১৭",
    "ব্রেইন ড্রেন",
    "ফোনের উপস্থিতিতেই কমে যায় কাজের স্মৃতি ও ফোকাস",
    13.45, rot=-1.5, width=780
)
particles(S4, 11.05, 17.10, n=14, box=(80, 1500, 920, 380), rise=850, size=(20, 44), seed=4)

show(S4, 10.92, 17.15)
whip_in(S4, 10.92)
tl.fromTo(brain4, 11.18, dict(scale=0.35, y=340, opacity=0), 0.50, "back.out(2.0)", scale=1, y=0, opacity=1)
tl.to(glow4, 11.45, 0.45, "power2.out", opacity=0.90)
look(S4, 11.50, 540, 920, 1.24, 1.55, "power1.inOut")
tl.fromTo(brain4, 12.45, dict(scale=1), 0.35, "sine.inOut", scale=1.06, yoyo=True, repeat=1)
look(S4, 13.55, 540, 1170, 1.18, 1.45, "power2.inOut")
tl.fromTo(brain4, 15.15, dict(scale=1), 0.35, "sine.inOut", scale=1.08, yoyo=True, repeat=1)
look(S4, 15.20, 540, 1210, 1.26, 1.50, "none")
whip_out(S4, 16.87)

title("২০১৭ সালের গবেষণা", "ব্রেইন ড্রেন!", "cyan", 11.30, 13.70, 16.83)

# =========================================================================
# S5 (16.87 - 24.09): Comparison — B4_warm_cream_paper.jpg
# "ফোন ডেস্কে বা পকেটে থাকলে মস্তিষ্কের ক্ষমতা অনেক কমে, অন্য ঘরে থাকলে নয়।"
# Clear contrast: Desk & Pocket dim when "অন্য ঘরে" lights up with P7_closed_door.png!
# =========================================================================
S5 = R.scene("B4_warm_cream_paper.jpg")
div5a = S5.dashed(375, 760, 580)
div5b = S5.dashed(708, 760, 580)

# Col 1: Desk
phone5 = S5.prop("P1_phone_facedown.png", 135, 760, 155, contact=True)
pill5a = S5.pill("ডেস্ক", 95, 1115, 235, size=38, stops=[(0, "#FF9CA6"), (1, "#E3243B")], color="#FFF8F8")
x5a1 = S5.stroke(CROSS1, width=20, color="#E3243B", svg=(165, 1235, 95, 95, 0, 0, 100, 100), draw=0, filters=SH)
x5a2 = S5.stroke(CROSS2, width=20, color="#E3243B", svg=(165, 1235, 95, 95, 0, 0, 100, 100), draw=0, filters=SH)

# Col 2: Pocket
pocket5 = S5.prop("P5_pocket_bag.png", 415, 780, 250, contact=True)
pill5b = S5.pill("পকেট", 410, 1115, 260, size=38, stops=[(0, "#FF9CA6"), (1, "#E3243B")], color="#FFF8F8")
x5b1 = S5.stroke(CROSS1, width=20, color="#E3243B", svg=(492, 1235, 95, 95, 0, 0, 100, 100), draw=0, filters=SH)
x5b2 = S5.stroke(CROSS2, width=20, color="#E3243B", svg=(492, 1235, 95, 95, 0, 0, 100, 100), draw=0, filters=SH)

# Capacity drop bars under Desk + Pocket (active 19.90 - 21.85 so 18-22 s stays lively)
capBar1 = S5.shape("poly", [(0, 0), (190, 0), (190, 28), (0, 28)], "#E3243B", transform=(120, 1385, 0), opacity=0)
capBar2 = S5.shape("poly", [(0, 0), (190, 0), (190, 28), (0, 28)], "#E3243B", transform=(445, 1385, 0), opacity=0)

# Col 3: Another Room (emerald glow + P7_closed_door.png + green tick)
glow5c = S5.blob(695, 710, 350, 420, [(0, "rgba(59,224,122,.50)"), (1, "rgba(59,224,122,0)")], opacity=0)
door5 = S5.prop("P7_closed_door.png", 770, 745, 200, contact=True)
pill5c = S5.pill("অন্য ঘর", 750, 1115, 240, size=38)
tick5c = S5.stroke(TICK, width=26, color="#3BE07A", svg=(820, 1235, 105, 95, 0, 0, 220, 200), draw=0, filters=GLOW_G)

show(S5, 16.87, 24.09)
whip_in(S5, 16.87)
tl.set([div5a, div5b], 16.87, sy=0)
tl.to([div5a, div5b], 17.10, 0.32, "power3.out", sy=1)

# Beat 1: Desk
drop(phone5, 17.25, -6, 0.35)
tl.fromTo(pill5a, 17.60, dict(scale=0), 0.24, "back.out(2)", scale=1)
draw(x5a1, 17.90, 0.16); draw(x5a2, 18.02, 0.16)

# Beat 2: Pocket
drop(pocket5, 18.70, 5, 0.35)
tl.fromTo(pill5b, 19.05, dict(scale=0), 0.24, "back.out(2)", scale=1)
draw(x5b1, 19.35, 0.16); draw(x5b2, 19.47, 0.16)

# Beat 2b (19.90 - 21.85): Smooth camera glide + red capacity bars shrink
follow(S5, 17.20, [(250, 1060), (430, 1060)], 1.24, 2.95)
tl.fromTo([capBar1, capBar2], 19.95, dict(sx=1.0, opacity=0), 0.25, "power2.out", sx=1.0, opacity=0.9)
tl.to([capBar1, capBar2], 20.35, 0.90, "power2.inOut", sx=0.35)
tl.to([capBar1, capBar2], 21.65, 0.20, "power2.in", opacity=0)

# Beat 3 (21.90 - 24.09): Desk & Pocket dim while Another Room lights up!
tl.to([phone5, pocket5, pill5a, pill5b], 21.90, 0.35, "power2.out", gray=0.78, bright=0.65)
tl.to(glow5c, 22.00, 0.40, "power2.out", opacity=0.95)
drop(door5, 21.95, 4, 0.38)
tl.fromTo(pill5c, 22.30, dict(scale=0), 0.25, "back.out(2)", scale=1)
draw(tick5c, 22.60, 0.28)
look(S5, 21.90, 540, 1060, 1.00, 1.15, "power2.out")
tl.fromTo(door5, 23.10, dict(scale=1), 0.28, "sine.inOut", scale=1.06, yoyo=True, repeat=1)
whip_out(S5, 23.81)

title("ডেস্কে বা পকেটে", "ক্ষমতা কমে!", "pink", 17.25, 19.55, 21.80)
title("অন্য ঘরে", "থাকলে নয়!", "lime", 21.95, 22.50, 23.80)

# =========================================================================
# S6 (23.81 - 30.27): Reason 1 — B1_brain_dark_indigo.jpg
# "কারণ ফোন দেখলে ব্রেইন ভেতরে ভেতরে চেক করার তাগিদ থামাতে থাকে।"
# Visual metaphor: dual impulse arcs phone -> brain + defensive shield ring + heartbeat shake
# =========================================================================
S6 = R.scene("B1_brain_dark_indigo.jpg")
glow6 = S6.blob(100, 700, 560, 560, [(0, "rgba(180,120,255,.65)"), (1, "rgba(180,120,255,0)")], opacity=0)
brain6 = S6.prop("P3_brain_3d.png", 105, 770, 410, shadow="soft")
phone6 = S6.prop("P1_phone_facedown.png", 695, 750, 265, shadow="soft")
path6a = S6.stroke("M 685 955 C 630 890, 585 970, 535 930", width=14, color="#E3243B", draw=0, filters=SH)
path6b = S6.stroke("M 685 1065 C 630 1130, 585 1045, 535 1085", width=14, color="#E3243B", draw=0, filters=SH)
arrow6a = S6.shape("poly", [(26, 0), (-14, -18), (-14, 18)], "#E3243B", transform=(535, 930, 195), filters=SH, opacity=0)
arrow6b = S6.shape("poly", [(26, 0), (-14, -18), (-14, 18)], "#E3243B", transform=(535, 1085, 165), filters=SH, opacity=0)
shield6 = S6.stroke(points=circle_points(310, 975, 225, -90), width=12, color="#D9C8FF", draw=0, filters=GLOW_C)
particles(S6, 23.95, 30.20, n=16, box=(80, 1500, 920, 380), rise=880, size=(22, 46), seed=6)

show(S6, 23.81, 30.27)
whip_in(S6, 23.81)
tl.fromTo(brain6, 24.10, dict(scale=0.35, y=320, opacity=0), 0.48, "back.out(2.0)", scale=1, y=0, opacity=1)
tl.to(glow6, 24.30, 0.45, "power2.out", opacity=0.95)
tl.fromTo(phone6, 25.35, dict(x=540, rot=16, opacity=0), 0.45, "power3.out", x=0, rot=0, opacity=1)
follow(S6, 24.15, [(320, 990), (630, 990)], 1.24, 3.45)
draw(path6a, 26.40, 0.45); draw(path6b, 26.85, 0.45)
tl.fromTo(arrow6a, 26.83, dict(opacity=0, scale=0.2), 0.16, "back.out(3)", opacity=1, scale=1)
tl.fromTo(arrow6b, 27.28, dict(opacity=0, scale=0.2), 0.16, "back.out(3)", opacity=1, scale=1)
draw(shield6, 27.75, 0.55, "power2.out")
shake(S6, 27.95, 11, 0.25)
look(S6, 27.70, 520, 990, 1.32, 2.10, "power2.inOut")
tl.fromTo(brain6, 28.60, dict(scale=1), 0.32, "sine.inOut", scale=1.08, yoyo=True, repeat=1)
whip_out(S6, 29.99)

title("চেক করার তাগিদ", "থামাতে থাকে!", "violet", 24.30, 27.25, 29.95)

# =========================================================================
# S7 (29.99 - 36.61): Reason 2 — B5_deep_teal_cyber.jpg
# "এই লুকানো চেষ্টায় তোমার ওয়ার্কিং মেমোরি আর ফোকাস চুপচাপ খরচ হয়ে যায়।"
# Balanced row + 4-segment Working Memory meter draining 4 -> 3 -> 2 -> 1!
# =========================================================================
S7 = R.scene("B5_deep_teal_cyber.jpg")
glow7 = S7.blob(80, 720, 440, 440, [(0, "rgba(113,250,253,.45)"), (1, "rgba(113,250,253,0)")], opacity=0)
brain7 = S7.prop("P3_brain_3d.png", 80, 760, 360, shadow="soft")
lockW7 = S7.group(470, 790, 165, 165 * 954 / 591, shadow="pw")
lockOpen7 = lockW7.image("padlock_open.png", 0, 0, 165)
lockClosed7 = lockW7.image("padlock_closed.png", 2, 4, 165, opacity=0)
batLow7 = S7.prop("P4b_battery_low.png", 675, 750, 310, shadow="soft")

# 4-segment Working Memory indicator below (y=1300, cleanly spaced 185, 365, 545, 725)
mem_xs = (185, 365, 545, 725)
mem_cyan = [S7.shape("poly", [(0, 0), (155, 0), (155, 36), (0, 36)], ("lin", 90, [(0, "#71FAFD"), (1, "#2BC0C4")]),
                     transform=(x, 1300, 0), filters=GLOW_C, opacity=0) for x in mem_xs]
mem_red1 = S7.shape("poly", [(0, 0), (155, 0), (155, 36), (0, 36)], "#FD6272",
                    transform=(185, 1300, 0), filters=SH, opacity=0)
particles(S7, 30.15, 36.50, n=16, box=(80, 1500, 920, 380), rise=880, size=(22, 46), seed=7)

show(S7, 29.99, 36.61)
whip_in(S7, 29.99)
tl.fromTo(brain7, 30.25, dict(scale=0.5, x=-300, opacity=0), 0.45, "power3.out", scale=1, x=0, opacity=1)
tl.to(glow7, 30.45, 0.40, "power2.out", opacity=0.85)
tl.fromTo(lockW7, 30.75, dict(y=-1900, opacity=0), 0.40, "power4.in", y=0, opacity=1)
for i, b in enumerate(mem_cyan):
    tl.fromTo(b, 30.90 + i * 0.10, dict(scale=0.5, opacity=0), 0.22, "back.out(2)", scale=1, opacity=1)

# Drain Working Memory bars step-by-step: 4 -> 3 -> 2 -> 1 red
tl.to(mem_cyan[3], 31.85, 0.28, "power2.out", opacity=0.18, gray=1)
tl.to(mem_cyan[2], 32.75, 0.28, "power2.out", opacity=0.18, gray=1)
look(S7, 31.60, 450, 1020, 1.22, 1.55, "power2.out")

tl.set(lockOpen7, 33.40, opacity=0)
tl.set(lockClosed7, 33.40, opacity=1)
tl.fromTo(lockW7, 33.40, dict(scale=1.22), 0.22, "power2.out", scale=1)
tl.to(mem_cyan[1], 33.45, 0.28, "power2.out", opacity=0.18, gray=1)
tl.set(mem_cyan[0], 33.60, opacity=0)
tl.set(mem_red1, 33.60, opacity=1)
shake(S7, 33.40, 13, 0.25)
tl.to(brain7, 33.45, 0.45, "power2.out", gray=0.65, bright=0.55)

drop(batLow7, 34.35, 8, 0.38)
look(S7, 34.40, 600, 1030, 1.22, 1.75, "power2.inOut")
tl.fromTo([batLow7, mem_red1], 35.20, dict(scale=1), 0.24, "power2.out", scale=1.10, yoyo=True, repeat=1)
tilt_out(S7, 36.33, 1920)

title("লুকানো চেষ্টায়", "ফোকাস খরচ!", "pink", 30.35, 33.65, 36.29)

# =========================================================================
# S8 ★ (36.33 - 41.23): THE FIX — B2_another_room_door.jpg (Music Switch 36.61)
# "সমাধান সহজ, কাজের সময় ফোনটা পাশের ঘরে রেখে দাও।"
# =========================================================================
S8 = R.scene("B2_another_room_door.jpg")
book8 = S8.prop("P2_notebook_pen.png", 80, 1260, 350, contact=True)
hand8 = S8.prop("P6_hand_phone_away.png", 520, 880, 520, shadow="soft")
glow8 = S8.blob(400, 1290, 290, 290, [(0, "rgba(59,224,122,.45)"), (1, "rgba(59,224,122,0)")], opacity=0)
tick8 = S8.stroke(TICK, width=28, color="#3BE07A", svg=(475, 1370, 140, 125, 0, 0, 220, 200), draw=0, filters=GLOW_G)
particles(S8, 36.45, 41.23, n=14, box=(80, 1500, 920, 380), rise=860, size=(20, 42), seed=8)

show(S8, 36.33, 41.23)
tilt_in(S8, 36.33, -1920)
drop(book8, 36.95, -4, 0.36)
tl.fromTo(hand8, 38.15, dict(x=560, opacity=0), 0.42, "power3.out", x=0, opacity=1)
tl.to(hand8, 39.00, 1.00, "power2.inOut", x=560, y=-170, scale=0.70, opacity=0)
tl.to(glow8, 39.70, 0.35, "power2.out", opacity=0.95)
draw(tick8, 39.80, 0.30)
look(S8, 36.70, 540, 1100, 1.22, 3.80, "power1.inOut")
whip_out(S8, 40.95)

title("কাজের সময় ফোন", "পাশের ঘরে!", "lime", 36.85, 39.10, 40.91)

# =========================================================================
# S9 (40.95 - 46.00): Payoff — emerald_tiles.jpg
# "ফোন চোখের আড়ালে গেলেই তোমার আসল ফোকাস ফিরে আসবে।"
# =========================================================================
S9 = R.scene("emerald_tiles.jpg")
glow9 = S9.blob(100, 720, 460, 460, [(0, "rgba(59,224,122,.55)"), (1, "rgba(59,224,122,0)")], opacity=0)
brain9 = S9.prop("P3_brain_3d.png", 120, 750, 400, shadow="soft")
batFull9 = S9.prop("P4_battery_full.png", 610, 730, 330, contact=True)
focus_bars = [S9.shape("poly", [(0, 0), (155, 0), (155, 34), (0, 34)], ("lin", 90, [(0, "#9BE830"), (1, "#3BE07A")]),
                       transform=(x, 1270, 0), filters=GLOW_G, opacity=0) for x in mem_xs]
tick9 = S9.stroke(TICK, width=32, color="#3BE07A", svg=(430, 1365, 220, 200, 0, 0, 220, 200), draw=0, filters=GLOW_G)
particles(S9, 41.10, END, n=18, box=(80, 1500, 920, 380), rise=920, size=(22, 46), seed=9)

show(S9, 40.95, END)
whip_in(S9, 40.95)
tl.fromTo(brain9, 41.35, dict(scale=0.45, y=300, opacity=0), 0.45, "back.out(2.2)", scale=1, y=0, opacity=1)
tl.to(glow9, 41.60, 0.45, "power2.out", opacity=0.95)
drop(batFull9, 42.65, 5, 0.38)
for i, b in enumerate(focus_bars):
    tl.fromTo(b, 43.30 + i * 0.16, dict(scale=0.3, opacity=0), 0.24, "back.out(2.5)", scale=1, opacity=1)
draw(tick9, 44.15, 0.32)
look(S9, 41.05, 540, 1020, 1.22, 0.01, "none")
look(S9, 42.65, 540, 1080, 1.00, 2.75, "power2.out")
tl.fromTo([brain9, batFull9], 44.65, dict(scale=1), 0.35, "sine.inOut", scale=1.06, yoyo=True, repeat=1)

title("আসল ফোকাস", "ফিরে আসবে!", "lime", 41.35, 43.75)

# =========================================================================
# Sound: Clear foreground voiceover + suspense -> uplift music switch + SFX
# =========================================================================
VOICE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "audio", "voiceover.wav")
if os.path.exists(VOICE):
    R.voice(VOICE, gain=1.15)

R.music(dark="music/suspense.wav", calm="music/uplift.wav", switch=36.61, dark_vol=0.14, calm_vol=0.12)

CUES = """paper 0.08 0.45 0.28|whoosh 2.15 0.45 0.28|thud 2.55 0.35 0.30|click 3.05 0.25 0.28
whoosh 5.14 0.45 0.30|thud 5.75 0.35 0.28|pop 6.10 0.25 0.26|glitch 7.05 0.30 0.24
whoosh 7.82 0.45 0.30|thud 8.48 0.35 0.28|error_buzz 9.30 0.45 0.28
whoosh 10.92 0.45 0.30|pop 11.18 0.25 0.26|shutter 13.45 0.35 0.28|ding_soft 13.95 0.50 0.26
whoosh 16.87 0.45 0.30|pop 17.25 0.25 0.26|tick 17.90 0.18 0.24|pop 18.70 0.25 0.26|tick 19.35 0.18 0.24|thud 20.35 0.30 0.24|pop 21.95 0.25 0.26|ding_soft 22.60 0.50 0.28
whoosh 23.81 0.45 0.30|heartbeat 24.30 0.70 0.28|whoosh 25.35 0.45 0.26|riser 26.40 0.75 0.24 1.1|thud 27.95 0.35 0.28
whoosh 29.99 0.45 0.30|pop 30.25 0.25 0.26|tick 31.85 0.18 0.22|tick 32.75 0.18 0.22|stamp 33.40 0.45 0.32|error_buzz 34.40 0.35 0.24
whoosh 36.33 0.45 0.30|paper 36.95 0.35 0.26|whoosh 39.00 0.50 0.28|sparkle 39.80 0.70 0.28
whoosh 40.95 0.45 0.30|pop 41.35 0.25 0.26|tick 43.30 0.16 0.22|tick 43.62 0.16 0.22|cash_chime 44.15 0.90 0.30|ding_soft 44.65 0.70 0.28"""

for c in CUES.replace("\n", "|").split("|"):
    c = c.strip()
    if not c:
        continue
    f = c.split()
    R.sfx(f[0], float(f[1]), float(f[3]), float(f[2]), float(f[4]) if len(f) > 4 else 0.0)

if __name__ == "__main__":
    R.run()
