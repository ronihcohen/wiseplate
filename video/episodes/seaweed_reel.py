"""Seaweed Reel (vertical, ~30 s): kelp vs nori iodine. Cut-down of seaweed.py.

Source: https://wiseplate.blog/food/seaweed/ (content/food/seaweed.md).
Numbers are the article's: iodine in micrograms (mcg) per gram of DRIED
seaweed; adult upper limit 1,100 mcg/day. Nori is quoted per gram only: the
article also gives 16-43 per *sheet*, which can't both be right.

Frame is 1080x1920. Instagram's interface covers the top 230 px, everything
below y=1440 and the right 230 px, so all content and captions sit inside
x 60-850, y 230-1440 (centre x = 455).
"""

TITLE = "Nori vs kelp: the iodine gap"
SLUG = "seaweed-reel"
ARTICLE = "https://wiseplate.blog/en/food/seaweed/"

SIZE = (1080, 1920)
CX = 455  # centre of the safe zone
CAPTION = {"x": CX, "y": 1355, "max_w": 700, "size": 46, "chars": 34}
GAPS = {"lead": 0.15, "tail": 0.3, "same": 0.12, "switch": 0.22}
FADE = {"in": 0.0, "out": 0.0}  # frame 1 is the hook, and the end loops back

VOICES = {
    "H": {"voice": "af_heart", "speed": 1.08, "name": "Host"},
    "P": {"voice": "am_puck", "speed": 1.12, "name": "Pip"},
}

PIP = {"x": 720, "y": 1130, "size": 250}       # bottom right of the safe zone
PIP_UP = {"x": 455, "y": 1020, "size": 330}    # Pip's own moment

MUSIC = {"reel": {"bpm": 112, "root": 67, "prog": ["I", "IV", "vi", "V"], "density": 0.7, "swing": 0.1}}
BG = {"reel": "#F0FDFA"}

KELP = "#92400E"


def T(text, y, size=72, at=0, x=CX, **kw):
    return {"type": "text", "text": text, "x": x, "y": y, "size": size, "at": at,
            "font": "fredoka", "weight": 700, **kw}


def E(ch, x, y, size=140, at=0, **kw):
    return {"type": "emoji", "ch": ch, "x": x, "y": y, "size": size, "at": at, **kw}


CHAPTERS = [
    {"key": "reel", "title": "Nori vs kelp", "card": False, "scenes": [
        # 0:00 hook -- on screen from frame 1
        {"pip": PIP, "lines": [
            ("H", "Nori versus kelp.", {}),
            ("H", "One of them can blow past your daily iodine limit.", {}),
        ], "els": [
            E("🍙", 190, 400, 150, at="pre"),
            T("NORI", 400, 150, at="pre", x=500, color="green"),
            T("vs", 560, 80, at="pre", color="orange"),
            E("🌊", 190, 720, 150, at="pre"),
            T("KELP", 720, 150, at="pre", x=500, color=KELP),
            T("One blows past\nyour iodine limit", 940, 64, at=[1, "blow"], color="ink", anim="up"),
        ]},
        # chart: iodine per gram, kelp's bar runs off the frame
        {"pip": PIP, "lines": [
            ("H", "Nori, 16 to 43 per gram.", {"say": "Nori, sixteen to forty-three per gram."}),
            ("H", "Wakame, 40 to 80.", {"say": "Wakame, forty to eighty."}),
            ("H", "Kelp? Up to 2,500.", {"say": "Kelp? Up to twenty-five hundred."}),
            ("P", "Kelp, buddy. That bar's leaving the screen.", {"mood": "surprised", "jump": True}),
        ], "els": [
            T("Iodine per 1 g dried (mcg)", 300, 50, color="green", weight=600),
            {"type": "bars", "x": 40, "y": 470, "w": 820, "row_h": 170, "max": 900, "unit": "", "rows": [
                {"label": "Nori", "value": 43, "text": "16–43", "color": "#16A34A", "at": [0, "Nori"]},
                {"label": "Wakame", "value": 80, "text": "40–80", "color": "#0EA5E9", "at": [1, "Wakame"]},
                {"label": "Kelp", "value": 2500, "text": "", "color": KELP, "at": [2, "Kelp"]},
            ]},
            T("up to 2,500", 920, 96, at=[2, "Up"], color=KELP),
        ]},
        # the limit
        {"pip": PIP, "lines": [
            ("H", "The safe limit for your whole day is 1,100.",
             {"say": "The safe limit for your whole day is eleven hundred."}),
        ], "els": [
            {"type": "stat", "x": CX, "y": 560, "w": 660, "h": 420, "value": 1100, "unit": "",
             "label": "mcg a day: the upper limit", "emoji": "📏", "vsize": 150, "at": [0, "limit"]},
            T("1 g kelp: up to 2,500", 900, 58, at=[0, "1,100"], color=KELP),
        ]},
        # everyday ones
        {"pip": PIP, "lines": [
            ("H", "Nori and wakame in normal amounts are fine every day.", {}),
        ], "els": [
            T("Every day, normal amounts", 330, 54, color="green", weight=600),
            {"type": "check", "x": 130, "y": 520, "w": 650, "ok": True, "text": "Nori", "at": [0, "Nori"]},
            {"type": "check", "x": 130, "y": 680, "w": 650, "ok": True, "text": "Wakame", "at": [0, "wakame"]},
        ]},
        # kelp is a seasoning
        {"pip": PIP, "lines": [
            ("H", "Kelp's a seasoning. Once or twice a week.", {}),
        ], "els": [
            E("🧂", CX, 450, 200, at=0),
            T("Kelp = seasoning", 680, 84, at=[0, "seasoning"], color=KELP),
            T("1–2× a week, a little", 820, 60, at=[0, "Once"], color="ink", weight=600),
        ]},
        # pills
        {"pip": PIP, "lines": [
            ("H", "Pills? Doctor's orders only.", {}),
        ], "els": [
            E("💊", CX, 470, 220, at=0),
            T("Kelp pills?\nAsk your doctor", 760, 80, at=[0, "Doctor"], color="ink"),
        ]},
        # ask + loop line
        {"pip": PIP_UP, "pip_to": PIP, "lines": [
            ("P", "Save this before you shop.", {"mood": "happy", "wave": True}),
            ("H", "Nori is food. Kelp's a seasoning.", {}),
        ], "els": [
            {"type": "banner", "x": CX, "y": 330, "text": "Save this", "color": "orange", "at": 0},
            T("Nori = food", 560, 96, at=[1, "Nori"], color="green"),
            T("Kelp = seasoning", 720, 96, at=[1, "Kelp"], color=KELP),
            T("General education, not medical advice\nwiseplate.blog", 880, 30, at=1,
              color="muted", weight=500, font="rubik"),
        ]},
    ]},
]
