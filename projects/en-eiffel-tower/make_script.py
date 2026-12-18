"""English Short: "He Sold the Eiffel Tower… Then Tried to Sell It Again" (vertical 1080x1920).
Each entry of S: (narration, on-screen title, scene description). Scenes are drawn in scenes.py.
Run it to write script.md and voiceover.md."""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "He Sold the Eiffel Tower… Then Tried to Sell It Again"
HOOK_BIG = ("HE SOLD THE", "EIFFEL TOWER!")
HOOK_VOICE = "This man sold the Eiffel Tower… and then, he tried to sell it again."
HOOK_DESC = "The Eiffel Tower glowing at night, a grinning con man in a top hat in front of it, holding a money bag."

S = [
    ("Before we start, follow the channel. It really helps us.",
     "FOLLOW US", "Sami waves at the viewer and points to the follow button."),
    ("Paris, 1925. The Eiffel Tower was rusting, and fixing it was costing the city a fortune.",
     "PARIS, 1925", "The Eiffel Tower with rust patches, coins falling away from it."),
    ("A con man named Victor Lustig read about it… and had a crazy idea.",
     "THE CON MAN", "Lustig in a top hat reading a newspaper, a glowing idea above his head."),
    ("He forged government papers, and invited six scrap metal dealers to a fancy hotel.",
     "FAKE PAPERS", "Lustig stamping official-looking documents at a desk."),
    ("There, he told them a secret: the city would sell the tower for scrap… and only one of them would win.",
     "TOP SECRET", "Lustig whispering to dealers around a hotel table, a TOP SECRET folder."),
    ("One dealer, André Poisson, wanted it badly. He paid for the tower… plus a bribe.",
     "THE DEAL", "Poisson handing Lustig a money bag; Lustig smiling."),
    ("Then Lustig took the money, and fled to Austria.",
     "GONE!", "A car speeding away at night with money bags."),
    ("But Poisson was so embarrassed, he never told the police.",
     "TOO EMBARRASSED", "Poisson hiding his red face, sweating."),
    ("So Lustig came back to Paris… and tried to sell the tower all over again!",
     "AGAIN?!", "Lustig grinning in front of the tower, a big 2X."),
    ("This time, a dealer went to the police. But Lustig escaped… once again.",
     "ESCAPED AGAIN", "A police officer running, Lustig sneaking away with his top hat."),
    ("Would you have fallen for it? Tell me in the comments, and follow for more true stories.",
     "FOLLOW FOR MORE", "Sami waves at the viewer, follow button and comment bubbles."),
]

if __name__ == "__main__":
    words = sum(len(s[0].split()) for s in S) + len(HOOK_VOICE.split())
    out = [f"# {TITLE}\n\n- **Format:** YouTube Shorts / TikTok / Reels, vertical 9:16 (1080x1920)\n",
           f"- **Scenes:** {len(S)} + hook\n- **Words:** {words} (about {round(words / 2.6)} s)\n\n",
           f"## Hook\n- **Big text:** {HOOK_BIG[0]} | {HOOK_BIG[1]}\n- **Voice:** {HOOK_VOICE}\n- **Scene:** {HOOK_DESC}\n"]
    for i, (narr, title, desc) in enumerate(S, 1):
        out.append(f"\n## Scene {i}\n- **Voice:** {narr}\n- **On screen:** {title}\n- **Scene:** {desc}\n")
    open(os.path.join(DIR, "script.md"), "w", encoding="utf-8").write("".join(out))
    open(os.path.join(DIR, "voiceover.md"), "w", encoding="utf-8").write(
        "# Voiceover\n\nWarm, curious male storyteller, US English, slightly fast (Shorts pace). "
        "Excited on the hook, friendly on the follow line, slower and lower on each reveal (…), smiling on the last line.\n\n"
        "```\n" + HOOK_VOICE + "\n\n" + "\n".join(s[0] for s in S) + "\n```\n")
    print(len(S), "scenes,", words, "words")
