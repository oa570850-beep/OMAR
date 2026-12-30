"""مؤثرات كل لقطة (ينفّذها ../en-long-common/sfx.py)."""


def cues(T):
    d = T.durs
    c = [(T.s(1), T.e(1), "room", 0.1)] + [(T.s(1) + 0.3 + 0.52 * k, "click", 0.35) for k in range(int((d[0] - 0.5) / 0.52))]
    c += [(T.s(2) + d[1] * 0.3, "crack", 0.35), (T.s(2) + d[1] * 0.4, "pop", 0.3)]
    c += [(T.s(3), T.e(3), "wind", 0.1), (T.s(3) + 0.3, "mystery", 0.3)]
    c += [(T.s(4) + 0.2, "heartbeat", 0.25), (T.s(4) + d[3] * 0.55, "alarm", 0.18)]
    c += [(T.s(5) + 0.3, "drip", 0.4), (T.s(5) + d[4] * 0.35, "drip", 0.4), (T.s(5) + d[4] * 0.6, "splash", 0.3)]
    c += [(T.s(6) + 0.2, "ding", 0.3), (T.s(6) + d[5] * 0.4, "ding", 0.3), (T.s(6) + d[5] * 0.65, "creak", 0.3)]
    c += [(T.s(7) + 0.3, "pop", 0.3), (T.s(7) + 0.7, "pop", 0.3)]
    c += [(T.s(8) + 1.3, "subscribe", 0.5), (T.s(8) + 1.5, "cheer", 0.12)]
    return c
