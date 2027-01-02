"""مؤثرات صوتية لكل لقطة (ينفّذها ../en-long-common/sfx.py)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_script as M

# لكل مشهد: (خلفية أو None، شدّتها، [(الموضع كنسبة أو ثوانٍ سالبة من النهاية، المؤثر، الشدة)])
C = {
    "hunted": ('tension', 0.14, [(0.05, 'boom', 0.25), (0.4, 'heartbeat', 0.3)]),
    "river_edge": ('wind', 0.12, [(0.05, 'splash', 0.2), (0.4, 'mystery', 0.25)]),
    "throne_dream": (None, 0.0, [(0.4, 'win', 0.25), (0.6, 'ding', 0.2)]),
    "falcon": ('wind', 0.1, [(0.05, 'screech', 0.25), (0.5, 'boom', 0.25)]),
    "question": (None, 0.0, [(0.05, 'mystery', 0.4), (0.6, 'whoosh', 0.25)]),
    "map_route": (None, 0.0, [(0.05, 'scribble', 0.25), (0.3, 'pop', 0.25), (0.6, 'pop', 0.25)]),
    "map_empire": ('wind', 0.06, [(0.1, 'whoosh', 0.25), (0.5, 'ding', 0.25)]),
    "child_palace": ('room', 0.06, [(0.1, 'ding', 0.25), (0.5, 'pop', 0.25)]),
    "garden": ('street', 0.04, [(0.1, 'tune', 0.15), (0.6, 'ding', 0.2)]),
    "prophecy": (None, 0.0, [(0.3, 'mystery', 0.3), (0.6, 'ding', 0.25)]),
    "cracks": ('room', 0.08, [(0.1, 'crack', 0.35), (0.5, 'rumble', 0.3)]),
    "black_flags": ('wind', 0.14, [(0.05, 'rumble', 0.3), (0.5, 'tense', 0.25)]),
    "chase_list": ('room', 0.08, [(0.1, 'scribble', 0.35), (0.5, 'scribble', 0.35)]),
    "false_safety": ('tension', 0.1, [(0.1, 'steps', 0.25), (0.5, 'mystery', 0.3)]),
    "lesson": ('night', 0.08, [(0.2, 'thud', 0.35)]),
    "village": ('wind', 0.06, [(0.2, 'drip', 0.2), (0.6, 'ding', 0.15)]),
    "spy": ('night', 0.14, [(0.1, 'steps', 0.25), (0.6, 'mystery', 0.3)]),
    "tent_child": ('night', 0.08, [(0.05, 'steps', 0.3), (0.4, 'shiver', 0.25)]),
    "flags_near": ('wind', 0.12, [(0.1, 'rumble', 0.35), (0.4, 'boom', 0.35)]),
    "run_out": ('tension', 0.14, [(0.05, 'heartbeat', 0.35), (0.6, 'whoosh', 0.3)]),
    "run_brothers": ('heartbeat', 0.3, [(0.05, 'steps', 0.4), (0.35, 'steps', 0.4), (0.6, 'tense', 0.25)]),
    "swim": ('wind', 0.08, [(0.02, 'splash', 0.45), (0.3, 'splash', 0.25), (0.6, 'splash', 0.25)]),
    "soldiers_shore": ('wind', 0.1, [(0.05, 'splash', 0.2), (0.5, 'clang', 0.2)]),
    "soldiers_call": ('wind', 0.1, [(0.05, 'horn', 0.15), (0.6, 'splash', 0.2)]),
    "swim_shout": ('wind', 0.1, [(0.05, 'splash', 0.35), (0.5, 'splash', 0.35)]),
    "brother_back": ('tension', 0.14, [(0.05, 'splash', 0.25), (0.5, 'mystery', 0.3)]),
    "grief": ('wind', 0.1, [(0.3, 'thud', 0.25), (0.5, 'drip', 0.25)]),
    "walk_alone": ('wind', 0.1, [(0.1, 'steps', 0.25), (0.5, 'steps', 0.25)]),
    "night_walk": ('night', 0.12, [(0.1, 'steps', 0.25), (0.5, 'steps', 0.25)]),
    "stone_sleep": ('night', 0.1, [(0.5, 'mystery', 0.2)]),
    "knock": ('night', 0.06, [(0.05, 'thud', 0.45), (0.15, 'thud', 0.45), (0.6, 'creak', 0.3)]),
    "badr_arrives": ('wind', 0.06, [(0.1, 'steps', 0.25), (0.5, 'win', 0.2), (0.7, 'cash', 0.2)]),
    "badr_promise": ('wind', 0.06, [(0.4, 'ding', 0.25)]),
    "desert": ('wind', 0.18, [(0.3, 'steps', 0.2), (0.7, 'steps', 0.2)]),
    "berber": ('wind', 0.08, [(0.15, 'pop', 0.25), (0.5, 'ding', 0.2)]),
    "governor": ('room', 0.08, [(0.1, 'steps', 0.3), (0.5, 'tense', 0.25)]),
    "years": ('night', 0.1, [(0.1, 'pop', 0.25), (0.3, 'pop', 0.25), (0.5, 'pop', 0.25), (0.7, 'pop', 0.25)]),
    "you": (None, 0.0, [(0.05, 'pop', 0.3), (0.15, 'pop', 0.3), (0.3, 'ding', 0.25), (0.8, 'click', 0.4)]),
    "shore_look": ('wind', 0.14, [(0.2, 'whoosh', 0.2)]),
    "andalus_map": ('wind', 0.06, [(0.1, 'pop', 0.3), (0.35, 'win', 0.2)]),
    "memory": (None, 0.0, [(0.1, 'mystery', 0.3), (0.5, 'ding', 0.2)]),
    "send_badr": ('wind', 0.08, [(0.15, 'rustle', 0.35), (0.5, 'pop', 0.2)]),
    "badr_ask": ('wind', 0.08, [(0.1, 'mystery', 0.3)]),
    "answer": ('wind', 0.08, [(0.6, 'win', 0.2)]),
    "boat_go": ('wind', 0.12, [(0.05, 'splash', 0.3), (0.5, 'creak', 0.25)]),
    "waiting": ('night', 0.12, [(0.15, 'click', 0.3), (0.45, 'click', 0.3), (0.7, 'click', 0.3)]),
    "gather": ('night', 0.08, [(0.05, 'thud', 0.25), (0.3, 'pop', 0.25), (0.55, 'pop', 0.25)]),
    "doubt": ('crowd', 0.06, [(0.1, 'rustle', 0.3), (0.6, 'mystery', 0.2)]),
    "sail": ('wind', 0.1, [(0.2, 'splash', 0.2), (0.5, 'ding', 0.35)]),
    "messenger": ('wind', 0.08, [(0.05, 'splash', 0.2), (0.5, 'pop', 0.3)]),
    "joy": (None, 0.0, [(0.1, 'win', 0.35), (0.6, 'cheer', 0.1)]),
    "landing": ('wind', 0.1, [(0.1, 'splash', 0.3), (0.5, 'creak', 0.25), (0.7, 'ding', 0.25)]),
    "first_step": ('wind', 0.08, [(0.1, 'steps', 0.3), (0.6, 'boom', 0.25)]),
    "join": ('crowd', 0.06, [(0.1, 'steps', 0.25), (0.4, 'pop', 0.25), (0.7, 'cheer', 0.1)]),
    "offer": ('room', 0.08, [(0.1, 'cash', 0.3), (0.4, 'cash', 0.3)]),
    "choice": ('tension', 0.1, [(0.1, 'heartbeat', 0.3), (0.6, 'mystery', 0.25)]),
    "armies": ('wind', 0.14, [(0.1, 'horn', 0.2), (0.5, 'rumble', 0.35)]),
    "river_armies": ('wind', 0.12, [(0.05, 'horn', 0.2), (0.4, 'splash', 0.2)]),
    "swim_memory": ('tension', 0.08, [(0.15, 'splash', 0.3), (0.5, 'boom', 0.2)]),
    "turban": ('wind', 0.1, [(0.35, 'whoosh', 0.35), (0.5, 'win', 0.2)]),
    "whisper": ('night', 0.1, [(0.1, 'rustle', 0.35), (0.5, 'rustle', 0.35)]),
    "mule": ('wind', 0.06, [(0.05, 'steps', 0.3), (0.4, 'steps', 0.25), (0.7, 'mystery', 0.2)]),
    "mule_speech": ('wind', 0.08, [(0.5, 'boom', 0.25), (0.7, 'cheer', 0.08)]),
    "victory": ('crowd', 0.1, [(0.05, 'cheer', 0.15), (0.3, 'win', 0.3)]),
    "mercy": ('room', 0.06, [(0.3, 'ding', 0.25)]),
    "throne": ('crowd', 0.06, [(0.05, 'horn', 0.2), (0.3, 'cheer', 0.1)]),
    "revolts": ('tension', 0.12, [(0.1, 'clang', 0.25), (0.4, 'clang', 0.25), (0.6, 'rumble', 0.25)]),
    "night_guard": ('night', 0.14, [(0.2, 'creak', 0.2), (0.6, 'heartbeat', 0.25)]),
    "mosque": ('street', 0.05, [(0.1, 'drill', 0.06), (0.3, 'thud', 0.25), (0.6, 'thud', 0.25)]),
    "mansur": ('room', 0.08, [(0.1, 'pop', 0.25), (0.6, 'mystery', 0.25)]),
    "lonely": ('night', 0.1, [(0.3, 'mystery', 0.2), (0.6, 'thud', 0.25)]),
    "palm": ('wind', 0.1, [(0.2, 'tune', 0.2)]),
    "palm_poem": ('wind', 0.08, [(0.1, 'tune', 0.18)]),
    "sunset": ('wind', 0.1, [(0.4, 'drip', 0.2), (0.6, 'ding', 0.2)]),
    "legacy": (None, 0.0, [(0.05, 'win', 0.3), (0.3, 'pop', 0.25), (0.5, 'pop', 0.25), (0.7, 'pop', 0.25)]),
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
