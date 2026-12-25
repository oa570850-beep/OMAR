"""English Short (1080x1920): the homemade balloon escape from East Germany, 1979. Told by the characters; no intro.
S entries: (0, [(speaker, line), ...], on-screen title, scene key). Run it to write script.md."""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "Two Families Sewed a Balloon in Secret… and Flew Over the Border"
HOOK_VOICE = None

VOICES = {
    "NARRATOR": ("am_michael", 0.95, 0.96, "deep"),
    "PETER": ("bm_george", 1.0, 0.98, ""),
    "DORIS": ("bf_emma", 1.0, 1.0, ""),
    "GUNTER": ("bm_daniel", 1.02, 0.97, ""),
    "PETRA": ("bf_isabella", 1.02, 1.0, ""),
    "BOY": ("af_nova", 1.05, 1.12, ""),
    "OFFICER": ("am_onyx", 0.95, 0.93, "deep"),
    "WEST COP": ("am_puck", 1.0, 1.0, ""),
}
COLORS = {"NARRATOR": "FFFFFF", "PETER": "28C4FF", "DORIS": "D0A0FF", "GUNTER": "8EE08E", "PETRA": "FFB070",
          "BOY": "F0E68C", "OFFICER": "6060FF", "WEST COP": "B0FFB0"}
NAMES = {k: k for k in VOICES}

S = [
    (0, [("PETER", "We can't drive out. We can't walk out. But maybe we can fly."),
         ("DORIS", "Fly? Peter, we don't have a plane!"),
         ("PETER", "Then we'll build a balloon.")], "EAST GERMANY", "kitchen"),
    (0, [("GUNTER", "I'll build the burner out of gas tanks."),
         ("PETRA", "And we'll sew. Every single night.")], "THE SECRET", "sew"),
    (0, [("PETER", "We're going down! Hold on!"),
         ("NARRATOR", "They landed just short of the border.")], "FIRST TRY", "crash"),
    (0, [("OFFICER", "Somebody built a balloon. Find them. Now!")], "THE HUNT", "hunt"),
    (0, [("DORIS", "Before we try again, follow the channel. It really helps us!")], "FOLLOW US", "follow"),
    (0, [("GUNTER", "Eight of us. One last chance. Light the burner!"),
         ("BOY", "Dad! The balloon is on fire!"),
         ("GUNTER", "I've got it! Hold tight!")], "LIFT OFF", "takeoff"),
    (0, [("PETRA", "A searchlight! They'll see us!"),
         ("PETER", "Higher! Give it everything!")], "SEARCHLIGHT", "searchlight"),
    (0, [("NARRATOR", "After twenty-eight minutes, the gas ran out."),
         ("DORIS", "Where are we?")], "THE LANDING", "land"),
    (0, [("PETER", "Excuse me, officer… are we in the West?"),
         ("WEST COP", "Yes, you are!"),
         ("DORIS", "We made it! We're free!")], "FREE!", "free"),
    (0, [("PETER", "Would you climb into that balloon? Tell us in the comments, and follow for more true stories.")],
     "FOLLOW FOR MORE", "end"),
]

if __name__ == "__main__":
    words = sum(len(t.split()) for s in S for _, t in s[1])
    out = [f"# {TITLE}\n\n- **Format:** vertical 9:16\n- **Words:** {words}\n"]
    for i, (_, ls, title, key) in enumerate(S, 1):
        out.append(f"\n## Scene {i} ({key})\n- **On screen:** {title}\n" + "".join(f"- **{w}:** {t}\n" for w, t in ls))
    open(os.path.join(DIR, "script.md"), "w", encoding="utf-8").write("".join(out))
    print(len(S), "scenes,", words, "words")
