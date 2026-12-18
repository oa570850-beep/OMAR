"""English Short: "The $100M Diamond Heist Foiled by Half a Sandwich" (vertical 1080x1920).
Each entry of S: (narration, on-screen title, scene description). Scenes reuse the drawings of ../diamond-heist.
Run it to write script.md and voiceover.md."""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "They Stole $100 Million in Diamonds… and Got Caught Because of a Sandwich"
HOOK_BIG = ("$100M HEIST", "FOILED BY A SANDWICH")
HOOK_VOICE = "A hundred million dollars in diamonds… and the thieves got caught because of half a sandwich."
HOOK_DESC = "An open vault glittering with diamonds, and a half-eaten sandwich under a spotlight."

S = [
    ("Before we start, follow the channel. It really helps us make more stories like this.",
     "FOLLOW US", "Sami waves at the viewer and points to the follow button."),
    ("Antwerp, Belgium. The diamond capital of the world. Deep under its diamond center sits a vault they called impossible to break into.",
     "ANTWERP, BELGIUM", "The diamond center building, with a huge round vault door in the basement below."),
    ("Ten layers of security: cameras, heat sensors, motion detectors, and a lock with millions of combinations.",
     "10 LAYERS OF SECURITY", "The vault door surrounded by icons: camera, thermometer, radar, lock."),
    ("But an Italian man named Leonardo Notarbartolo rented an office in the same building, and for two years, pretended to be a diamond dealer.",
     "THE FAKE DEALER", "Leonardo in a sharp suit holding a briefcase, smiling at the guard."),
    ("The whole time, he was quietly studying everything: the guards, the doors, even where the key was kept.",
     "2 YEARS OF PLANNING", "Leonardo drawing a floor plan of the building, pins and photos around it."),
    ("Then, one weekend in February 2003, he and his crew slipped into the basement… and beat the sensors, one by one.",
     "THE NIGHT OF THE HEIST", "Four thieves in black with flashlights going down the stairs."),
    ("They opened more than a hundred safe deposit boxes, and walked out with loot worth around a hundred million dollars… without a single alarm.",
     "$100 MILLION", "Open deposit boxes, diamonds pouring into bags."),
    ("A perfect plan. But on the way out, they panicked, and dumped a bag of trash in a small forest by the highway.",
     "ONE SMALL MISTAKE", "A car on a night road, a trash bag thrown between the trees."),
    ("The landowner found it. Inside were papers from the diamond center… and a half-eaten salami sandwich.",
     "HALF A SANDWICH", "An old man opens the bag in surprise; a bitten sandwich shines."),
    ("The police traced it all back to Leonardo, and he got ten years in prison. But the diamonds? They have never been found.",
     "STILL MISSING", "Leonardo behind bars, a golden question mark above a diamond."),
    ("Where do you think the diamonds are? Tell me in the comments, and follow for more unbelievable true stories.",
     "FOLLOW FOR MORE", "Sami waves at the viewer, follow button and comment bubbles."),
]

if __name__ == "__main__":
    words = sum(len(s[0].split()) for s in S) + len(HOOK_VOICE.split())
    out = [f"# {TITLE}\n\n- **Format:** YouTube Shorts / TikTok / Reels, vertical 9:16 (1080x1920)\n",
           f"- **Scenes:** {len(S)} + hook\n- **Words:** {words} (about {round(words / 2.6)} s)\n\n",
           f"## Hook\n- **Big text:** {HOOK_BIG[0]} | {HOOK_BIG[1]}\n- **Voice:** {HOOK_VOICE}\n- **Scene:** {HOOK_DESC}\n"]
    for i, (narr, title, desc) in enumerate(S, 1):
        out.append(f"\n## Scene {i}\n- **Voice:** {narr}\n- **On screen:** {title}\n- **Scene:** {desc}\n")
    open(os.path.join(DIR, "script.md"), "w", encoding="utf-8").write("".join(out))
    open(os.path.join(DIR, "voiceover.md"), "w", encoding="utf-8").write(
        "# Voiceover\n\nWarm, curious male storyteller, US English, slightly fast (Shorts pace). "
        "Excited on the hook, friendly on the follow line, slower and lower on each reveal (…), smiling on the last line.\n\n"
        "```\n" + HOOK_VOICE + "\n\n" + "\n".join(s[0] for s in S) + "\n```\n")
    print(len(S), "scenes,", words, "words")
