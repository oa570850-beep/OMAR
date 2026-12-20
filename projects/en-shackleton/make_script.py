"""English Short (vertical 1080x1920): "Their Ship Sank in Antarctica… and Every Man Survived" (Shackleton, 1915-1916).
Told by the characters talking to each other (the narrator says only two short lines); no intro.
S entries: (0, [(speaker, line), ...], on-screen title, scene key in anim.py). VOICES: speaker -> (voice, speed, pitch, fx).
Run it to write script.md."""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "Their Ship Sank in Antarctica… and Every Man Survived"
HOOK_VOICE = None   # no intro

VOICES = {
    "NARRATOR": ("am_michael", 0.92, 0.96, "deep"),
    "SHACKLETON": ("bm_george", 0.92, 0.93, "deep"),   # the Boss
    "WORSLEY": ("bm_lewis", 1.0, 1.0, ""),             # the ship's captain
    "WILD": ("bm_daniel", 0.97, 0.97, ""),             # second in command
    "SAILOR": ("bm_fable", 1.05, 1.05, ""),
    "MANAGER": ("am_onyx", 0.95, 0.95, ""),            # whaling station manager
}
COLORS = {"NARRATOR": "FFFFFF", "SHACKLETON": "28C4FF", "WORSLEY": "8EE08E", "WILD": "FFB070", "SAILOR": "60B0FF",
          "MANAGER": "D0A0FF"}  # ASS BGR
NAMES = {k: k for k in VOICES}

S = [
    (0, [("SHACKLETON", "Full speed ahead, boys! We'll be the first to cross Antarctica!"),
         ("WORSLEY", "Sir… the ice is closing in around us.")],
     "ANTARCTICA, 1915", "ship"),
    (0, [("WORSLEY", "She's breaking! The ice is crushing her!"),
         ("SHACKLETON", "Everybody off the ship! Now!")],
     "CRUSHED", "crushed"),
    (0, [("SAILOR", "Our ship… is gone."),
         ("SHACKLETON", "Then we keep going. I promise you, we will all go home.")],
     "STRANDED", "sink"),
    (0, [("NARRATOR", "For months, they lived on the ice… eating penguins and seals."),
         ("SAILOR", "Penguin… again?")],
     "MONTHS ON ICE", "camp"),
    (0, [("SAILOR", "Before we see if we make it… follow the channel. It really helps us!")],
     "FOLLOW US", "follow"),
    (0, [("SHACKLETON", "Wild, keep the men alive. I'll sail for help."),
         ("WILD", "We'll be waiting, Boss."),
         ("NARRATOR", "In a tiny boat, he sailed eight hundred miles across the wildest sea on Earth.")],
     "800 MILES", "boat"),
    (0, [("WORSLEY", "We have no maps for these mountains!"),
         ("SHACKLETON", "Then we slide! Hold on tight!")],
     "THE MOUNTAINS", "mountains"),
    (0, [("MANAGER", "Who on earth are you?"),
         ("SHACKLETON", "My name is Shackleton.")],
     "SAFE AT LAST", "station"),
    (0, [("SHACKLETON", "Are you all well?"),
         ("WILD", "All safe, Boss! All well!")],
     "ALL 28 ALIVE!", "rescue"),
    (0, [("SHACKLETON", "Would you join an adventure like this? Tell us in the comments, and follow for more true stories.")],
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
