"""English Short (vertical 1080x1920): 33 miners trapped 700 m underground in Chile (2010).
Told by the characters talking to each other (the narrator says only a line or two); no intro.
S entries: (0, [(speaker, line), ...], on-screen title, scene key in anim.py). VOICES: speaker -> (voice, speed, pitch, fx).
Run it to write script.md."""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "33 Miners Trapped 700 Metres Underground… for 69 Days"
HOOK_VOICE = None   # no intro

VOICES = {
    "NARRATOR": ("am_michael", 0.92, 0.96, "deep"),
    "URZUA": ("am_onyx", 0.93, 0.94, "deep"),     # Luis Urzua, the shift boss
    "MARIO": ("am_puck", 1.05, 1.04, ""),         # Mario Sepulveda, the joker
    "MINER": ("am_liam", 1.0, 1.0, ""),
    "DRILLER": ("am_eric", 1.0, 1.02, ""),
    "RESCUER": ("am_adam", 1.0, 1.0, ""),
}
COLORS = {"NARRATOR": "FFFFFF", "URZUA": "28C4FF", "MARIO": "8EE08E", "MINER": "FFB070", "DRILLER": "D0A0FF",
          "RESCUER": "6060FF"}  # ASS BGR
NAMES = {"URZUA": "LUIS", "MARIO": "MARIO", "MINER": "MINER", "DRILLER": "DRILLER", "RESCUER": "RESCUER", "NARRATOR": "NARRATOR"}

S = [
    (0, [("MARIO", "Another day in the mine, boys!"),
         ("URZUA", "Stay close today. The mountain is groaning.")],
     "CHILE, 2010", "shift"),
    (0, [("MINER", "The tunnel is gone! We're trapped!"),
         ("URZUA", "Everyone to the shelter. Now!")],
     "700 METRES DOWN", "collapse"),
    (0, [("URZUA", "Two spoons of tuna each… every two days."),
         ("MARIO", "We stay together. Thirty-three men, one family.")],
     "SHARING FOOD", "food"),
    (0, [("NARRATOR", "Up on the surface, the drills searched for them for seventeen days."),
         ("DRILLER", "Nothing again… keep drilling!")],
     "17 DAYS", "drills"),
    (0, [("MARIO", "Will they find us? Follow the channel to see… it really helps us!")],
     "FOLLOW US", "follow"),
    (0, [("MINER", "The drill! It broke through!"),
         ("URZUA", "Tie the note to it! Quick!"),
         ("DRILLER", "A note! We are well in the shelter, the thirty-three!")],
     "THE NOTE", "note"),
    (0, [("MARIO", "Food, letters, even football… all down one tiny pipe!"),
         ("URZUA", "We hold on. Help is coming.")],
     "69 DAYS", "wait"),
    (0, [("RESCUER", "The capsule is ready. Who's first?"),
         ("MARIO", "Me! See you upstairs, boys!")],
     "THE PHOENIX", "capsule"),
    (0, [("NARRATOR", "One by one, all thirty-three came up. The boss came out last."),
         ("URZUA", "My shift is over. All my men are safe.")],
     "ALL 33 ALIVE", "out"),
    (0, [("URZUA", "Could you survive sixty-nine days underground? Tell us in the comments, and follow for more true stories.")],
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
