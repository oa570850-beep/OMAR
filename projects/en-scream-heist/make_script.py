"""English Short (vertical 1080x1920): "They Stole The Scream… and Left a Rude Note" (Oslo, 1994).
Told by the narrator, with short lines spoken by the characters themselves (one Kokoro voice each).
S entries: (0, [(speaker, line), ...], on-screen title, scene key in anim.py). VOICES: speaker -> (voice, speed, pitch, fx).
Run it to write script.md."""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "They Stole The Scream in 50 Seconds… and Left a Rude Note"
HOOK_BIG = ("THEY STOLE", "THE SCREAM!")
HOOK_VOICE = ("NARRATOR", "They stole The Scream!")
HOOK_SCENE = ("fifty", 0.55)

VOICES = {
    "NARRATOR": ("am_michael", 0.92, 0.96, "deep"),
    "THIEF": ("am_fenrir", 1.0, 0.97, ""),
    "PARTNER": ("am_puck", 1.05, 1.03, ""),
    "GUARD": ("am_eric", 0.98, 1.0, ""),
    "BUYER": ("bm_daniel", 0.95, 0.98, ""),     # British detective posing as a museum buyer
}
COLORS = {"NARRATOR": "FFFFFF", "THIEF": "28C4FF", "PARTNER": "8EE08E", "GUARD": "FFB070", "BUYER": "8080FF"}  # ASS BGR
NAMES = {"NARRATOR": "", "THIEF": "THIEF", "PARTNER": "PARTNER", "GUARD": "GUARD", "BUYER": "BUYER"}

N = "NARRATOR"
S = [
    (0, [(N, "Norway, 1994. The whole world was watching the Winter Olympics.")],
     "NORWAY, 1994", "olympics"),
    (0, [(N, "But two men in Oslo were watching something else… The Scream, one of the most famous paintings on Earth.")],
     "THE SCREAM", "museum"),
    (0, [(N, "At dawn, they leaned a ladder against the museum window."),
         ("PARTNER", "Go! Up, up!")],
     "THE LADDER", "ladder"),
    (0, [(N, "They broke the glass, cut the wires, and climbed down with the painting… in just fifty seconds!")],
     "50 SECONDS", "fifty"),
    (0, [(N, "But before we see what happened next, follow the channel. It really helps us.")],
     "FOLLOW US", "follow"),
    (0, [(N, "Inside, the alarm rang… but the guard didn't believe it."),
         ("GUARD", "Again? It must be a mistake.")],
     "ALARM", "alarm"),
    (0, [(N, "And on the empty wall, the thieves left a note."),
         ("THIEF", "Thanks for the poor security!")],
     "A RUDE NOTE", "note"),
    (0, [(N, "Months later, a rich buyer from an American museum came to pay for it."),
         ("BUYER", "I have the cash. Show me the painting."),
         ("THIEF", "Deal!")],
     "THE BUYER", "buyer"),
    (0, [(N, "But the buyer was a British detective… in disguise!"),
         ("BUYER", "Surprise! Police!")],
     "UNDERCOVER", "undercover"),
    (0, [(N, "And The Scream went back home… safe and sound.")],
     "BACK HOME", "home"),
    (0, [(N, "Would you have caught them? Tell me in the comments, and follow for more true stories.")],
     "FOLLOW FOR MORE", "end"),
]

if __name__ == "__main__":
    words = sum(len(t.split()) for s in S for _, t in s[1]) + len(HOOK_VOICE[1].split())
    out = [f"# {TITLE}\n\n- **Format:** YouTube Shorts / TikTok / Reels, vertical 9:16 (1080x1920)\n",
           f"- **Scenes:** {len(S)} + hook\n- **Words:** {words}\n- **Voices:** "
           + ", ".join(f"{k} = {v[0]}" for k, v in VOICES.items()) + "\n\n",
           f"## Hook\n- **Big text:** {HOOK_BIG[0]} | {HOOK_BIG[1]}\n- **{HOOK_VOICE[0]}:** {HOOK_VOICE[1]}\n"]
    for i, (_, ls, title, key) in enumerate(S, 1):
        out.append(f"\n## Scene {i} ({key})\n- **On screen:** {title}\n" + "".join(f"- **{w}:** {t}\n" for w, t in ls))
    open(os.path.join(DIR, "script.md"), "w", encoding="utf-8").write("".join(out))
    print(len(S), "scenes,", words, "words")
