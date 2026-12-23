"""Sound effects for each shot of the Chile miners reel (rendered by ../en-long-common/sfx.py)."""


def cues(T):
    c = []
    # 1 shift: mine hum, Mario walks in, the mountain groans
    c += [(T.s(1), T.e(1), "cave", 0.22), (T.s(1), "steps", 0.35, 0.4), (T.s(1) + 2.6, "rumble", 0.45)]
    # 2 collapse: the blast, falling rock, a dark sting
    c += [(T.s(2), T.e(2), "cave", 0.18), (T.s(2) + 0.05, "boom", 0.9), (T.s(2) + 0.15, "rocks", 0.6, 0.35),
          (T.s(2) + 0.6, "rocks", 0.45, 0.7), (T.s(2) + 0.2, "tense", 0.4), (T.s(2) + 1.0, "rumble", 0.4)]
    # 3 food: quiet shelter, the tuna can, a heartbeat
    c += [(T.s(3), T.e(3), "cave", 0.2), (T.s(3) + 0.6, "pop", 0.45), (T.s(3) + 0.8, "clang", 0.12),
          (T.s(3), T.e(3), "heartbeat", 0.12)]
    # 4 drills: desert wind and three drills grinding; "nothing" sting
    c += [(T.s(4), T.e(4), "desert", 0.2), (T.s(4), T.e(4), "drill", 0.22), (T.line(4, 1)[0] - 0.2, "tense", 0.3)]
    # 5 follow: click + bell
    c += [(T.s(5) + 0.35, "subscribe", 0.5), (T.line(5, 0)[1] - 0.2, "ding", 0.25)]
    # 6 note: the drill breaks through the rock, cut to the surface: discovery and cheers
    c += [(T.s(6), T.line(6, 2)[0] - 0.4, "cave", 0.18), (T.s(6), T.s(6) + 1.0, "drill", 0.45), (T.s(6) + 0.75, "crack", 0.55),
          (T.s(6) + 0.8, "rocks", 0.35), (T.line(6, 1)[1], "rustle", 0.4), (T.line(6, 2)[0] - 0.45, "whoosh", 0.4),
          (T.line(6, 2)[0] - 0.4, T.e(6), "desert", 0.18), (T.line(6, 2)[0] - 0.3, "win", 0.5), (T.line(6, 2)[0], "cheer", 0.25)]
    # 7 wait: supply tubes slide down the pipe, items pop in, football on the little TV
    c += [(T.s(7), T.e(7), "cave", 0.18)]
    k = 0
    while 2.0 * k + 0.2 < T.durs[6]:
        c.append((T.s(7) + 2.0 * k + 0.3, "whoosh", 0.25))
        k += 1
    c += [(T.s(7) + 0.8 + 0.9 * j, "pop", 0.35) for j in range(3)] + [(T.s(7) + 1.0, "cheer", 0.08, 0.8)]
    # 8 capsule: crowd at night, the winch, Mario steps in
    c += [(T.s(8), T.e(8), "crowd", 0.12), (T.s(8), T.e(8), "night", 0.15), (T.s(8) + 0.3, "clang", 0.25),
          (T.line(8, 1)[0], "steps", 0.3, 0.3)]
    # 9 out: winch hauling, cheers when the last man comes out
    last = T.line(9, 1)[0] - 0.3
    c += [(T.s(9), T.e(9), "crowd", 0.1), (T.s(9), last, "winch", 0.14), (last, "win", 0.6), (last, "cheer", 0.5),
          (last + 1.5, "cheer", 0.35)]
    # 10 end: click + bell, typing comments
    c += [(T.s(10) + 0.35, "subscribe", 0.5), (T.s(10) + 1.2, "pop", 0.3), (T.s(10) + 1.6, "pop", 0.3), (T.s(10), T.e(10), "room", 0.08)]
    return c
