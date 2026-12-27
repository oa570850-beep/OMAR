def cues(T):
    s, e = T.s, T.e
    c = [(s(1), e(1), "street", .14), (s(2), e(2), "night", .09), (s(3), e(3), "room", .06), (s(4), e(4), "street", .07),
         (s(6), e(6), "tension", .08), (s(7), e(7), "tension", .12), (s(8), e(8), "tension", .10), (s(9), e(9), "wind", .12)]
    c += [(s(1) + .1, "clang", .3), (T.line(1, 1)[0], "steps", .4), (s(2) + 1.6, "whoosh", .3), (s(3) + .2, "beeps", .18),
          (T.line(4, 0)[0] + 2.0, "win", .3), (s(5) + .2, "pop", .4), (s(5) + 1.5, "subscribe", .5),
          (s(6) + .2, "rustle", .3), (s(7) + .2, "heartbeat", .4), (T.line(8, 1)[1], "ding", .35),
          (s(9) + .1, "whoosh", .45), (T.line(9, 1)[0], "cheer", .3), (s(10) + .3, "pop", .4), (s(10) + 2.5, "subscribe", .5)]
    return c
