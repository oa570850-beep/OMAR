"""English Short (vertical 1080x1920): "Houston, We've Had a Problem" — Apollo 13 (1970).
Told by the characters talking to each other (the narrator says only a line or two); no intro.
S entries: (0, [(speaker, line), ...], on-screen title, scene key in anim.py). VOICES: speaker -> (voice, speed, pitch, fx).
Run it to write script.md."""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "Their Spaceship Exploded on the Way to the Moon… and They Came Home"
HOOK_VOICE = None   # no intro

VOICES = {
    "NARRATOR": ("am_michael", 0.92, 0.96, "deep"),
    "LOVELL": ("am_onyx", 0.95, 0.97, ""),       # commander Jim Lovell
    "SWIGERT": ("am_liam", 1.0, 1.0, ""),        # Jack Swigert
    "HAISE": ("am_eric", 1.0, 1.02, ""),         # Fred Haise
    "HOUSTON": ("am_adam", 1.0, 1.0, "radio"),   # mission control on the radio
    "KRANZ": ("am_fenrir", 0.95, 0.93, "deep"),  # flight director Gene Kranz
    "ENGINEER": ("am_puck", 1.05, 1.03, ""),
}
COLORS = {"NARRATOR": "FFFFFF", "LOVELL": "28C4FF", "SWIGERT": "8EE08E", "HAISE": "FFB070", "HOUSTON": "E0C080",
          "KRANZ": "6060FF", "ENGINEER": "D0A0FF"}  # ASS BGR
NAMES = {k: k for k in VOICES}

S = [
    (0, [("LOVELL", "Ready, boys? Next stop… the Moon!"),
         ("HAISE", "Let's go!")],
     "APRIL 1970", "launch"),
    (0, [("SWIGERT", "Okay, Houston… we've had a problem here."),
         ("HOUSTON", "This is Houston. Say again, please?"),
         ("LOVELL", "Houston, we've had a problem.")],
     "BANG!", "bang"),
    (0, [("KRANZ", "Their oxygen is leaking into space. Forget the Moon. We are bringing them home.")],
     "FORGET THE MOON", "control"),
    (0, [("LOVELL", "Everybody into the lunar module! It's our lifeboat now."),
         ("HAISE", "It's freezing in here…")],
     "THE LIFEBOAT", "lifeboat"),
    (0, [("HAISE", "Will we make it home? Follow the channel to find out… it really helps us!")],
     "FOLLOW US", "follow"),
    (0, [("SWIGERT", "The air is going bad. We can't breathe in here much longer."),
         ("ENGINEER", "Their air filter is square… but the hole is round!")],
     "BAD AIR", "air"),
    (0, [("ENGINEER", "Tape, plastic bags and cardboard… this will work!"),
         ("HOUSTON", "Okay, Apollo 13. Grab your duct tape.")],
     "DUCT TAPE", "fix"),
    (0, [("NARRATOR", "They flew around the Moon… and turned back toward Earth."),
         ("HAISE", "Look at it… so close.")],
     "AROUND THE MOON", "moon"),
    (0, [("HOUSTON", "Apollo 13, do you read? Apollo 13?"),
         ("SWIGERT", "Okay, Joe!"),
         ("KRANZ", "They made it! They made it!")],
     "SPLASHDOWN", "splash"),
    (0, [("LOVELL", "Would you go to space after this? Tell us in the comments, and follow for more true stories.")],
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
