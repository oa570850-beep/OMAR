"""English Short (vertical 1080x1920): Four students steal the Stone of Destiny from Westminster Abbey (1950).
Told by the characters talking to each other (the narrator says only a line or two); no intro.
S entries: (0, [(speaker, line), ...], on-screen title, scene key in anim.py). VOICES: speaker -> (voice, speed, pitch, fx).
Run it to write script.md."""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "Students Stole a 152 kg Stone From Westminster Abbey… on Christmas"
HOOK_VOICE = None   # no intro

VOICES = {
    "NARRATOR": ("am_michael", 0.92, 0.96, "deep"),
    "IAN": ("bm_daniel", 1.0, 1.0, ""),          # Ian Hamilton, the leader
    "KAY": ("bf_emma", 1.0, 1.0, ""),            # Kay Matheson, the driver
    "GAVIN": ("bm_lewis", 1.0, 1.0, ""),
    "ALAN": ("bm_fable", 1.05, 1.04, ""),
    "WATCHMAN": ("bm_george", 0.9, 0.92, "deep"),
    "POLICEMAN": ("am_onyx", 0.95, 0.97, ""),
    "NEWSBOY": ("am_puck", 1.1, 1.12, ""),
}
COLORS = {"NARRATOR": "FFFFFF", "IAN": "28C4FF", "KAY": "D0A0FF", "GAVIN": "8EE08E", "ALAN": "FFB070", "WATCHMAN": "E0C080",
          "POLICEMAN": "6060FF", "NEWSBOY": "60B0FF"}  # ASS BGR
NAMES = {k: k for k in VOICES}

S = [
    (0, [("IAN", "This Christmas, we bring the Stone of Destiny back to Scotland."),
         ("KAY", "From Westminster Abbey? Ian, you're mad!")],
     "GLASGOW, 1950", "plan"),
    (0, [("WATCHMAN", "Hey! What are you doing in here? The abbey is closed!"),
         ("IAN", "Oh… I got locked in by mistake!"),
         ("WATCHMAN", "Off you go then, lad. Merry Christmas.")],
     "PLAN A FAILS", "hide"),
    (0, [("NARRATOR", "Two nights later, on Christmas Eve, they came back… and broke in."),
         ("GAVIN", "Quick! The door is open!")],
     "CHRISTMAS EVE", "breakin"),
    (0, [("ALAN", "Pull! It weighs as much as two men!"),
         ("GAVIN", "Oh no… it broke in two!")],
     "152 KILOS", "drag"),
    (0, [("KAY", "Will we get away? Follow the channel to see… it really helps us!")],
     "FOLLOW US", "follow"),
    (0, [("IAN", "My car keys! I dropped them somewhere in the dark!"),
         ("IAN", "…Found them!")],
     "THE KEYS", "keys"),
    (0, [("POLICEMAN", "What are you two doing here at this hour?"),
         ("KAY", "Just a little Christmas romance, officer!"),
         ("POLICEMAN", "Off you go then.")],
     "THE POLICEMAN", "cop"),
    (0, [("NEWSBOY", "Stone stolen from Westminster Abbey! The border to Scotland is closed!")],
     "BORDER CLOSED", "news"),
    (0, [("NARRATOR", "Four months later, the stone turned up in a Scottish abbey… wrapped in a Scottish flag.")],
     "FOUND!", "arbroath"),
    (0, [("IAN", "So… thieves or heroes? Tell us in the comments, and follow for more true stories.")],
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
