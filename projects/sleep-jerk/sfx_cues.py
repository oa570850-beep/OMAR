"""Sound effects for each shot (rendered by ../en-long-common/sfx.py)."""


def cues(T):
    d = T.durs
    c = [(T.s(1), T.e(1), "night", 0.14), (T.s(1) + d[0] * 0.55, "whoosh", 0.45), (T.s(1) + d[0] * 0.55 + 0.5, "thud", 0.35)]
    c += [(T.s(2) + 0.1 + 0.06 * k, "pop", 0.16) for k in range(10)] + [(T.s(2) + d[1] * 0.55, "ding", 0.3)]
    c += [(T.s(3), T.e(3), "heartbeat", 0.18), (T.s(3) + d[2] * 0.55, "alarm", 0.18)]
    c += [(T.s(4) + d[3] * (0.35 + 0.18 * k), "pop", 0.3) for k in range(3)] + [(T.s(4), T.e(4), "room", 0.1)]
    c += [(T.s(5), "pop", 0.35), (T.s(5) + d[4] * 0.45, "thud", 0.3), (T.s(5), T.e(5), "room", 0.1)]
    c += [(T.s(6), "pop", 0.35)] + [(T.s(6) + 0.3 + 0.5 * k, "click", 0.2) for k in range(int((d[5] - 0.8) / 0.5))]
    c += [(T.s(7), "pop", 0.35), (T.s(7), T.e(7), "night", 0.12), (T.s(7) + d[6] * 0.4, "click", 0.4)]
    c += [(T.s(8) + 0.3, "pop", 0.3), (T.s(8) + 0.7, "pop", 0.3), (T.s(8), T.e(8), "room", 0.08)]
    c += [(T.s(9) + 1.3, "subscribe", 0.5), (T.s(9) + 1.5, "cheer", 0.12), (T.s(9), T.e(9), "room", 0.08)]
    return c
