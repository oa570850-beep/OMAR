"""English Short (vertical 1080x1920): "Grandpas Pulled Off the Biggest Burglary in English History" (London, 2015).
Told by the characters talking to each other (the narrator says only two short lines); no intro.
S entries: (0, [(speaker, line), ...], on-screen title, scene key in anim.py). VOICES: speaker -> (voice, speed, pitch, fx).
Run it to write script.md."""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "A Gang of Grandpas Robbed a London Vault… and Got Caught Bragging"
HOOK_VOICE = None   # no intro

VOICES = {
    "NARRATOR": ("am_michael", 0.92, 0.96, "deep"),
    "BRIAN": ("bm_george", 0.88, 0.9, "deep"),   # the boss, 76
    "TERRY": ("bm_lewis", 0.95, 0.97, ""),       # 67
    "DANNY": ("bm_daniel", 1.0, 0.98, ""),       # 61, the driller
    "BASIL": ("bm_fable", 1.05, 1.05, ""),       # the young one in a red wig
    "DETECTIVE": ("bf_emma", 1.0, 1.0, ""),
}
COLORS = {"NARRATOR": "FFFFFF", "BRIAN": "28C4FF", "TERRY": "8EE08E", "DANNY": "FFB070", "BASIL": "6060FF",
          "DETECTIVE": "D0A0FF"}  # ASS BGR
NAMES = {k: k for k in VOICES}

S = [
    (0, [("BRIAN", "Lads, it's Easter. The vault will be closed for four whole days."),
         ("TERRY", "Brian, you're seventy-six!"),
         ("BRIAN", "Exactly. Nobody suspects a grandpa.")],
     "LONDON, 2015", "pub"),
    (0, [("BASIL", "I'm in! Come on, granddads, down the lift shaft!"),
         ("TERRY", "Mind my back!")],
     "THE LIFT SHAFT", "lift"),
    (0, [("DANNY", "This wall is half a meter of concrete!"),
         ("TERRY", "Then keep drilling!")],
     "DRILLING", "drill"),
    (0, [("DANNY", "It's blocked! There's a steel cabinet behind it!"),
         ("BRIAN", "That's it. I'm too old for this. I'm going home.")],
     "BLOCKED!", "cabinet"),
    (0, [("TERRY", "Wait, wait! Before we try again… follow the channel. It really helps us!")],
     "FOLLOW US", "follow"),
    (0, [("NARRATOR", "Two nights later, they came back with a bigger machine."),
         ("DANNY", "Push! It's moving!")],
     "ROUND TWO", "again"),
    (0, [("TERRY", "Look at all this gold! We're rich!"),
         ("DANNY", "Fill the bags, lads! Fill the bags!")],
     "£14 MILLION", "loot"),
    (0, [("TERRY", "Best job ever! Nobody will ever catch us!"),
         ("NARRATOR", "But the police had hidden a microphone in his car.")],
     "BUGGED", "car"),
    (0, [("DETECTIVE", "Morning, grandpa. You're under arrest!"),
         ("TERRY", "Not before my breakfast!")],
     "CAUGHT!", "arrest"),
    (0, [("BRIAN", "Would you have caught us? Tell us in the comments, and follow for more true stories.")],
     "FOLLOW FOR MORE", "end"),
]

if __name__ == "__main__":
    words = sum(len(t.split()) for s in S for _, t in s[1]) + 0
    out = [f"# {TITLE}\n\n- **Format:** YouTube Shorts / TikTok / Reels, vertical 9:16 (1080x1920)\n",
           f"- **Scenes:** {len(S)} + hook\n- **Words:** {words}\n- **Voices:** "
           + ", ".join(f"{k} = {v[0]}" for k, v in VOICES.items()) + "\n\n",
           "No intro: the reel starts straight with the story.\n"]
    for i, (_, ls, title, key) in enumerate(S, 1):
        out.append(f"\n## Scene {i} ({key})\n- **On screen:** {title}\n" + "".join(f"- **{w}:** {t}\n" for w, t in ls))
    open(os.path.join(DIR, "script.md"), "w", encoding="utf-8").write("".join(out))
    print(len(S), "scenes,", words, "words")
