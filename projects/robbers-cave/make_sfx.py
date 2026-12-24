"""يكتب sfx.json: أجواء + مؤثر مناسب لكل لقطة."""
import json

DAY, NIGHT, ROOM, DARK = "bed_amb_birds", "bed_amb_night", "bed_room", "bed_tension"
night = {3, 5, 29, 31, 32, 35, 38, 43, 47, 60, 63, 66}
room = {6, 9, 15, 36, 37, 39, 48, 55, 56, 57, 61, 67, 68}
dark = {8, 10, 26, 34, 40}
FX = {
    1: [["truck", 0, .35, .5, 3.0], ["car_door", 3.0, .5]], 2: [["steps_wood", 0, .25, .5, 2.0]], 3: [["stinger", 0.3, .4]],
    4: [["heartbeat", 1.0, .35]], 5: [["whoosh", 0.1, .5], ["stinger", -2.5, .3]], 6: [["paper", 0.2, .35]],
    7: [["crowd_ooh", 0.5, .3]], 8: [["stinger", 0.2, .3]], 9: [["heartbeat", 0.3, .3]], 10: [["glass_clink", 0.2, .4]],
    11: [["whoosh", 0.2, .4]], 12: [["creak_horror", 0.6, .25]], 13: [["pops", 0.2, .4]], 14: [["pop", .4, .6], ["pop", 1.2, .6], ["pop", 2.0, .6]],
    15: [["pop", 0.5, .6]], 16: [["paper", 0.3, .35]], 17: [["paper", 0.3, .4]], 18: [["truck", 0, .35, .5, 3.5]],
    20: [["steps_wood", 1.0, .25, .5, 2.0]], 21: [["crowd_cheer", 0.3, .2, .5, 2.5]], 22: [["cheer", 0.3, .25]],
    23: [["whoosh", 0.2, .4]], 24: [["crowd_ooh", 0.3, .45], ["stinger", 1.0, .25]], 25: [["crowd_cheer", 0.3, .3]],
    26: [["tada", 0.2, .4], ["sparkle", 2.0, .35]], 27: [["applause", 0.3, .2, .5, 2.5]], 28: [["crowd_ooh", 0.5, .4]],
    29: [["crowd_ooh", 1.5, .4], ["stinger", -2.5, .45]], 30: [["stinger", 0.4, .35]],
    31: [["planks", 0.8, .45], ["crumple", 2.2, .45], ["planks", 3.8, .35]], 32: [["steps_concrete", 0.2, .4], ["planks", -2.0, .3]],
    33: [["crowd_ooh", 0.2, .35]], 34: [["glass_clink", 0.3, .4]], 35: [["heartbeat", 0.4, .3]],
    36: [["pops", 0.3, .2]], 37: [["planks", 0.5, .35], ["crowd_ooh", 0.3, .4], ["crumple", 2.0, .5]],
    38: [["whoosh", 0.1, .5], ["impact", 0.8, .35], ["impact", 2.0, .3], ["impact", 3.2, .3]], 39: [["pop", 0.5, .5]],
    40: [["impact", 0.3, .35]], 41: [["whoosh", 0.2, .35]], 42: [["stinger", 0.2, .4]], 43: [["gate", 0.5, .25, .5, 1.5]],
    44: [["steps_wood", 0.2, .3, .5, 3.0]], 45: [["gate", 0.8, .25, .5, 1.5], ["hammer2", 3.0, .4]],
    46: [["crowd_cheer", 0.4, .45]], 47: [["crowd_ooh", 0.3, .3]], 48: [["sparkle", 0.3, .35]],
    49: [["keys", 0.8, .4, .5, 2.0]], 50: [["car_idle", 0, .25, .5, 2.0], ["stinger", 0.5, .3]], 51: [["sparkle", 1.5, .35]],
    52: [["steps_concrete", 0.3, .4], ["truck", 2.0, .35, .5, 3.0], ["crowd_cheer", -2.5, .45]],
    53: [["cheer", 0.5, .3]], 54: [["truck", 0, .3, .5, 3.0]], 55: [["glass_clink", 0.6, .45], ["applause", -2.5, .2]],
    56: [["paper", 0.3, .4], ["stinger", -2.0, .25]], 57: [["paper", 0.2, .45], ["paper", 2.5, .3]], 58: [["impact", 0.3, .4]],
    59: [["sparkle", 0.8, .25]], 60: [["planks", 1.0, .4], ["stinger", 2.0, .25]], 61: [["crowd_ooh", 0.3, .2]],
    62: [["impact", 0.3, .35]], 63: [["heartbeat", 0.5, .3]], 64: [["whoosh", 0.2, .4]], 65: [["sparkle", 0.5, .3]],
    66: [["sparkle", 1.0, .25]], 67: [["pop", 1.0, .5]], 68: [["notify", 0.5, .5], ["pop", 1.5, .6], ["click", 1.7, .7]],
}
out = {}
for n in range(1, 69):
    bed = NIGHT if n in night else ROOM if n in room else DARK if n in dark else DAY
    gain = {DAY: .45, NIGHT: .5, ROOM: .8, DARK: .7}[bed]
    out[str(n)] = [[bed, 0, gain]] + FX.get(n, [])
json.dump(out, open("sfx.json", "w"), indent=0)
