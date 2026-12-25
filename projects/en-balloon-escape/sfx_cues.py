def cues(T):
    s, e = T.s, T.e
    c = [(s(1), e(1), "room", .06), (s(2), e(2), "room", .05), (s(3), e(3), "wind", .16), (s(4), e(4), "tension", .09),
         (s(6), e(6), "night", .09), (s(7), e(7), "wind", .12), (s(8), e(8), "night", .09), (s(9), e(9), "night", .09)]
    c += [(s(1) + .1, "mystery", .3), (T.line(1, 2)[0] + .5, "pop", .5), (s(2) + .2, "scribble", .12), (s(2) + 1.8, "winch", .2),
          (s(3) + .1, "shiver", .3), (e(3) - 1.6, "thud", .7), (s(4) + .2, "tense", .35), (e(4) - .9, "thud", .5),
          (s(5) + .2, "pop", .4), (s(5) + 1.5, "subscribe", .5), (T.line(6, 0)[1], "whoosh", .5),
          (T.line(6, 1)[0] - .2, "alarm", .12), (T.line(6, 2)[1], "whoosh", .4), (s(7) + .1, "tense", .4),
          (s(8) + .3, "steps", .15), (e(8) - 1.4, "thud", .45), (s(9) + .2, "radio", .25), (T.line(9, 2)[0], "win", .4),
          (s(10) + .3, "pop", .4), (s(10) + 2.5, "subscribe", .5)]
    return c
