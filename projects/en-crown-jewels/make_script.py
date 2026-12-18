"""English Short (vertical 1080x1920): "He Stole the King's Crown… and the King Gave Him a Reward" (London, 1671).
Told by the narrator, with short lines spoken by the characters themselves (one Kokoro voice each).
S entries: (0, [(speaker, line), ...], on-screen title, scene key in anim.py). VOICES: speaker -> (voice, speed, pitch, fx).
Run it to write script.md."""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "He Stole the King's Crown… and the King Rewarded Him"
HOOK_BIG = ("HE STOLE THE", "KING'S CROWN!")
HOOK_VOICE = ("NARRATOR", "He stole the King's crown!")
HOOK_SCENE = ("caught", 0.22)   # scene key and fraction of its length drawn as the hook picture

VOICES = {
    "NARRATOR": ("am_michael", 0.92, 0.96, "deep"),
    "BLOOD": ("bm_george", 0.95, 0.97, ""),      # Colonel Thomas Blood
    "EDWARDS": ("bm_lewis", 0.9, 1.0, ""),       # the old keeper of the jewels
    "SON": ("bm_daniel", 1.05, 1.03, ""),
    "KING": ("bm_fable", 0.92, 0.92, "deep"),    # King Charles II
}
COLORS = {"NARRATOR": "FFFFFF", "BLOOD": "28C4FF", "EDWARDS": "8EE08E", "SON": "FFB070", "KING": "8080FF"}  # ASS BGR
NAMES = {"NARRATOR": "", "BLOOD": "BLOOD", "EDWARDS": "EDWARDS", "SON": "SON", "KING": "KING"}

N = "NARRATOR"
S = [
    (0, [(N, "London, 1671. The King's crown was kept in the Tower of London… guarded by one old man.")],
     "LONDON, 1671", "tower"),
    (0, [(N, "One day, a priest came to visit, with his wife."),
         ("BLOOD", "What a beautiful crown!")],
     "A KIND PRIEST", "visit"),
    (0, [(N, "But he was no priest. He was Colonel Thomas Blood."),
         ("BLOOD", "Nobody suspects a priest.")],
     "IN DISGUISE", "disguise"),
    (0, [(N, "He came back again and again, and became the old keeper's best friend."),
         ("EDWARDS", "Come back anytime, my friend!")],
     "BEST FRIENDS", "friends"),
    (0, [(N, "Then one morning, he came with two men… and tied the old man up.")],
     "THE TRAP", "trap"),
    (0, [(N, "But before we see what happened next, follow the channel. It really helps us.")],
     "FOLLOW US", "follow"),
    (0, [(N, "Blood flattened the crown with a hammer, to hide it under his coat."),
         ("BLOOD", "Quick! Hide it!")],
     "FLAT CROWN", "flatten"),
    (0, [(N, "But at that very moment, the keeper's son came home."),
         ("SON", "Thief! They stole the crown!")],
     "BAD LUCK", "son"),
    (0, [(N, "Blood ran… but the guards caught him."),
         ("BLOOD", "It was a brave try. It was for a crown!")],
     "CAUGHT!", "caught"),
    (0, [(N, "Then he asked to see the King himself. And the King set him free… and gave him land!"),
         ("KING", "Ha! I like this man!")],
     "SET FREE?!", "king"),
    (0, [(N, "Why do you think the King forgave him? Tell me in the comments, and follow for more true stories.")],
     "FOLLOW FOR MORE", "end"),
]

if __name__ == "__main__":
    words = sum(len(t.split()) for s in S for _, t in s[1]) + len(HOOK_VOICE[1].split())
    out = [f"# {TITLE}\n\n- **Format:** YouTube Shorts / TikTok / Reels, vertical 9:16 (1080x1920)\n",
           f"- **Scenes:** {len(S)} + hook\n- **Words:** {words}\n- **Voices:** "
           + ", ".join(f"{k} = {v[0]}" for k, v in VOICES.items()) + "\n\n",
           f"## Hook\n- **Big text:** {HOOK_BIG[0]} | {HOOK_BIG[1]}\n- **{HOOK_VOICE[0]}:** {HOOK_VOICE[1]}\n"]
    for i, (_, ls, title, key) in enumerate(S, 1):
        out.append(f"\n## Scene {i} ({key})\n- **On screen:** {title}\n" + "".join(f"- **{w}:** {t}\n" for w, t in ls))
    open(os.path.join(DIR, "script.md"), "w", encoding="utf-8").write("".join(out))
    print(len(S), "scenes,", words, "words")
