"""Long English video (7-9 min, horizontal 16:9): "The Man Who Hijacked a Plane… and Vanished Forever" (D.B. Cooper, 1971).
S entries: (chapter, narration, on-screen title, scene key in anim.py). Chapter 0 = cold open (no chapter card).
Run it to write script.md and voiceover.md."""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "He Hijacked a Plane, Took $200,000… and Vanished Forever"
HOOK_BIG = ("HE JUMPED", "AND VANISHED!")
HOOK_VOICE = "He jumped… and vanished!"
HOOK_SCENE = ("jump", 2.4, 6.0)  # (scene key, time, duration) drawn as the hook image
CHAPTERS = {0: "", 1: "THE PASSENGER IN 18C", 2: "THE NOTE", 3: "THE RANSOM", 4: "THE JUMP",
            5: "THE MANHUNT", 6: "THE MONEY IN THE SAND", 7: "WHO WAS D.B. COOPER?"}

S = [
    (0, "November 1971. A quiet man in a dark suit boards a plane in Portland, Oregon. In a few hours, he will become one of the most famous criminals in American history… and then disappear without a trace.",
     "NOVEMBER 24, 1971", "airport"),
    (0, "He will hijack a jet, collect two hundred thousand dollars, and jump out into a freezing storm at night. More than fifty years later, nobody knows who he was.",
     "THE PERFECT CRIME?", "storm"),
    (0, "This is the true story of D.B. Cooper. The only unsolved airplane hijacking in American history.",
     "D.B. COOPER", "wanted"),

    (1, "It was the day before Thanksgiving, and the airport was full of families going home for the holiday. At the airline counter, a man paid cash for a one-way ticket to Seattle.",
     "PORTLAND AIRPORT", "counter"),
    (1, "He gave his name as Dan Cooper. He looked about forty-five, with a white shirt, a thin black tie, a raincoat… and a black briefcase that never left his hand.",
     "\"DAN COOPER\"", "portrait"),
    (1, "Flight 305 was a short trip, just thirty minutes. Cooper boarded the Boeing 727 and took seat 18C, in the last row, right next to the back of the plane.",
     "SEAT 18C", "boarding"),
    (1, "He lit a cigarette, as people still could back then, and calmly ordered a drink: bourbon and soda. At ten to three in the afternoon, the plane took off.",
     "2:50 PM", "drink"),

    (2, "A few minutes later, Cooper handed a small envelope to the flight attendant sitting near him, a young woman named Florence Schaffner.",
     "THE NOTE", "note"),
    (2, "Florence thought it was just another businessman giving her his phone number. She dropped the note into her purse… without reading it.",
     "A PHONE NUMBER?", "purse"),
    (2, "Cooper leaned toward her and said quietly: Miss, you'd better look at that note. I have a bomb.",
     "\"I HAVE A BOMB\"", "whisper"),
    (2, "She sat down next to him, and he opened the briefcase just a little. Inside, she saw red sticks, a tangle of wires, and a big battery.",
     "THE BRIEFCASE", "briefcase"),
    (2, "His demands were simple. Two hundred thousand dollars in twenty-dollar bills. Four parachutes. And a fuel truck waiting for them in Seattle.",
     "HIS DEMANDS", "demands"),
    (2, "Florence hurried to the cockpit and told the captain. Within minutes, the airline, the police and the FBI were all on the line.",
     "THE COCKPIT", "cockpit"),

    (3, "The airline's president made a quick decision: give the man everything he wants. Nobody was going to risk a bomb on a plane full of people.",
     "PAY HIM", "boss"),
    (3, "But the money had to be collected first. So the plane circled over Seattle for almost two hours, while the passengers were told there was a small mechanical problem.",
     "CIRCLING FOR 2 HOURS", "circling"),
    (3, "Most of them had no idea a hijacker was sitting right behind them. Some read magazines. Some fell asleep. Cooper stayed calm, and even pointed out the window at a nearby air base.",
     "NO IDEA", "passengers"),
    (3, "On the ground, the FBI gathered ten thousand twenty-dollar bills. Before handing them over, agents photographed every single bill, to record its serial number.",
     "10,000 BILLS", "fbi_money"),
    (3, "The parachutes came from a local skydiving school. Cooper had refused military ones. He wanted civilian parachutes, with ripcords he could pull himself.",
     "4 PARACHUTES", "parachutes"),
    (3, "At 5:39 in the evening, the plane finally landed in Seattle. Cooper ordered the pilots to park in a quiet, well-lit corner, far away from the terminal.",
     "SEATTLE, 5:39 PM", "landing"),
    (3, "An airline worker climbed the stairs with a heavy bank bag full of cash, then came back with the parachutes. Cooper checked everything… and let all thirty-six passengers go.",
     "THE EXCHANGE", "exchange"),

    (4, "Only four people stayed on board with him: three pilots, and a flight attendant named Tina Mucklow. Then Cooper gave his strangest orders.",
     "4 HOSTAGES", "orders"),
    (4, "Fly toward Mexico City. Stay low, under ten thousand feet. Fly as slowly as possible, with the landing gear down… and take off with the back stairs open.",
     "FLY TO MEXICO", "mexico_map"),
    (4, "The crew said the stairs were too dangerous, so they agreed to stop in Reno, Nevada, for fuel. At 7:40 that night, the plane took off again into the dark.",
     "7:40 PM", "takeoff_night"),
    (4, "Cooper sent Tina to the cockpit and told her to stay there. Now he was completely alone in the cabin. Outside, it was raining, freezing cold, and pitch black.",
     "ALONE", "alone"),
    (4, "Around eight o'clock, a red light flashed in the cockpit. The back stairs had been lowered. The pilots asked over the intercom if everything was okay. Cooper answered: No!",
     "THE RED LIGHT", "red_light"),
    (4, "Then, at 8:13, the tail of the plane suddenly jerked upward… as if a weight had just left the stairs. After that, there was only the sound of the wind.",
     "8:13 PM", "jump"),
    (4, "Did he really jump? And what would they find on that plane? Before we find out, take a second to subscribe. It really helps us make more stories like this.",
     "SUBSCRIBE", "follow"),

    (5, "Two hours later, the plane landed in Reno. Police surrounded it, and agents rushed up into the cabin… but it was empty. Cooper was gone.",
     "RENO: EMPTY", "empty"),
    (5, "So were the money and two of the parachutes. All he left behind was his black clip-on tie, a tie clip, and eight cigarette butts.",
     "WHAT HE LEFT", "tie"),
    (5, "The FBI launched one of the biggest manhunts in its history. Hundreds of soldiers and agents searched the forests for weeks. No body. No parachute. No money.",
     "THE MANHUNT", "manhunt"),
    (5, "Meanwhile, a news report mixed up his name and called him D.B. Cooper. The name stuck. He became a folk legend, with songs, T-shirts, and fans who hoped he got away.",
     "A LEGEND", "legend"),

    (6, "Nine years passed. Then, in February 1980, an eight-year-old boy named Brian Ingram was on a picnic with his family, on a sandy beach by the Columbia River.",
     "FEBRUARY 1980", "river"),
    (6, "While he was clearing the sand for a campfire, he found three bundles of rotting twenty-dollar bills. Almost six thousand dollars.",
     "$5,800 IN THE SAND", "found"),
    (6, "The FBI checked the serial numbers. They matched. It was Cooper's money! But how did it end up there, so far from where he was supposed to have landed?",
     "IT MATCHED", "match"),
    (6, "Did he bury it? Did the river carry it? The discovery only made the mystery deeper. The rest of the money has never been found.",
     "$194,200 STILL MISSING", "missing"),

    (7, "Over the years, the FBI looked at more than eight hundred suspects. Former soldiers, skydivers, even men who confessed on their deathbeds. None of them could be proven.",
     "800+ SUSPECTS", "suspects"),
    (7, "There's one strange clue. Dan Cooper was also the name of a hero in a French comic book, a pilot who jumps from planes. Maybe the hijacker had read it somewhere abroad.",
     "A COMIC BOOK HERO", "comic"),
    (7, "Many agents believe he died that night. He jumped in the dark, in the rain, in a business suit and loafers, into a wild forest. But without a body, nobody can be sure.",
     "DID HE SURVIVE?", "survive"),
    (7, "In 2016, after forty-five years, the FBI finally stopped actively investigating the case. It remains the only unsolved hijacking of its kind in American history.",
     "UNSOLVED", "closed"),
    (7, "And because of hijackings like his, airports changed forever. Within a few years, every passenger had to go through security checks before boarding a plane.",
     "AIRPORTS CHANGED", "security"),
    (7, "So, what do you think? Did D.B. Cooper die in that forest… or did he get away with it? Tell me in the comments, and subscribe for more incredible true stories.",
     "WHAT DO YOU THINK?", "end"),
]

if __name__ == "__main__":
    words = sum(len(s[1].split()) for s in S)
    out = [f"# {TITLE}\n\n- **Format:** YouTube long video, horizontal 16:9 (1920x1080)\n",
           f"- **Scenes:** {len(S)} + hook, {len(CHAPTERS) - 1} chapters\n- **Words:** {words} (about {words / 145:.1f} min)\n\n",
           f"## Hook\n- **Big text:** {HOOK_BIG[0]} | {HOOK_BIG[1]}\n- **Voice:** {HOOK_VOICE}\n"]
    prev = None
    for i, (c, narr, title, key) in enumerate(S, 1):
        if c != prev:
            out.append(f"\n# {'Cold open' if c == 0 else f'Chapter {c}: {CHAPTERS[c]}'}\n")
            prev = c
        out.append(f"\n## Scene {i} ({key})\n- **Voice:** {narr}\n- **On screen:** {title}\n")
    open(os.path.join(DIR, "script.md"), "w", encoding="utf-8").write("".join(out))
    open(os.path.join(DIR, "voiceover.md"), "w", encoding="utf-8").write(
        "# Voiceover\n\nCalm, warm, slightly deep male storyteller, US English, steady documentary pace. "
        "Tense and quieter on the hijack, slower on each reveal (…), friendly on the subscribe line.\n\n"
        "```\n" + HOOK_VOICE + "\n\n" + "\n\n".join(s[1] for s in S) + "\n```\n")
    print(len(S), "scenes,", words, "words, ~", round(words / 145, 1), "min")
