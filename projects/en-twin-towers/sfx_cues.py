def cues(T):
    s, e = T.s, T.e
    c = [(s(1), e(1), "room", .06), (s(2), e(2), "room", .05), (s(3), e(3), "tension", .10), (s(4), e(4), "night", .10),
         (s(6), e(6), "wind", .16), (s(7), e(7), "street", .10), (s(8), e(8), "wind", .12), (s(9), e(9), "room", .05)]
    c += [(s(1) + .1, "rustle", .3), (s(2) + .1, "whoosh", .3), (s(3) + .2, "steps", .35), (s(3) + 1.6, "creak", .3),
          (T.line(4, 1)[0] + 1.1, "whoosh", .6), (s(5) + .2, "pop", .4), (s(5) + 1.5, "subscribe", .5),
          (s(6) + .2, "mystery", .35), (T.line(6, 1)[0] - .2, "heartbeat", .5), (s(7) + .3, "tense", .3),
          (s(8) + .1, "whoosh", .3), (s(9) + .2, "clang", .25), (T.line(9, 1)[1], "cheer", .25),
          (s(10) + .3, "pop", .4), (s(10) + 2.5, "subscribe", .5)]
    return c
