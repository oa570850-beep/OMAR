"""English Short (vertical 1080x1920): The Great Train Robbery, England (1963).
Told by the characters talking to each other (the narrator says only a line or two); no intro.
S entries: (0, [(speaker, line), ...], on-screen title, scene key in anim.py). VOICES: speaker -> (voice, speed, pitch, fx).
Run it to write script.md."""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "They Stopped a Train With a Glove… and Stole Millions"
HOOK_VOICE = None   # no intro

VOICES = {
    "NARRATOR": ("am_michael", 0.92, 0.96, "deep"),
    "BRUCE": ("bm_george", 0.95, 0.95, ""),       # Bruce Reynolds, the leader
    "BUSTER": ("bm_lewis", 1.05, 1.03, ""),       # Buster Edwards
    "ROGER": ("bm_daniel", 1.0, 1.0, ""),         # Roger Cordrey, the signal man
    "DRIVER": ("bm_fable", 0.95, 0.96, ""),       # the train driver
    "DETECTIVE": ("am_fenrir", 0.93, 0.93, "deep"),
}
COLORS = {"NARRATOR": "FFFFFF", "BRUCE": "28C4FF", "BUSTER": "8EE08E", "ROGER": "FFB070", "DRIVER": "D0A0FF",
          "DETECTIVE": "6060FF"}  # ASS BGR
NAMES = {k: k for k in VOICES}

S = [
    (0, [("BRUCE", "Tonight, the mail train carries millions in cash. We're stopping it."),
         ("BUSTER", "Stop a train? How?")],
     "ENGLAND, 1963", "plan"),
    (0, [("ROGER", "A glove over the green light… and a battery for the red one."),
         ("BUSTER", "Look! It's stopping!")],
     "THE FAKE RED LIGHT", "signal"),
    (0, [("DRIVER", "Who are you? What's going on?"),
         ("BRUCE", "Move the train to the bridge. Now!")],
     "THE DRIVER", "driver"),
    (0, [("BUSTER", "Bags of money everywhere! Make a chain!"),
         ("BRUCE", "Thirty minutes. Then we're gone.")],
     "120 BAGS", "bags"),
    (0, [("BUSTER", "Will we get away with it? Follow the channel to find out… it really helps us!")],
     "FOLLOW US", "follow"),
    (0, [("NARRATOR", "They hid at a farm… and played Monopoly with real money."),
         ("BUSTER", "I'll buy Mayfair… with real cash!")],
     "THE FARM", "farm"),
    (0, [("BRUCE", "The police are close. We leave tonight!"),
         ("BUSTER", "Relax. A friend will come and burn everything.")],
     "THE MISTAKE", "leave"),
    (0, [("DETECTIVE", "Nobody burned this farm. Fingerprints on the Monopoly board… and on the ketchup bottle!")],
     "FINGERPRINTS", "clues"),
    (0, [("NARRATOR", "Most of the gang were caught… and got thirty years in prison."),
         ("DETECTIVE", "Game over, lads.")],
     "CAUGHT", "arrest"),
    (0, [("BRUCE", "Would you play Monopoly with the money? Tell us in the comments, and follow for more true stories.")],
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
