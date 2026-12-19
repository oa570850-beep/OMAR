"""English Short (vertical 1080x1920): "Two Fake Cops Stole $500 Million of Art… and Were Never Found" (Boston, 1990).
Told by the characters talking to each other (the narrator says only two short lines); no intro.
S entries: (0, [(speaker, line), ...], on-screen title, scene key in anim.py). VOICES: speaker -> (voice, speed, pitch, fx).
Run it to write script.md."""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "Two Fake Cops Stole $500 Million of Art… and Were Never Found"
HOOK_VOICE = None   # no intro

VOICES = {
    "NARRATOR": ("am_michael", 0.92, 0.96, "deep"),
    "COP1": ("am_fenrir", 0.95, 0.95, ""),     # fake policeman with the mustache
    "COP2": ("am_puck", 1.02, 1.0, ""),        # second fake policeman
    "GUARD": ("am_liam", 1.05, 1.04, ""),      # young night guard at the desk
    "GUARD2": ("am_eric", 1.0, 0.98, ""),      # the other guard
    "DIRECTOR": ("af_sarah", 0.98, 1.0, ""),   # the museum director
}
COLORS = {"NARRATOR": "FFFFFF", "COP1": "28C4FF", "COP2": "8EE08E", "GUARD": "FFB070", "GUARD2": "E0C080",
          "DIRECTOR": "D0A0FF"}  # ASS BGR
NAMES = {k: k for k in VOICES}

S = [
    (0, [("COP2", "Ready? Just act like real cops."),
         ("COP1", "Boston Police! Open up! We got a call about a disturbance.")],
     "BOSTON, 1990", "street"),
    (0, [("GUARD", "Police? At one in the morning? The rules say never open this door…"),
         ("GUARD", "But they're cops, right? Okay… come in.")],
     "THE DOOR", "desk"),
    (0, [("COP1", "Hey, you look familiar. I think we have a warrant for your arrest."),
         ("GUARD", "Me?!"),
         ("COP2", "Step away from the desk.")],
     "A TRICK", "warrant"),
    (0, [("COP1", "Gentlemen… this is a robbery."),
         ("GUARD2", "Wait… you're not real cops?!"),
         ("COP2", "Relax. Sit down, stay quiet, and nobody gets hurt.")],
     "NOT COPS!", "cuffs"),
    (0, [("COP2", "Psst… before we steal the paintings, follow the channel. It really helps us!")],
     "FOLLOW US", "follow"),
    (0, [("COP2", "Cut it out of the frame! Quick!"),
         ("COP1", "Take the Rembrandt too!"),
         ("COP2", "Forget the frames. Just grab the art!")],
     "13 ARTWORKS", "gallery"),
    (0, [("NARRATOR", "Eighty-one minutes later, they drove away… and vanished.")],
     "81 MINUTES", "leave"),
    (0, [("DIRECTOR", "The paintings… they're gone! Only the empty frames are left!"),
         ("GUARD", "They were police… I thought they were police!"),
         ("DIRECTOR", "Call the FBI. Now!")],
     "THE NEXT MORNING", "morning"),
    (0, [("NARRATOR", "To this day, the frames still hang empty. The reward is ten million dollars.")],
     "$10,000,000", "frames"),
    (0, [("DIRECTOR", "Where do you think the paintings are? Tell us in the comments, and follow for more true stories.")],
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
