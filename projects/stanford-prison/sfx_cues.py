"""مؤثرات صوتية لكل لقطة (ينفّذها ../en-long-common/sfx.py)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_script as M

# لكل مشهد: (خلفية أو None، شدّتها، [(الموضع كنسبة أو ثوانٍ سالبة من النهاية، المؤثر، الشدة)])
C = {
    "student": ("room", .08, [(.02, "pop", .3), (.3, "ding", .2)]),
    "night_guard": ("night", .14, [(.02, "tense", .4), (.4, "whoosh", .2), (.75, "thud", .25)]),
    "world": (None, 0, [(.05, "boom", .25), (.3, "pop", .2)]),
    "tape_tease": ("tension", .14, [(.02, "tape", .4), (.7, "mystery", .4)]),
    "paper": ("street", .06, [(.02, "rustle", .5), (.35, "pop", .3), (.55, "cash", .3)]),
    "queue": ("crowd", .08, [(.05, "steps", .3), (.5, "steps", .25)]),
    "zimbardo": ("room", .1, [(.02, "whoosh", .25)]),
    "zimbardo_q": (None, 0, [(.05, "pop", .3), (.3, "pop", .3), (.75, "mystery", .35)]),
    "lineup": ("room", .08, [(.1 + .08 * i, "ding", .12) for i in range(6)]),
    "coin": (None, 0, [(.02, "ding", .35), (.25, "dice", .3), (.6, "ding", .3), (.85, "tense", .25)]),
    "split": (None, 0, [(.02, "boom", .3), (.5, "thud", .25)]),
    "arrest": ("street", .12, [(.02, "alarm", .22), (.45, "cell", .25), (.75, "clang", .15)]),
    "corridor": ("cave", .12, [(.05, "steps", .4), (.5, "steps", .4)]),
    "smock": ("cave", .08, [(.08, "rustle", .4), (.3, "pop", .25), (.55, "pop", .25), (.8, "clang", .25)]),
    "numbers": (None, 0, [(.08 + .09 * i, "click", .4) for i in range(5)] + [(.75, "tense", .25)]),
    "guards": ("tension", .1, [(.05, "steps", .3), (.6, "whoosh", .2)]),
    "guard_shout": ("cave", .1, [(.02, "thud", .35), (.7, "creak", .2)]),
    "count": ("night", .12, [(.02, "horn", .18), (.4, "beeps", .2)]),
    "pushups": ("room", .12, [(.12 * i + .05, "thud", .2) for i in range(7)]),
    "barricade": ("tension", .12, [(.02, "crack", .35), (.35, "thud", .4), (.7, "thud", .4)]),
    "extinguisher": ("wind", .2, [(.02, "whoosh", .45), (.3, "whoosh", .4), (.6, "clang", .3)]),
    "privilege": ("room", .08, [(.1, "ding", .25), (.6, "cell", .3)]),
    "suspicion": ("tension", .1, [(.05, "mystery", .35), (.5, "heartbeat", .3)]),
    "you": (None, 0, [(.05, "pop", .3), (.12, "pop", .3), (.25, "ding", .25), (.8, "click", .4)]),
    "breakdown": ("heartbeat", .3, [(.02, "tense", .4), (.6, "shiver", .25)]),
    "leaving": ("cave", .1, [(.05, "cell", .35), (.4, "steps", .3), (.75, "ding", .3)]),
    "rumor": ("crowd", .12, [(.05 + .15 * i, "pop", .2) for i in range(4)]),
    "warden": ("room", .1, [(.15, "whoosh", .25), (.25, "thud", .35), (.6, "clang", .2)]),
    "wayne": ("tension", .1, [(.02, "creak", .3), (.35, "whoosh", .25), (.7, "thud", .25)]),
    "silent": ("room", .14, [(.1, "heartbeat", .25)]),
    "hunger": ("room", .1, [(.15, "clang", .2), (.3, "thud", .3)]),
    "closet": ("tension", .12, [(.1 * i + .05, "thud", .3) for i in range(9)]),
    "blankets": ("cave", .08, [(.05, "rustle", .5), (.5, "rustle", .4), (.75, "tense", .2)]),
    "visit": ("crowd", .06, [(.05, "creak", .25), (.6, "steps", .25)]),
    "parole": ("room", .1, [(.05, "click", .3), (.56, "thud", .45), (.8, "cell", .25)]),
    "cell_think": ("night", .1, [(.15, "mystery", .35)]),
    "maslach": ("cave", .1, [(.02, "steps", .35), (.5, "clang", .2)]),
    "maslach_z": ("room", .06, [(.05, "tense", .3), (.55, "boom", .2)]),
    "open_door": (None, 0, [(.02, "creak", .4), (.12, "win", .4), (.6, "cheer", .15)]),
    "mirror": ("tension", .1, [(.05, "mystery", .35), (.6, "boom", .2)]),
    "books": (None, 0, [(.05 + .06 * i, "pop", .25) for i in range(5)] + [(.6, "ding", .25)]),
    "apple": ("room", .08, [(.15 + .07 * i, "click", .25) for i in range(9)]),
    "archive": ("room", .14, [(.05, "rustle", .4), (.15, "creak", .3), (.35, "mystery", .4)]),
    "recorder": ("room", .08, [(.08, "click", .5), (.14, "tape", .35)]),
    "tape_play": ("tension", .08, [(.0, "click", .5), (.62, "boom", .4)]),
    "shock": (None, 0, [(.02, "boom", .4), (.3, "crack", .2)]),
    "orientation": ("room", .08, [(.2, "pop", .3), (.45, "pop", .3), (.7, "tense", .2)]),
    "actor": (None, 0, [(.05, "mystery", .35), (.5, "cheer", .08)]),
    "exam": ("room", .08, [(.2, "scribble", .3), (.6, "pop", .3)]),
    "bbc": ("crowd", .05, [(.05, "whoosh", .2), (.3, "ding", .2), (.6, "cheer", .12)]),
    "authority": ("tension", .1, [(.1, "pop", .3), (.6, "tense", .25)]),
    "subscribe": (None, 0, [(.05, "win", .3), (.3, "subscribe", .5), (.5, "ding", .35), (.75, "subscribe", .4)]),
}


def cues(T):
    out = []
    for i, x in enumerate(M.S, 1):
        bedn, g, shots = C[x[3]]
        a, b = T.s(i), T.e(i)
        if bedn:
            out.append((a, b, bedn, g))
        out += [(a + f * (b - a), n, v) for f, n, v in shots]
    return out
