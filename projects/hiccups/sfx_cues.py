"""مؤثرات كل لقطة (ينفّذها ../en-long-common/sfx.py)."""


def cues(T):
    d = T.durs
    c = []
    c += [(T.s(1), T.e(1), "room", 0.1)] + [(T.s(1) + 0.05 + 1.1 * k, "pop", 0.4) for k in range(int(d[0] / 1.1))]
    c += [(T.s(2), T.e(2), "wind", 0.08), (T.s(2) + d[1] * 0.3, "ding", 0.3)]
    c += [(T.s(3) + d[2] * 0.35, "thud", 0.4), (T.s(3) + d[2] * 0.4, "whoosh", 0.35)]
    c += [(T.s(4) + d[3] * 0.3, "clang", 0.2), (T.s(4) + d[3] * 0.3 + 0.25, "pop", 0.4)]
    c += [(T.s(5) + 0.3, "chew", 0.3), (T.s(5) + d[4] * 0.45, "splash", 0.25), (T.s(5) + d[4] * 0.7, "heartbeat", 0.35)]
    c += [(T.s(6) + 0.3, "tune", 0.15), (T.s(6) + d[5] * 0.6, "ding", 0.3)]
    c += [(T.s(7) + 0.3, "pop", 0.3), (T.s(7) + 0.7, "pop", 0.3)]
    c += [(T.s(8) + 1.3, "subscribe", 0.5), (T.s(8) + 1.5, "cheer", 0.12)]
    return c
