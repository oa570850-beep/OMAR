"""مؤثرات صوتية لكل لقطة (ينفّذها ../en-long-common/sfx.py)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_script as M

# لكل مشهد: (خلفية أو None، شدّتها، [(الموضع كنسبة أو ثوانٍ سالبة من النهاية، المؤثر، الشدة)])
C = {
    "vault_dark": ('tension', 0.14, [(0.05, 'boom', 0.25), (0.4, 'heartbeat', 0.3)]),
    "turn_back": ('street', 0.08, [(0.5, 'pop', 0.3), (0.55, 'ding', 0.25)]),
    "tv_crowd": ('crowd', 0.1, [(0.05, 'click', 0.4), (0.4, 'rustle', 0.25)]),
    "question_big": (None, 0.0, [(0.05, 'mystery', 0.4), (0.6, 'whoosh', 0.25)]),
    "city": ('street', 0.12, [(0.05, 'pop', 0.25), (0.25, 'ding', 0.25)]),
    "bank_day": ('crowd', 0.06, [(0.1, 'steps', 0.25), (0.6, 'ding', 0.2)]),
    "enter": ('room', 0.08, [(0.02, 'creak', 0.35), (0.1, 'boom', 0.3), (0.5, 'clang', 0.2)]),
    "prison_leave": ('cave', 0.08, [(0.05, 'cell', 0.35), (0.4, 'steps', 0.3)]),
    "police_arrive": ('street', 0.1, [(0.02, 'engine', 0.3), (0.05, 'alarm', 0.18), (0.45, 'boom', 0.3)]),
    "three_hostages": ('tension', 0.08, [(0.05, 'pop', 0.3), (0.3, 'pop', 0.3), (0.55, 'pop', 0.3)]),
    "sven_found": ('room', 0.08, [(0.35, 'creak', 0.35), (0.5, 'pop', 0.3)]),
    "police_wait": ('street', 0.08, [(0.1, 'beeps', 0.15), (0.6, 'mystery', 0.25)]),
    "demands": (None, 0.0, [(0.1, 'cash', 0.3), (0.35, 'cash', 0.3), (0.5, 'engine', 0.3)]),
    "demand_friend": ('tension', 0.08, [(0.1, 'cell', 0.25), (0.6, 'mystery', 0.25)]),
    "clark": ('cave', 0.1, [(0.05, 'clang', 0.2), (0.3, 'pop', 0.3)]),
    "clark_enters": ('street', 0.08, [(0.1, 'steps', 0.3), (0.5, 'steps', 0.3), (0.8, 'creak', 0.3)]),
    "car_refused": ('street', 0.08, [(0.05, 'engine', 0.25), (0.55, 'thud', 0.35)]),
    "deadlock": ('tension', 0.12, [(0.1, 'heartbeat', 0.3), (0.6, 'heartbeat', 0.3)]),
    "vault": ('cave', 0.12, [(0.05, 'cell', 0.3), (0.6, 'drip', 0.25)]),
    "snipers": ('night', 0.12, [(0.1, 'click', 0.4), (0.5, 'beeps', 0.15)]),
    "fear": ('heartbeat', 0.3, [(0.05, 'tense', 0.25), (0.6, 'shiver', 0.2)]),
    "threat": ('tension', 0.14, [(0.05, 'boom', 0.25), (0.6, 'tense', 0.25)]),
    "clock_wait": ('room', 0.08, [(0.05, 'click', 0.3), (0.2, 'click', 0.3), (0.35, 'click', 0.3), (0.5, 'click', 0.3)]),
    "palme": ('room', 0.08, [(0.02, 'beeps', 0.2), (0.2, 'beeps', 0.2), (0.6, 'click', 0.4)]),
    "kristin_phone": ('cave', 0.06, [(0.05, 'click', 0.4), (0.15, 'beeps', 0.15)]),
    "palme_listen": ('room', 0.08, [(0.1, 'heartbeat', 0.3), (0.6, 'mystery', 0.3)]),
    "kristin_fear": ('tension', 0.1, [(0.1, 'mystery', 0.35), (0.6, 'thud', 0.25)]),
    "rejected": ('room', 0.08, [(0.1, 'rustle', 0.35), (0.3, 'thud', 0.45)]),
    "flip": ('tension', 0.1, [(0.35, 'whoosh', 0.35), (0.45, 'boom', 0.3)]),
    "jacket": ('cave', 0.06, [(0.4, 'rustle', 0.45), (0.75, 'ding', 0.25)]),
    "retry": ('cave', 0.06, [(0.1, 'beeps', 0.15), (0.45, 'pop', 0.3)]),
    "rope": ('room', 0.08, [(0.1, 'steps', 0.3), (0.4, 'creak', 0.3), (0.7, 'steps', 0.3)]),
    "bullet": ('cave', 0.08, [(0.1, 'ding', 0.35), (0.3, 'mystery', 0.3)]),
    "sven_leg": ('tension', 0.12, [(0.1, 'heartbeat', 0.35), (0.45, 'tense', 0.25)]),
    "sven_thanks": ('cave', 0.06, [(0.2, 'win', 0.3)]),
    "gift": (None, 0.0, [(0.05, 'whoosh', 0.25), (0.4, 'win', 0.3), (0.5, 'mystery', 0.2)]),
    "you": (None, 0.0, [(0.05, 'pop', 0.3), (0.15, 'pop', 0.3), (0.3, 'ding', 0.25), (0.8, 'click', 0.4)]),
    "police_plan": ('room', 0.08, [(0.1, 'scribble', 0.35), (0.3, 'pop', 0.25), (0.5, 'pop', 0.25)]),
    "drill": ('street', 0.06, [(0.02, 'drill', 0.25), (0.45, 'drill', 0.22)]),
    "drill_inside": ('cave', 0.08, [(0.02, 'drill', 0.22), (0.4, 'drill', 0.22), (0.7, 'crack', 0.25)]),
    "police_talk": ('cave', 0.1, [(0.05, 'clang', 0.25), (0.3, 'radio', 0.2)]),
    "olsson_shout": ('tension', 0.14, [(0.05, 'boom', 0.35), (0.3, 'crack', 0.2)]),
    "team": ('cave', 0.08, [(0.2, 'drip', 0.25), (0.6, 'ding', 0.2)]),
    "day6": ('street', 0.1, [(0.05, 'ding', 0.3), (0.4, 'tense', 0.2)]),
    "gas": ('cave', 0.1, [(0.02, 'whoosh', 0.4), (0.2, 'whoosh', 0.35), (0.5, 'shiver', 0.3)]),
    "surrender": ('cave', 0.1, [(0.1, 'creak', 0.4), (0.4, 'win', 0.25)]),
    "shield": ('room', 0.08, [(0.1, 'steps', 0.25), (0.4, 'mystery', 0.25)]),
    "hug": ('crowd', 0.1, [(0.1, 'win', 0.25), (0.5, 'cheer', 0.08)]),
    "out": ('crowd', 0.08, [(0.05, 'steps', 0.3), (0.3, 'cheer', 0.12)]),
    "papers": ('street', 0.06, [(0.05, 'rustle', 0.4), (0.3, 'rustle', 0.4), (0.55, 'rustle', 0.4)]),
    "doctor": ('room', 0.08, [(0.1, 'scribble', 0.3), (0.6, 'pop', 0.25)]),
    "label": (None, 0.0, [(0.3, 'whoosh', 0.35), (0.4, 'boom', 0.35)]),
    "never_met": ('tension', 0.08, [(0.4, 'thud', 0.3)]),
    "kristin_answer": ('crowd', 0.06, [(0.05, 'click', 0.4), (0.35, 'pop', 0.3)]),
    "survive": (None, 0.0, [(0.05, 'win', 0.25), (0.5, 'ding', 0.25)]),
    "films": ('crowd', 0.05, [(0.05, 'tape', 0.3), (0.5, 'click', 0.3)]),
    "books": ('room', 0.08, [(0.15, 'thud', 0.3), (0.3, 'thud', 0.3)]),
    "court": ('room', 0.08, [(0.1, 'thud', 0.35), (0.3, 'thud', 0.35), (0.6, 'ding', 0.25)]),
    "kristin_later": ('room', 0.08, [(0.1, 'pop', 0.25), (0.5, 'ding', 0.25)]),
    "dont_judge": ('wind', 0.1, [(0.1, 'pop', 0.3), (0.5, 'crack', 0.25)]),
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
