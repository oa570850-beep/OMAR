"""English Short: "The $100M Diamond Heist Foiled by Half a Sandwich" (vertical 1080x1920).
Each entry of S: (narration, on-screen title, scene description). Scenes reuse the drawings of ../diamond-heist.
Run it to write script.md and voiceover.md."""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "They Stole $100 Million in Diamonds… and Got Caught Because of a Sandwich"
HOOK_BIG = ("$100M HEIST", "FOILED BY A SANDWICH")
HOOK_VOICE = "Caught by half a sandwich!"
HOOK_DESC = "An open vault glittering with diamonds, and a half-eaten sandwich under a spotlight."

S = [
    ("Antwerp, Belgium. Under its diamond center sits a vault called impossible to break into.",
     "ANTWERP, BELGIUM", "The diamond center building, with a huge round vault door in the basement below."),
    ("Ten layers of security: cameras, heat sensors, motion detectors, and a giant lock.",
     "10 LAYERS OF SECURITY", "The vault door surrounded by icons: camera, thermometer, radar, lock."),
    ("But a man named Leonardo Notarbartolo spent two years there, posing as a diamond dealer.",
     "THE FAKE DEALER", "Leonardo in a sharp suit holding a briefcase, smiling at the guard."),
    ("Quietly, he studied everything: the guards, the doors, even where the key was hidden.",
     "2 YEARS OF PLANNING", "Leonardo studying a floor plan of the building, pins around it."),
    ("One weekend in 2003, his crew slipped into the basement, and beat the sensors one by one.",
     "THE NIGHT OF THE HEIST", "Thieves in black with flashlights going down the stairs."),
    ("They emptied over a hundred boxes. A hundred million dollars, gone. Not a single alarm.",
     "$100 MILLION", "Open deposit boxes, diamonds glittering in a bag."),
    ("But before we see what happened next, follow the channel. It really helps us.",
     "FOLLOW US", "Sketch tips his hat and points to the subscribe button."),
    ("On the way out, they panicked, and dumped a trash bag in a small forest by the highway.",
     "ONE SMALL MISTAKE", "A car on a night road, a trash bag thrown between the trees."),
    ("A local man found it. Inside were papers from the diamond center… and a half-eaten salami sandwich.",
     "HALF A SANDWICH", "A man opens the bag in surprise; a bitten sandwich shines."),
    ("Police traced it to Leonardo. Ten years in prison. But the diamonds? Never found.",
     "STILL MISSING", "Leonardo behind bars, a golden question mark above a diamond."),
    ("Where do you think the diamonds are? Tell me in the comments, and follow for more true stories.",
     "FOLLOW FOR MORE", "Sketch tips his hat and points to the subscribe button."),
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
        "Excited on the hook, friendly on the mid-reel follow line, slower and lower on each reveal (…), smiling on the last line.\n\n"
        "```\n" + HOOK_VOICE + "\n\n" + "\n".join(s[0] for s in S) + "\n```\n")
    print(len(S), "scenes,", words, "words")
