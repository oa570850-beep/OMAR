"""Sound effects for each shot (rendered by ../en-long-common/sfx.py)."""


def cues(T):
    d = T.durs
    c = [(T.s(1), T.e(1), "room", 0.12), (T.s(1) + 0.4, "whoosh", 0.2), (T.s(1) + d[0] * 0.55, "whoosh", 0.25)]
    c += [(T.s(2) + 0.1 + 0.06 * k, "pop", 0.16) for k in range(10)] + [(T.s(2) + d[1] * 0.65, "ding", 0.3)]
    c += [(T.s(3), T.e(3), "heartbeat", 0.14), (T.s(3) + 0.4, "whoosh", 0.2), (T.s(3) + 1.0, "whoosh", 0.2)]
    c += [(T.s(4) + 0.1, "pop", 0.35), (T.s(4) + d[3] * 0.45, "whoosh", 0.25), (T.s(4), T.e(4), "room", 0.1)]
    c += [(T.s(5), T.e(5), "wind", 0.14), (T.s(5) + 0.8, "mystery", 0.2)]
    c += [(T.s(6), "pop", 0.35), (T.s(6) + 0.6, "whoosh", 0.18), (T.s(6) + 2.0, "whoosh", 0.18), (T.s(6), T.e(6), "room", 0.1)]
    c += [(T.s(7), "pop", 0.35), (T.s(7) + 1.0, "ding", 0.3), (T.s(7), T.e(7), "room", 0.1)]
    c += [(T.s(8) + 0.3, "pop", 0.3), (T.s(8) + 0.7, "pop", 0.3), (T.s(8), T.e(8), "room", 0.08)]
    c += [(T.s(9) + 1.3, "subscribe", 0.5), (T.s(9) + 1.5, "cheer", 0.12), (T.s(9), T.e(9), "room", 0.08)]
    return c
