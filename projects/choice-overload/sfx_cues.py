"""Sound effects for each shot of the choice-overload reel (rendered by ../en-long-common/sfx.py)."""


def cues(T):
    c = []
    # 1 menu: restaurant murmur, pages turning
    c += [(T.s(1), T.e(1), "crowd", 0.1), (T.s(1) + 0.1, "pop", 0.3)]
    k = 0
    while 1.1 * k < T.durs[0]:
        c.append((T.s(1) + 1.1 * k, "rustle", 0.3))
        k += 1
    # 2 movie: scrolling clicks, then he falls asleep
    c += [(T.s(2), T.e(2), "room", 0.1)] + [(T.s(2) + 0.45 * j, "click", 0.25) for j in range(int(T.durs[1] * 0.62 / 0.45))]
    c += [(T.s(2) + T.durs[1] * 0.62, "pop", 0.2)]
    # 3 overload: options pile up, the brain overheats
    c += [(T.s(3) + 0.25 * j, "pop", 0.15, 0.2 + 0.03 * j) for j in range(int(T.durs[2] * 0.7 / 0.25))]
    c += [(T.s(3) + T.durs[2] * 0.6, "alarm", 0.18), (T.s(3) + T.durs[2] * 0.6, "tense", 0.3)]
    # 4 jam24: jars pop onto the shelf, few buy
    c += [(T.s(4), T.e(4), "crowd", 0.08)] + [(T.s(4) + 0.1 + 0.03 * j, "pop", 0.12) for j in range(0, 24, 3)]
    c += [(T.s(4) + T.durs[3] * 0.55, "tense", 0.3)]
    # 5 jam6: six jars, many buy, ten times
    c += [(T.s(5), T.e(5), "crowd", 0.08)] + [(T.s(5) + 0.1 + 0.03 * j, "pop", 0.2) for j in range(6)]
    c += [(T.s(5) + T.durs[4] * 0.25, "cash", 0.35), (T.s(5) + T.durs[4] * 0.6, "win", 0.4)]
    # 6 three: tip one, crossing out options
    c += [(T.s(6), "pop", 0.35), (T.s(6) + 0.6, T.s(6) + 0.6 + T.durs[5] * 0.6, "scribble", 0.22), (T.s(6) + T.durs[5] * 0.75, "ding", 0.3)]
    # 7 timer: tip two, the clock ticks down, decided
    c += [(T.s(7), "pop", 0.35), (T.s(7), T.e(7) - 0.6, "room", 0.12), (T.e(7) - 0.6, "ding", 0.35)]
    # 8 good: tip three, the perfect star crossed out, good enough wins
    c += [(T.s(8), "pop", 0.35), (T.s(8) + 1.2, "thud", 0.3), (T.s(8) + 2.2, "win", 0.4)]
    # 9 comment: typing bubbles
    c += [(T.s(9) + 0.3, "pop", 0.3), (T.s(9) + 0.7, "pop", 0.3), (T.s(9), T.e(9), "room", 0.08)]
    # 10 follow: click on the follow button, bell, little cheer
    c += [(T.s(10) + 1.3, "subscribe", 0.5), (T.s(10) + 1.5, "cheer", 0.12), (T.s(10), T.e(10), "room", 0.08)]
    return c
