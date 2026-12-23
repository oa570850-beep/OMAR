"""Sound effects for each shot of the earworm reel (rendered by ../en-long-common/sfx.py)."""


def cues(T):
    c = []
    # 1 song: the catchy tune loops, the clock ticks the hours away
    c += [(T.s(1), T.e(1), "room", 0.12), (T.s(1), T.e(1), "tune", 0.22), (T.s(1) + 0.1, "pop", 0.3)]
    # 2 worm: the worm dances to the tune; nine people out of ten pop in
    c += [(T.s(2), T.e(2), "tune", 0.18)]
    t9 = T.s(2) + 0.45 * T.durs[1]
    c += [(t9 + 0.08 * k, "pop", 0.22, 0.2 + 0.06 * k) for k in range(10)] + [(t9 + 0.9, "ding", 0.3)]
    # 3 loop: the unfinished tune, again and again
    c += [(T.s(3), T.e(3), "tune_cut", 0.22), (T.s(3) + 0.5, "mystery", 0.3)]
    # 4 push: Sami pushes the notes away, they come back stronger
    k = 0
    while 1.6 * k < T.durs[3]:
        c += [(T.s(4) + 1.6 * k, "whoosh", 0.3), (T.s(4) + 1.6 * k + 0.8, "thud", 0.35)]
        k += 1
    c += [(T.s(4), T.e(4), "tune", 0.16)]
    # 5 gum: tip one, chewing, the tune fades away
    c += [(T.s(5), "pop", 0.35), (T.s(5), T.s(5) + 2.0, "tune", 0.16), (T.s(5), T.e(5), "chew", 0.2), (T.s(5) + 1.5, "ding", 0.25)]
    # 6 jaw: the jaw keeps the brain busy
    c += [(T.s(6), T.e(6), "chew", 0.22), (T.s(6) + 0.8, "pop", 0.35), (T.s(6) + 0.85, "thud", 0.25)]
    # 7 finish: tip two, the tune plays to its end, relief
    c += [(T.s(7), "pop", 0.35), (T.s(7) + 0.3, T.e(7) - 1.2, "tune", 0.2), (T.e(7) - 1.2, "win", 0.45)]
    # 8 puzzle: tip three, a pencil fills the crossword
    c += [(T.s(8), "pop", 0.35), (T.s(8) + 0.3, T.e(8) - 0.4, "scribble", 0.25), (T.s(8), T.e(8), "room", 0.1)]
    # 9 comment: typing bubbles
    c += [(T.s(9) + 0.3, "pop", 0.3), (T.s(9) + 0.7, "pop", 0.3), (T.s(9), T.e(9), "room", 0.08)]
    # 10 follow: click on the follow button, bell, little cheer
    c += [(T.s(10) + 1.3, "subscribe", 0.5), (T.s(10) + 1.5, "cheer", 0.12), (T.s(10), T.e(10), "room", 0.08)]
    return c
