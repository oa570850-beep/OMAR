"""مؤثرات كل لقطة (ينفّذها ../en-long-common/sfx.py)."""


def cues(T):
    d = T.durs
    c = []
    c += [(T.s(1), T.e(1), "room", 0.08), (T.s(1) + d[0] * 0.5, "engine", 0.25), (T.s(1) + d[0] * 0.55, "heartbeat", 0.25)]
    c += [(T.s(2) + 0.3, "splash", 0.2), (T.s(2) + d[1] * 0.4, "drip", 0.35)]
    c += [(T.s(3) + 0.2, "whoosh", 0.35), (T.s(3) + d[2] * 0.5, "ding", 0.25)]
    c += [(T.s(4) + 0.2, "engine", 0.22), (T.s(4) + d[3] * 0.55, "drip", 0.35)]
    c += [(T.s(5) + 0.1 + 0.5 * k, "click", 0.3) for k in range(int(d[4] / 0.5))]
    c += [(T.s(6) + d[5] * 0.35, "pop", 0.3), (T.s(6) + d[5] * 0.65, "ding", 0.3)]
    c += [(T.s(7) + 0.3, "pop", 0.3), (T.s(7) + 0.7, "pop", 0.3)]
    c += [(T.s(8) + 1.3, "subscribe", 0.5), (T.s(8) + 1.5, "cheer", 0.12)]
    return c
