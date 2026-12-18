"""Dialogue helpers for the long videos told only by the characters (no narrator).
tts_dialog_long.py writes audio/lines.json: for every scene n, its lines with the speaker, local start/end (seconds from
the scene's first frame) and the voice loudness per frame. Scene code asks: who is talking now, how loud (for the mouth),
and how far into a line (to time gestures and pop-ups).
Call auto(DIR) once in anim.py: it reads the scene number from the command line (N DUR OUT | still N T OUT)."""
import json
import math
import os
import sys

FPS = 30
_L = []
ALL = {}


def load(D, n):
    global _L, ALL
    p = os.path.join(D, "audio", "lines.json")
    ALL = json.load(open(p)) if os.path.exists(p) else {}
    _L = ALL.get(str(n), [])


def auto(D):
    a = sys.argv[1:]
    if a and a[0].isdigit():
        load(D, int(a[0]))
    elif len(a) > 1 and a[0] == "still":
        load(D, int(a[1]))
    else:
        load(D, 0)


def lines(who=None):
    return [x for x in _L if who is None or x["who"] == who]


def level(who, t):
    """Voice loudness 0..1 of this speaker at scene time t (0 when silent)."""
    for ln in _L:
        if ln["who"] == who and ln["start"] <= t < ln["end"]:
            i = int((t - ln["start"]) * FPS)
            e = ln["env"]
            return max(e[min(i, len(e) - 1)], 0.5 * e[max(0, min(i, len(e) - 1) - 1)])
    return 0.0


def speaking(who, t):
    return any(ln["who"] == who and ln["start"] - 0.05 <= t < ln["end"] + 0.1 for ln in _L)


def mouth(who, t, rest="smile"):
    """Mouth shape that follows the voice: wide open on loud syllables, closed between words."""
    if not speaking(who, t):
        return rest
    e = level(who, t)
    return "o" if e > 0.55 else "grin" if e > 0.28 else "flat"


def gesture(who, t, amp=18, sp=9):
    return amp * level(who, t) * math.sin(t * sp)


def nod(who, t, amp=5):
    return -amp * level(who, t)


def at(who, k=0, frac=0.0):
    """Scene time at a fraction of this speaker's k-th line (k may be negative). Big number if missing."""
    ls = lines(who)
    if not ls or k >= len(ls) or -k > len(ls):
        return 1e9
    ln = ls[k]
    return ln["start"] + frac * (ln["end"] - ln["start"])


def after(who, k=0, frac=0.0):
    return lambda t: t >= at(who, k, frac)


def u(who, t, k=0):
    """Progress 0..1 through this speaker's k-th line."""
    ls = lines(who)
    if not ls or k >= len(ls):
        return 0.0
    ln = ls[k]
    return max(0.0, min(1.0, (t - ln["start"]) / max(0.01, ln["end"] - ln["start"])))


# ---------- for anim.py files first written for a narrated video ----------
T = 0.0  # scene time of the frame being drawn (set by the wrapped scene functions)


def install(G, coats, rest=None):
    """Lip sync in an anim.py first written for narration. Wraps its character(): a character whose coat belongs to a
    speaker of this scene moves its mouth with that voice (and nods); the old random talk() mouths stop.
    coats: {coat tuple: (speaker, ...)}; rest: {speaker: closed mouth}. Call after SCENES is defined."""
    rest = rest or {}
    orig = G["character"]

    def character(cv, x, gy, h=700, face=1, **kw):
        cand = coats.get(tuple(kw.get("coat") or ()), ())
        who = next((w for w in cand if lines(w)), None)
        if who:
            if speaking(who, T):
                kw["mouth"] = mouth(who, T)
                gy += nod(who, T)
            elif kw.get("mouth", "smile") == "smile" and who in rest:
                kw["mouth"] = rest[who]
        return orig(cv, x, gy, h=h, face=face, **kw)

    G["character"] = character
    G["talk"] = lambda t, on=True: "smile"

    def timed(act):
        def f(cv, t, d):
            global T
            T = t
            return act(cv, t, d)
        return f

    for k, (b, a) in list(G["SCENES"].items()):
        G["SCENES"][k] = (b, timed(a))



def subscribe(cv, t, on):
    """The channel's subscribe button, bell and clicking cursor (left side), shown while the hero asks."""
    import wide
    if not on:
        return
    sc = 1 + 0.05 * math.sin(t * 2 * math.pi * 1.2)
    wide.en.subscribe_btn(cv, 600, 430, sc)
    wide.en.bell(cv, 1000, 430, s=1.1, swing=18 * math.sin(t * 9))
    click = (t % 1.4) < 0.15
    wide.cursor_hand(cv, 680 + (0 if click else 12), 540 + (0 if click else 14), s=0.7)
