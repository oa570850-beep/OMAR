"""Sound effects for each shot of the Great Train Robbery reel (rendered by ../en-long-common/sfx.py)."""


def cues(T):
    c = []
    # 1 plan: room tone with a ticking clock, the prize lands
    c += [(T.s(1), T.e(1), "room", 0.18), (T.s(1) + 0.8, "cash", 0.45), (T.line(1, 1)[0], "pop", 0.25)]
    # 2 signal: night, a train coming, glove over the green light, battery on the red, brakes
    stop = T.line(2, 1)[0] - 0.4
    c += [(T.s(2), T.e(2), "night", 0.16), (T.s(2), stop + 1.0, "train", 0.3), (T.s(2) + 0.2, "horn", 0.25, 0.8),
          (T.s(2) + 0.6, "rustle", 0.4, 0.3), (T.s(2) + 1.2, "click", 0.5, 0.3), (T.s(2) + 1.6, "ding", 0.2, 0.3),
          (stop, "screech", 0.45, 0.7), (stop + 1.8, "tense", 0.3)]
    # 3 driver: the engine idling, a masked man walks in
    c += [(T.s(3), T.e(3), "engine", 0.2), (T.s(3), "steps", 0.35, 0.3), (T.s(3) + 0.3, "tense", 0.35),
          (T.line(3, 1)[0] + 0.5, "thud", 0.3)]
    # 4 bags: a chain passing mail bags, a ticking watch
    c += [(T.s(4), T.e(4), "night", 0.14)]
    k = 0
    while k * 0.77 < T.durs[3] - 0.4:
        c += [(T.s(4) + 0.2 + k * 0.77, "rustle", 0.3, 0.4 + 0.2 * (k % 2)), (T.s(4) + 0.5 + k * 0.77, "thud", 0.18)]
        k += 1
    c += [(T.line(4, 1)[0], T.e(4), "heartbeat", 0.15), (T.line(4, 1)[0], "click", 0.3)]
    # 5 follow: click + bell
    c += [(T.s(5) + 0.35, "subscribe", 0.5), (T.line(5, 0)[1] - 0.2, "ding", 0.25)]
    # 6 farm: dice and paper money on the Monopoly board, ka-ching for Mayfair
    b = T.line(6, 1)[0]
    c += [(T.s(6), T.e(6), "room", 0.16), (T.s(6) + 0.6, "dice", 0.45), (T.s(6) + 2.4, "dice", 0.35), (T.s(6) + 1.2, "rustle", 0.35),
          (b, "rustle", 0.45), (b + 0.6, "cash", 0.5)]
    # 7 leave: night, the truck engine, bags thrown in; the fatal mistake
    c += [(T.s(7), T.e(7), "night", 0.14), (T.s(7), T.e(7), "engine", 0.14), (T.s(7) + 0.3, "thud", 0.25),
          (T.s(7) + 0.9, "thud", 0.2), (T.line(7, 1)[0] - 0.1, "pop", 0.3), (T.line(7, 1)[1] - 0.3, "tense", 0.45)]
    # 8 clues: the detective searches, finds two fingerprints
    c += [(T.s(8), T.e(8), "room", 0.16), (T.s(8) + 0.25, "mystery", 0.45), (T.s(8) + 1.0, "ding", 0.3),
          (T.s(8) + 0.33 + 0.6 * (T.line(8, 0)[1] - T.line(8, 0)[0]), "ding", 0.35), (T.s(8), "steps", 0.2, 0.3)]
    # 9 arrest: the cell door slams, thirty years
    c += [(T.s(9) + 0.05, "cell", 0.6), (T.s(9) + 0.6, "boom", 0.25), (T.s(9) + 0.6, "tense", 0.45),
          (T.line(9, 1)[1], "clang", 0.25)]
    # 10 end: click + bell, comments
    c += [(T.s(10) + 0.35, "subscribe", 0.5), (T.s(10) + 1.2, "pop", 0.3), (T.s(10) + 1.6, "pop", 0.3), (T.s(10), T.e(10), "room", 0.08)]
    return c
