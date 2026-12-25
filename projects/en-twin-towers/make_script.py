"""English Short (1080x1920): Philippe Petit's walk between the Twin Towers, 1974. Told by the characters; no intro.
S entries: (0, [(speaker, line), ...], on-screen title, scene key). Run it to write script.md."""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "He Sneaked Up the Twin Towers… and Walked Between Them on a Wire"
HOOK_VOICE = None

VOICES = {
    "NARRATOR": ("am_michael", 0.95, 0.96, "deep"),
    "PHILIPPE": ("am_puck", 1.04, 1.03, ""),
    "DENTIST": ("bm_george", 0.95, 0.95, ""),
    "FRIEND": ("am_fenrir", 1.0, 1.0, ""),
    "GUARD": ("bm_lewis", 0.95, 0.9, "deep"),
    "WOMAN": ("af_heart", 1.05, 1.02, ""),
    "OFFICER": ("am_onyx", 1.0, 0.95, "deep"),
    "PROSECUTOR": ("bf_emma", 1.0, 1.0, ""),
}
COLORS = {"NARRATOR": "FFFFFF", "PHILIPPE": "28C4FF", "DENTIST": "8EE08E", "FRIEND": "FFB070", "GUARD": "6060FF",
          "WOMAN": "D0A0FF", "OFFICER": "F0E68C", "PROSECUTOR": "B0B0FF"}
NAMES = {k: k for k in VOICES}

S = [
    (0, [("PHILIPPE", "Two giant towers in New York? One day, I'll walk between them."),
         ("DENTIST", "Monsieur, they are not even built yet!"),
         ("PHILIPPE", "Then I will wait.")], "PARIS, 1968", "dentist"),
    (0, [("FRIEND", "Philippe, the doors are guarded. How do we get to the roof?"),
         ("PHILIPPE", "Easy. We dress up as construction workers.")], "THE CREW", "plan"),
    (0, [("GUARD", "Hello? Is somebody up there?"),
         ("PHILIPPE", "Don't move. Don't even breathe.")], "THE NIGHT BEFORE", "hide"),
    (0, [("FRIEND", "How do we get a steel cable across that gap?"),
         ("PHILIPPE", "A bow, an arrow, and a fishing line!")], "ONE ARROW", "arrow"),
    (0, [("PHILIPPE", "Before I take the first step, follow the channel. It really helps us!")], "FOLLOW US", "follow"),
    (0, [("NARRATOR", "August seventh, 1974. Over thirteen hundred feet up. No net."),
         ("PHILIPPE", "Now… or never.")], "NO NET", "step"),
    (0, [("WOMAN", "Look! There's a man walking in the sky!")], "THE STREET", "street"),
    (0, [("OFFICER", "Get off that wire! Right now!"),
         ("PHILIPPE", "Come and get me, officer!"),
         ("NARRATOR", "He crossed eight times. He even lay down on it.")], "45 MINUTES", "police"),
    (0, [("PROSECUTOR", "Your punishment: a free show for the children of New York."),
         ("PHILIPPE", "With pleasure!")], "THE SENTENCE", "court"),
    (0, [("PHILIPPE", "Would you dare to take one step? Tell us in the comments, and follow for more true stories.")],
     "FOLLOW FOR MORE", "end"),
]

if __name__ == "__main__":
    words = sum(len(t.split()) for s in S for _, t in s[1])
    out = [f"# {TITLE}\n\n- **Format:** vertical 9:16\n- **Words:** {words}\n"]
    for i, (_, ls, title, key) in enumerate(S, 1):
        out.append(f"\n## Scene {i} ({key})\n- **On screen:** {title}\n" + "".join(f"- **{w}:** {t}\n" for w, t in ls))
    open(os.path.join(DIR, "script.md"), "w", encoding="utf-8").write("".join(out))
    print(len(S), "scenes,", words, "words")
