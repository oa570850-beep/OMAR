"""English Short (1080x1920): the Goya theft from the National Gallery, 1961. Told by the characters; no intro.
S entries: (0, [(speaker, line), ...], on-screen title, scene key). Run it to write script.md."""
import os

DIR = os.path.dirname(os.path.abspath(__file__))
TITLE = "He Held a Stolen Masterpiece Hostage… for Free TV"
HOOK_VOICE = None

VOICES = {
    "NARRATOR": ("am_michael", 0.95, 0.96, "deep"),
    "KEMPTON": ("bm_george", 1.0, 0.95, ""),
    "SON": ("am_puck", 1.02, 1.0, ""),
    "WIFE": ("bf_emma", 1.02, 1.0, ""),
    "CURATOR": ("bm_lewis", 1.0, 1.04, ""),
    "DETECTIVE": ("am_onyx", 1.0, 0.95, "deep"),
    "JUDGE": ("am_fenrir", 0.95, 0.92, "deep"),
}
COLORS = {"NARRATOR": "FFFFFF", "KEMPTON": "28C4FF", "SON": "8EE08E", "WIFE": "D0A0FF", "CURATOR": "FFB070",
          "DETECTIVE": "F0E68C", "JUDGE": "B0B0FF"}
NAMES = {k: k for k in VOICES}

S = [
    (0, [("KEMPTON", "A hundred and forty thousand pounds? For one painting?"),
         ("WIFE", "Eat your dinner, Kempton."),
         ("KEMPTON", "Old people can't even afford a television licence!")], "ENGLAND, 1961", "kitchen"),
    (0, [("CURATOR", "Our new treasure. Goya's portrait of the Duke of Wellington.")], "LONDON", "gallery"),
    (0, [("CURATOR", "Guard! The Duke… he's gone!"),
         ("DETECTIVE", "No broken locks. This is the work of a master criminal.")], "NINETEEN DAYS LATER", "empty"),
    (0, [("KEMPTON", "Dear police. I have the Duke. Pay for old people's TV licences, and he comes home.")],
     "THE RANSOM NOTE", "letter"),
    (0, [("KEMPTON", "Before you see where he hid it, follow the channel. It really helps us!")], "FOLLOW US", "follow"),
    (0, [("NARRATOR", "For four years, the whole country searched."),
         ("WIFE", "What's that behind the wardrobe?"),
         ("KEMPTON", "Nothing, love!")], "FOUR YEARS", "bedroom"),
    (0, [("KEMPTON", "A parcel for the left luggage, please."),
         ("NARRATOR", "Inside was the missing Duke.")], "1965", "station"),
    (0, [("KEMPTON", "Good afternoon. I'm the man you're looking for."),
         ("DETECTIVE", "You? A retired bus driver?")], "HE WALKS IN", "police"),
    (0, [("JUDGE", "The jury finds you guilty… of stealing the frame!"),
         ("KEMPTON", "Just the frame?")], "THE VERDICT", "court"),
    (0, [("SON", "Dad didn't climb that window. I did."),
         ("DETECTIVE", "You're telling me this now?")], "1969", "confess"),
    (0, [("KEMPTON", "Would you go to jail for your son? Tell us in the comments, and follow for more true stories.")],
     "FOLLOW FOR MORE", "end"),
]

if __name__ == "__main__":
    words = sum(len(t.split()) for s in S for _, t in s[1])
    out = [f"# {TITLE}\n\n- **Format:** vertical 9:16\n- **Words:** {words}\n"]
    for i, (_, ls, title, key) in enumerate(S, 1):
        out.append(f"\n## Scene {i} ({key})\n- **On screen:** {title}\n" + "".join(f"- **{w}:** {t}\n" for w, t in ls))
    open(os.path.join(DIR, "script.md"), "w", encoding="utf-8").write("".join(out))
    print(len(S), "scenes,", words, "words")
