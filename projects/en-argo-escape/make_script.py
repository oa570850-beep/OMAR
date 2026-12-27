"""English Short (1080x1920): the "Canadian Caper", Tehran 1980. Told by the characters; no intro.
S entries: (0, [(speaker, line), ...], on-screen title, scene key). Run it to write script.md."""
import os

DIR = os.path.dirname(os.path.abspath(__file__))
TITLE = "They Escaped Iran by Pretending to Make a Sci-Fi Movie"
HOOK_VOICE = None

VOICES = {
    "NARRATOR": ("am_michael", 0.95, 0.96, "deep"),
    "DIPLOMAT": ("af_heart", 1.04, 1.0, ""),
    "MARK": ("am_puck", 1.02, 1.0, ""),
    "TAYLOR": ("bm_george", 0.98, 0.98, ""),
    "TONY": ("am_fenrir", 0.98, 0.94, "deep"),
    "BOSS": ("bm_lewis", 0.95, 0.9, "deep"),
    "GUARD": ("am_onyx", 0.95, 0.9, "deep"),
}
COLORS = {"NARRATOR": "FFFFFF", "DIPLOMAT": "D0A0FF", "MARK": "8EE08E", "TAYLOR": "FFB070", "TONY": "28C4FF",
          "BOSS": "F0E68C", "GUARD": "6060FF"}
NAMES = {k: k for k in VOICES}

S = [
    (0, [("DIPLOMAT", "They're storming the embassy!"),
         ("MARK", "Out the back door. Go, go, go!")], "TEHRAN, 1979", "storm"),
    (0, [("TAYLOR", "You can hide in our Canadian homes. Stay away from the windows.")], "THE HIDING PLACE", "hide"),
    (0, [("BOSS", "Six Americans are trapped. How do we get them out?"),
         ("TONY", "We make a movie."),
         ("BOSS", "You do what?")], "CIA HEADQUARTERS", "cia"),
    (0, [("TONY", "A fake studio, a fake script, and a real poster. We call it Argo.")], "HOLLYWOOD", "studio"),
    (0, [("TONY", "Before we head to the airport, follow the channel. It really helps us!")], "FOLLOW US", "follow"),
    (0, [("TONY", "From now on, you're a Canadian film crew."),
         ("MARK", "I'm a diplomat. I can't act!"),
         ("TONY", "Tonight, you can. Learn your new name, and never look nervous.")], "JANUARY 1980", "lesson"),
    (0, [("GUARD", "Passports. What are you doing in Iran?"),
         ("DIPLOMAT", "Looking for places… for our film."),
         ("GUARD", "What film?")], "THE AIRPORT", "airport"),
    (0, [("MARK", "It's about space. Look, here are the drawings."),
         ("GUARD", "Hmm. Nice spaceship. Go.")], "THE BLUFF", "bluff"),
    (0, [("NARRATOR", "All six flew to Switzerland. The CIA's part stayed secret for years."),
         ("DIPLOMAT", "We made it!")], "TAKEOFF", "plane"),
    (0, [("TONY", "Could you have kept a straight face? Tell us in the comments, and follow for more true stories.")],
     "FOLLOW FOR MORE", "end"),
]

if __name__ == "__main__":
    words = sum(len(t.split()) for s in S for _, t in s[1])
    out = [f"# {TITLE}\n\n- **Format:** vertical 9:16\n- **Words:** {words}\n"]
    for i, (_, ls, title, key) in enumerate(S, 1):
        out.append(f"\n## Scene {i} ({key})\n- **On screen:** {title}\n" + "".join(f"- **{w}:** {t}\n" for w, t in ls))
    open(os.path.join(DIR, "script.md"), "w", encoding="utf-8").write("".join(out))
    print(len(S), "scenes,", words, "words")
