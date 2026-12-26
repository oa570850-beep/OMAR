"""Sound effects for each shot (rendered by ../en-long-common/sfx.py)."""


def cues(T):
    d = T.durs
    c = [(T.s(1), T.e(1), "room", 0.12)] + [(T.s(1) + d[0] * 0.55 + k / 6, "rustle", 0.18) for k in range(int(d[0] * 0.4 * 6))]
    c += [(T.s(2) + 0.2, "pop", 0.3), (T.s(2) + d[1] * 0.45, "pop", 0.3), (T.s(2) + d[1] * 0.65, "ding", 0.3)]
    c += [(T.s(3) + 0.2 + k * d[2] * 0.12, "pop", 0.25) for k in range(6)]
    c += [(T.s(4) + d[3] * 0.55, "whoosh", 0.35), (T.s(4) + d[3] * 0.65, "thud", 0.3), (T.s(4), T.e(4), "room", 0.1)]
    c += [(T.s(5), "pop", 0.35), (T.s(5) + 0.5, T.e(5) - 0.4, "tune", 0.16)]
    c += [(T.s(6), "pop", 0.35), (T.s(6), T.e(6), "street", 0.14), (T.s(6) + 0.8, "steps", 0.25)]
    c += [(T.s(7), "pop", 0.35), (T.s(7) + 0.3, T.e(7) - 0.4, "scribble", 0.2)]
    c += [(T.s(8) + 0.3, "pop", 0.3), (T.s(8) + 0.7, "pop", 0.3), (T.s(8), T.e(8), "room", 0.08)]
    c += [(T.s(9) + 1.3, "subscribe", 0.5), (T.s(9) + 1.5, "cheer", 0.12), (T.s(9), T.e(9), "room", 0.08)]
    return c
