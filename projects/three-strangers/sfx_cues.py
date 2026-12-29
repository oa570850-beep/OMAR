"""مؤثرات صوتية لكل لقطة (ينفّذها ../en-long-common/sfx.py)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_script as M

# لكل مشهد: (خلفية أو None، شدّتها، [(الموضع كنسبة أو ثوانٍ سالبة من النهاية، المؤثر، الشدة)])
C = {
    "welcome": ('crowd', 0.1, [(0.05, 'pop', 0.3), (0.4, 'pop', 0.25), (0.7, 'ding', 0.2)]),
    "thread": (None, 0.0, [(0.02, 'whoosh', 0.3), (0.35, 'mystery', 0.35)]),
    "boxes_tease": ('tension', 0.1, [(0.1, 'rustle', 0.4), (0.6, 'mystery', 0.35)]),
    "arrive": ('street', 0.08, [(0.02, 'engine', 0.25), (0.6, 'pop', 0.3)]),
    "confused": (None, 0.0, [(0.15, 'pop', 0.3), (0.5, 'ding', 0.25)]),
    "stare": (None, 0.0, [(0.08, 'boom', 0.25), (0.6, 'heartbeat', 0.3)]),
    "question": ('tension', 0.08, [(0.15, 'pop', 0.3), (0.7, 'tense', 0.2)]),
    "phone": ('room', 0.08, [(0.05, 'click', 0.4), (0.25, 'beeps', 0.15), (0.55, 'ding', 0.25)]),
    "drive": ('night', 0.14, [(0.02, 'engine', 0.3), (0.5, 'whoosh', 0.25)]),
    "door": ('night', 0.1, [(0.1, 'thud', 0.25), (0.3, 'thud', 0.25), (0.45, 'creak', 0.4), (0.65, 'boom', 0.3)]),
    "twins": (None, 0.0, [(0.05, 'win', 0.3), (0.5, 'ding', 0.2)]),
    "paper": (None, 0.0, [(0.02, 'whoosh', 0.3), (0.15, 'rustle', 0.45)]),
    "david_reads": ('room', 0.1, [(0.05, 'rustle', 0.4), (0.55, 'boom', 0.2)]),
    "phone_d": ('room', 0.08, [(0.05, 'beeps', 0.15), (0.5, 'pop', 0.3), (0.75, 'pop', 0.3)]),
    "three": (None, 0.0, [(0.05, 'pop', 0.35), (0.2, 'pop', 0.35), (0.35, 'pop', 0.35), (0.55, 'cheer', 0.15)]),
    "wrestle": ('crowd', 0.06, [(0.1, 'thud', 0.25), (0.4, 'thud', 0.2), (0.6, 'cheer', 0.12), (0.8, 'thud', 0.2)]),
    "tv": ('crowd', 0.08, [(0.02, 'whoosh', 0.25), (0.55, 'cheer', 0.15)]),
    "sit_same": (None, 0.0, [(0.1, 'pop', 0.3), (0.6, 'ding', 0.25)]),
    "habits": ('room', 0.06, [(0.05, 'pop', 0.3), (0.3, 'pop', 0.3), (0.55, 'pop', 0.3), (0.75, 'ding', 0.2)]),
    "cameo": ('crowd', 0.06, [(0.05, 'win', 0.3), (0.4, 'cheer', 0.12)]),
    "restaurant": ('street', 0.08, [(0.05, 'ding', 0.3), (0.6, 'pop', 0.3)]),
    "queue_rest": ('crowd', 0.12, [(0.1, 'steps', 0.25), (0.5, 'ding', 0.25)]),
    "parents": ('tension', 0.1, [(0.1, 'pop', 0.3), (0.25, 'pop', 0.3), (0.4, 'pop', 0.3)]),
    "agency": ('room', 0.12, [(0.1, 'click', 0.3), (0.6, 'rustle', 0.3)]),
    "umbrella": ('room', 0.08, [(0.05, 'creak', 0.35), (0.5, 'ding', 0.3), (0.6, 'cheer', 0.1), (0.8, 'mystery', 0.3)]),
    "three_homes": (None, 0.0, [(0.05, 'pop', 0.3), (0.2, 'pop', 0.3), (0.35, 'pop', 0.3), (0.7, 'mystery', 0.25)]),
    "sisters": (None, 0.0, [(0.08, 'pop', 0.25), (0.3, 'pop', 0.25), (0.55, 'pop', 0.25)]),
    "visitors": ('room', 0.1, [(0.05, 'thud', 0.15), (0.4, 'scribble', 0.3)]),
    "camera": ('room', 0.1, [(0.05, 'click', 0.4), (0.3, 'tape', 0.3), (0.7, 'click', 0.4)]),
    "route": ('street', 0.08, [(0.1, 'steps', 0.3), (0.6, 'steps', 0.3)]),
    "silent_res": ('tension', 0.12, [(0.3, 'heartbeat', 0.3), (0.7, 'heartbeat', 0.25)]),
    "you": (None, 0.0, [(0.05, 'pop', 0.3), (0.15, 'pop', 0.3), (0.3, 'ding', 0.25), (0.8, 'click', 0.4)]),
    "doctor": ('room', 0.1, [(0.05, 'whoosh', 0.25), (0.5, 'scribble', 0.25)]),
    "nature": (None, 0.0, [(0.05, 'pop', 0.3), (0.3, 'pop', 0.3), (0.6, 'mystery', 0.25)]),
    "puppet": ('tension', 0.14, [(0.05, 'creak', 0.3), (0.55, 'mystery', 0.35)]),
    "split_cards": (None, 0.0, [(0.3, 'crack', 0.3), (0.35, 'whoosh', 0.35), (0.6, 'thud', 0.25)]),
    "many": ('tension', 0.08, [(0.05, 'pop', 0.25), (0.15, 'pop', 0.25), (0.25, 'pop', 0.25), (0.6, 'mystery', 0.3)]),
    "locked_file": ('cave', 0.08, [(0.1, 'rustle', 0.35), (0.4, 'clang', 0.25), (0.55, 'cell', 0.2)]),
    "shadow": ('wind', 0.12, [(0.3, 'heartbeat', 0.2)]),
    "lost_years": ('room', 0.08, [(0.1, 'tape', 0.2), (0.7, 'mystery', 0.25)]),
    "quarrel": ('street', 0.08, [(0.1, 'thud', 0.25), (0.4, 'crack', 0.2), (0.65, 'steps', 0.3)]),
    "eddy": ('night', 0.12, [(0.3, 'heartbeat', 0.15)]),
    "candle": ('wind', 0.1, [(0.05, 'mystery', 0.2)]),
    "two": ('wind', 0.1, [(0.2, 'mystery', 0.2)]),
    "journalist": ('room', 0.1, [(0.05, 'scribble', 0.35), (0.5, 'rustle', 0.35)]),
    "archive": ('room', 0.14, [(0.05, 'steps', 0.25), (0.55, 'thud', 0.3), (0.7, 'rustle', 0.35)]),
    "seal": ('cave', 0.08, [(0.1, 'thud', 0.45), (0.4, 'cell', 0.25)]),
    "cinema": ('crowd', 0.05, [(0.02, 'click', 0.4), (0.05, 'tape', 0.3), (0.6, 'cheer', 0.12)]),
    "pages": ('room', 0.08, [(0.05, 'rustle', 0.5), (0.3, 'rustle', 0.45), (0.55, 'rustle', 0.4)]),
    "redacted": ('tension', 0.1, [(0.1, 'scribble', 0.35), (0.4, 'scribble', 0.35), (0.7, 'tense', 0.2)]),
    "empty_chair": ('wind', 0.08, [(0.2, 'creak', 0.25)]),
    "consent": (None, 0.0, [(0.1, 'rustle', 0.3), (0.45, 'scribble', 0.25), (0.7, 'win', 0.3)]),
    "subscribe": (None, 0.0, [(0.3, 'subscribe', 0.5), (0.55, 'subscribe', 0.5), (0.7, 'cheer', 0.12)]),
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
