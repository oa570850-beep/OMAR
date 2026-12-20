"""English Short (vertical 1080x1920): "13 Trapped in a Flooded Cave… Found After 10 Days" (Thailand, 2018).
Told by the characters talking to each other (the narrator says only two short lines); no intro.
S entries: (0, [(speaker, line), ...], on-screen title, scene key in anim.py). VOICES: speaker -> (voice, speed, pitch, fx).
Run it to write script.md."""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "12 Boys Trapped in a Flooded Cave… How Did They Get Out?"
HOOK_VOICE = None   # no intro

VOICES = {
    "NARRATOR": ("am_michael", 0.92, 0.96, "deep"),
    "COACH": ("am_eric", 0.95, 1.0, ""),
    "BOY": ("am_puck", 1.05, 1.18, ""),
    "BOY2": ("am_echo", 1.05, 1.22, ""),
    "JOHN": ("bm_george", 0.95, 1.0, ""),       # British cave diver who found them
    "RICK": ("bm_lewis", 0.95, 0.97, ""),       # his diving partner
    "OFFICER": ("am_adam", 1.0, 0.97, ""),      # rescue chief outside
}
COLORS = {"NARRATOR": "FFFFFF", "COACH": "28C4FF", "BOY": "8EE08E", "BOY2": "60B0FF", "JOHN": "FFB070", "RICK": "E0C080",
          "OFFICER": "D0A0FF"}  # ASS BGR
NAMES = {k: k for k in VOICES}

S = [
    (0, [("COACH", "Okay team, one quick look inside the cave… then we go home."),
         ("BOY", "Come on, Coach! Let's go!")],
     "THAILAND, 2018", "entrance"),
    (0, [("BOY2", "Coach! The water is coming in!"),
         ("COACH", "Go deeper! Climb up! Everybody stay together!")],
     "TRAPPED", "flood"),
    (0, [("BOY", "I'm hungry… and it's so dark."),
         ("BOY2", "Coach… will anyone ever find us?"),
         ("COACH", "Sit with me. Breathe slowly. In… and out. We will be okay.")],
     "DAY 5", "ledge"),
    (0, [("NARRATOR", "Outside, the whole world was searching for them."),
         ("OFFICER", "We need the best cave divers on Earth. Now!")],
     "THE SEARCH", "search"),
    (0, [("BOY", "Will they find us? Follow the channel to see… it really helps us!")],
     "FOLLOW US", "follow"),
    (0, [("JOHN", "Hello! How many of you?"),
         ("BOY", "Thirteen!"),
         ("JOHN", "Thirteen? Brilliant!"),
         ("COACH", "Thank you! Thank you so much!")],
     "DAY 10: FOUND!", "found"),
    (0, [("RICK", "The only way out is under the water. Hours of diving."),
         ("COACH", "But the boys… they can't even swim.")],
     "THE ONLY WAY", "plan"),
    (0, [("NARRATOR", "So the divers carried them out, one by one, through the dark flooded tunnels.")],
     "ONE BY ONE", "dive"),
    (0, [("OFFICER", "That's the last one! All thirteen are out!"),
         ("BOY2", "We're free!")],
     "ALL 13 SAFE!", "out"),
    (0, [("COACH", "Could you stay calm in the dark for ten days? Tell us in the comments, and follow for more true stories.")],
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
