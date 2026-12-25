"""يكتب sfx.json: أجواء لكل لقطة + مؤثرات مناسبة + وقع الحافر متزامنًا مع النقر."""
import json
import math

from make_script import SC

BIRDS, NIGHT, ROOM, DARK = "bed_amb_birds", "bed_amb_night", "bed_room", "bed_tension"
room = {5, 6, 7, 17, 22, 23, 24, 28, 32, 33, 35, 38, 40, 41, 42, 43, 44, 48, 50, 51, 52, 53, 54, 55, 59, 60}
night = {47, 56}
dark = {12, 49, 57}
TAPS = {2: 5, 8: 7, 9: 20, 14: 20, 19: 20, 20: 20, 26: 20, 27: 4, 31: 20, 34: 20, 36: 20, 46: 20}
FX = {
    1: [["steps_wood", 0.2, .25, .5, 2.0]], 3: [["crowd_ooh", 0.3, .35]], 4: [["whoosh", 0.2, .4], ["stinger", -2.0, .3]],
    8: [["sparkle", 3.4, .3]], 10: [["pop", 0.6, .5]], 11: [["crowd_cheer", 0.2, .15, .5, 2.5]], 12: [["paper", 0.3, .45], ["paper", 1.4, .35]],
    14: [["applause", -2.5, .25]], 16: [["crowd_ooh", 0.5, .25]], 17: [["paper", 0.3, .3]], 21: [["cheer", 0.4, .2]],
    22: [["heartbeat", 0.4, .25]], 26: [["crowd_ooh", 3.0, .3]], 27: [["sparkle", 2.4, .35]], 29: [["paper", 0.4, .3]],
    30: [["stinger", 0.3, .3]], 32: [["paper", 0.3, .4], ["paper", 2.0, .3]], 34: [["heartbeat", 0.5, .2]],
    37: [["pop", 1.0, .5]], 38: [["stinger", 0.3, .35]], 42: [["tada", 0.3, .3]], 44: [["heartbeat", 0.4, .25]],
    48: [["paper", 0.4, .45]], 49: [["sparkle", 0.5, .35]], 50: [["whoosh", 0.2, .4]], 54: [["sparkle", 1.0, .3]],
    55: [["glass_clink", 0.4, .4]], 56: [["sparkle", 1.0, .25]], 60: [["notify", 0.5, .5], ["pop", 1.5, .6], ["click", 1.7, .7]],
}
out = {}
for n in range(1, len(SC) + 1):
    bed = NIGHT if n in night else ROOM if n in room else DARK if n in dark else BIRDS
    ev = [[bed, 0, {BIRDS: .4, NIGHT: .5, ROOM: .7, DARK: .6}[bed]]] + FX.get(n, [])
    for k in range(1, TAPS.get(n, 0) + 1):  # الحافر يلمس الأرض كل π/6.5 ثانية
        ev.append(["hoof", round(k * math.pi / 6.5, 2), .55, .6])
    out[str(n)] = ev
json.dump(out, open("sfx.json", "w"), indent=0)
