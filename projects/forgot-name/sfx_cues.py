"""Sound effects for each shot (rendered by ../en-long-common/sfx.py)."""


def cues(T):
    d = T.durs
    c = [(T.s(1), T.e(1), "crowd", 0.1), (T.s(1) + 0.5, "pop", 0.3), (T.s(1) + d[0] * 0.55, "mystery", 0.3)]
    c += [(T.s(2), T.e(2), "crowd", 0.08), (T.s(2) + d[1] * 0.4, "pop", 0.3)]
    c += [(T.s(3) + 0.1, "pop", 0.3)] + [(T.s(3) + d[2] * 0.45 + 0.3 * k, "pop", 0.2) for k in range(3)]
    c += [(T.s(4), T.e(4), "room", 0.1), (T.s(4) + d[3] * 0.3, "pop", 0.3), (T.s(4) + d[3] * 0.45, "ding", 0.3), (T.s(4) + d[3] * 0.6, "pop", 0.3)]
    c += [(T.s(5), "pop", 0.35), (T.s(5) + d[4] * 0.4, "ding", 0.25), (T.s(5), T.e(5), "crowd", 0.07)]
    c += [(T.s(6), "pop", 0.35), (T.s(6) + d[5] * 0.35, "whoosh", 0.25), (T.s(6) + d[5] * 0.6, "win", 0.3)]
    c += [(T.s(7), "pop", 0.35), (T.s(7) + d[6] * 0.35, "pop", 0.3), (T.s(7), T.e(7), "street", 0.1)]
    c += [(T.s(8) + 0.3, "pop", 0.3), (T.s(8) + 0.7, "pop", 0.3), (T.s(8), T.e(8), "room", 0.08)]
    c += [(T.s(9) + 1.3, "subscribe", 0.5), (T.s(9) + 1.5, "cheer", 0.12), (T.s(9), T.e(9), "room", 0.08)]
    return c
