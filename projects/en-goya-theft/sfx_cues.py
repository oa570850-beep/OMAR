def cues(T):
    s, e = T.s, T.e
    c = [(s(1), e(1), "room", .06), (s(2), e(2), "room", .07), (s(3), e(3), "tension", .10), (s(4), e(4), "night", .10),
         (s(6), e(6), "room", .06), (s(7), e(7), "street", .10), (s(8), e(8), "room", .06), (s(9), e(9), "room", .06),
         (s(10), e(10), "tension", .10)]
    c += [(s(1) + .1, "rustle", .25), (s(2) + .2, "ding", .3), (s(3) + .1, "alarm", .2), (s(4) + .2, "rustle", .35),
          (s(5) + .2, "pop", .4), (s(5) + 1.5, "subscribe", .5), (T.line(6, 1)[0] - .3, "creak", .4),
          (T.line(6, 2)[0], "heartbeat", .4), (s(7) + .2, "steps", .35), (T.line(7, 1)[0], "mystery", .3),
          (s(8) + .2, "steps", .3), (s(9) + .1, "clang", .3), (s(9) + .5, "clang", .3), (s(10) + .2, "tense", .35),
          (s(11) + .3, "pop", .4), (s(11) + 2.5, "subscribe", .5)]
    return c
