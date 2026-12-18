"""Long English video (7-9 min, horizontal 16:9): "They Escaped Alcatraz With Spoons… and Were Never Seen Again" (June 1962).
S entries: (chapter, narration, on-screen title, scene key in anim.py). Chapter 0 = cold open (no chapter card).
Run it to write script.md and voiceover.md."""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "They Escaped Alcatraz With Spoons… and Were Never Seen Again"
HOOK_BIG = ("THEY ESCAPED", "ALCATRAZ!")
HOOK_VOICE = "They escaped Alcatraz!"
HOOK_SCENE = ("raft_launch", 3.0, 6.0)
CHAPTERS = {0: "", 1: "THE ROCK", 2: "THREE CLEVER MEN", 3: "DIGGING WITH SPOONS", 4: "THE DUMMIES AND THE RAFT",
            5: "THE NIGHT OF THE ESCAPE", 6: "THE MORNING COUNT", 7: "DID THEY SURVIVE?"}

S = [
    (0, "June 12th, 1962. Early morning, on the most famous prison island in the world. A guard walks past a cell, looks at the sleeping prisoner… and something feels wrong.",
     "JUNE 12, 1962", "count_guard"),
    (0, "He reaches through the bars and touches the man's head. The head falls off, and rolls across the floor. It's a fake. The prisoner is gone.",
     "THE HEAD WAS FAKE", "head_falls"),
    (0, "This is the true story of the only escape from Alcatraz that may have actually worked… and the three men who were never seen again.",
     "THE GREAT ESCAPE", "title_island"),

    (1, "Alcatraz sits on a small rocky island in the middle of San Francisco Bay. From 1934, it was a federal prison for the most dangerous and troublesome criminals in America.",
     "ALCATRAZ ISLAND", "island"),
    (1, "Its nickname was The Rock. Al Capone was locked up here. So was Machine Gun Kelly. And the guards said one thing over and over: nobody escapes from Alcatraz.",
     "\"THE ROCK\"", "famous"),
    (1, "Life on the Rock was strict and lonely. Every prisoner had his own cell, just five feet wide and nine feet long. On quiet nights, they could hear music and laughter drifting over the water from the city.",
     "5 FT x 9 FT", "cell_life"),
    (1, "And even if you got out of your cell, there were walls, fences, guard towers, and counts again and again every day. And around the island, freezing water and powerful currents.",
     "NO WAY OUT", "defenses"),
    (1, "Over the years, thirty-six men tried to escape. Most were caught. Some were shot. Some drowned in the bay. Not one of them was ever confirmed to have made it.",
     "36 MEN TRIED", "tries"),

    (2, "Then, in 1960, a new prisoner arrived: Frank Morris. He had spent most of his life in prisons, and he had escaped from several of them. Tests showed he was unusually smart.",
     "FRANK MORRIS", "morris"),
    (2, "Soon after, two brothers joined him: John and Clarence Anglin, bank robbers from the South. They already knew Morris from another prison in Atlanta.",
     "THE ANGLIN BROTHERS", "anglins"),
    (2, "A fourth man, Allen West, had cells right next to them. Late in 1961, the four men started talking quietly at night… and a plan began to take shape.",
     "THE PLAN", "plan"),

    (3, "At the back of each tiny cell was a small air vent, about the size of a book. The salty sea air had made the concrete around it soft and crumbly.",
     "THE AIR VENT", "vent"),
    (3, "So they started digging. With sharpened spoons stolen from the dining room. Later, they even built a drill from the motor of a stolen vacuum cleaner.",
     "SPOONS & A DRILL", "digging"),
    (3, "To hide the noise, they worked during music hour, when prisoners were allowed to play instruments. The sound of the music covered the scraping.",
     "MUSIC HOUR", "music"),
    (3, "Every night, they hid the holes behind fake vent covers made of cardboard, painted to look exactly like the real ones. The guards walked past them for months.",
     "FAKE VENTS", "fake_vent"),
    (3, "Behind the walls was a dark service corridor full of pipes. They climbed it all the way to the top of the cell block… and built a secret workshop up there.",
     "THE SECRET WORKSHOP", "workshop"),

    (4, "Next, they needed something to fool the guards at night. So they made dummy heads from soap, toilet paper and concrete dust, painted with paint from the prison workshop.",
     "THE DUMMY HEADS", "dummy_make"),
    (4, "For hair, they used real human hair, collected from the prison barbershop. In the dark, lying in a bed, the heads looked like men fast asleep.",
     "REAL HAIR", "dummy_bed"),
    (4, "Then came the boat. They collected more than fifty prison raincoats, and glued them together into a raft, about six feet wide and fourteen feet long.",
     "50 RAINCOATS", "raft_build"),
    (4, "They sealed the seams with heat from the hot steam pipes, made paddles from wood, and turned a small accordion into a pump to fill the raft with air.",
     "THE RAFT", "raft_pump"),
    (4, "And on the roof, they quietly loosened the vent cover above the cell block, so it could be pushed open. By June 1962, everything was ready.",
     "READY", "roof_vent"),

    (5, "On the night of June 11th, after lights-out, they put the dummy heads in their beds, crawled through the holes, and climbed the pipes to the roof.",
     "JUNE 11, 10 PM", "night_climb"),
    (5, "But Allen West had a problem. He had cemented his fake vent in place too well. By the time he broke through… the others were already gone.",
     "LEFT BEHIND", "west"),
    (5, "Morris and the Anglins pushed through the roof vent, crept across the roof, and slid down a fifty-foot pipe to the ground. Then they climbed two tall fences topped with barbed wire.",
     "OVER THE FENCES", "fences"),
    (5, "They reached the rocky shore, pumped up their raincoat raft, climbed in… and paddled out into the cold, black water. And then they disappeared into the night.",
     "INTO THE BAY", "raft_launch"),
    (5, "Did they make it across? And what did the guards find the next morning? Before we find out, take a second to subscribe. It really helps us make more stories like this.",
     "SUBSCRIBE", "follow"),

    (6, "The next morning, at the 7 a.m. count, the fake heads were discovered. Alarms rang across the island. It was the start of one of the biggest manhunts in American history.",
     "THE ALARM", "alarm"),
    (6, "Boats, planes, soldiers and the FBI searched the bay and the coast for days. They found a paddle in the water, and pieces of a raincoat life jacket.",
     "THE SEARCH", "search"),
    (6, "Then they found a small package wrapped in rubber, floating in the bay. Inside were personal letters and photos of the Anglin family.",
     "A PACKAGE", "package"),
    (6, "But there were no bodies. No footprints on the shore. No witnesses. Nothing. Less than a year later, Alcatraz prison was closed for good.",
     "NO BODIES", "no_bodies"),

    (7, "The FBI concluded they most likely drowned in the freezing water. But they could never prove it, and the U.S. Marshals have kept the case open for decades.",
     "CASE OPEN", "marshals"),
    (7, "Over the years, strange clues appeared. The Anglin family said the brothers sent them messages. They even showed a photo, said to be from 1975, of two men in Brazil who looked very much like John and Clarence.",
     "A PHOTO FROM BRAZIL?", "brazil"),
    (7, "And in 2013, the San Francisco police received a letter that claimed to be from John Anglin himself. It said that all three of them made it that night… but barely.",
     "THE LETTER", "letter"),
    (7, "Experts tested the letter, but the results were inconclusive. Scientists studying the tides found that if the men left at the right time, the currents could have carried them to land.",
     "COULD IT WORK?", "currents"),
    (7, "Their story became so famous that Hollywood turned it into a movie starring Clint Eastwood. Today, Alcatraz is a museum, and visitors can still see the holes behind the vents.",
     "A LEGEND", "museum"),
    (7, "So, did Frank Morris and the Anglin brothers drown that night… or did they pull off the greatest escape in history? Tell me in the comments, and subscribe for more incredible true stories.",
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
        "Quiet and tense during the escape, slower on each reveal (…), friendly on the subscribe line.\n\n"
        "```\n" + HOOK_VOICE + "\n\n" + "\n\n".join(s[1] for s in S) + "\n```\n")
    print(len(S), "scenes,", words, "words, ~", round(words / 145, 1), "min")
