"""Long English video (7-9 min, horizontal 16:9): "They Escaped Alcatraz With Spoons… and Were Never Seen Again" (June 1962).
Told ONLY by the characters (no narrator): every line has its own voice.
S entries: (chapter, [(speaker, line), ...], on-screen title, scene key in anim.py). Chapter 0 = cold open (no chapter card).
VOICES: speaker -> (Kokoro voice, speed, pitch, fx). Run it to write script.md."""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "They Escaped Alcatraz With Spoons… and Were Never Seen Again"
HOOK_BIG = ("THEY ESCAPED", "ALCATRAZ!")
HOOK_VOICE = ("GUARD", "They escaped Alcatraz!")
HOOK_SCENE = ("raft_launch", 3.0, 6.0)
CHAPTERS = {0: "", 1: "THE ROCK", 2: "THREE CLEVER MEN", 3: "DIGGING WITH SPOONS", 4: "THE DUMMIES AND THE RAFT",
            5: "THE NIGHT OF THE ESCAPE", 6: "THE MORNING COUNT", 7: "DID THEY SURVIVE?"}

VOICES = {
    "MORRIS": ("am_fenrir", 0.94, 0.94, "deep"),   # Frank Morris: calm, clever
    "JOHN": ("am_liam", 1.0, 1.0, ""),             # John Anglin
    "CLARENCE": ("am_echo", 1.03, 1.03, ""),       # Clarence Anglin
    "WEST": ("am_eric", 0.98, 1.0, ""),            # Allen West
    "GUARD": ("am_adam", 1.0, 0.98, ""),
    "WARDEN": ("bm_george", 0.92, 0.93, "deep"),
    "AGENT": ("bm_fable", 1.0, 1.0, ""),           # FBI agent
    "MARSHAL": ("bm_lewis", 0.96, 0.98, ""),       # U.S. Marshal
    "NEPHEW": ("bm_daniel", 1.0, 1.0, ""),         # the Anglins' nephew
    "OFFICER": ("af_jessica", 1.0, 1.0, ""),       # San Francisco police
    "SCIENTIST": ("af_kore", 1.0, 1.0, ""),
    "GUIDE": ("af_heart", 1.0, 1.0, ""),
    "TOURIST": ("am_puck", 1.08, 1.18, ""),        # a boy visiting the museum
}
COLORS = {"MORRIS": "28C4FF", "JOHN": "80FFB0", "CLARENCE": "A0FFFF", "WEST": "C0C0C0", "GUARD": "FFC080",
          "WARDEN": "6060FF", "AGENT": "FFB070", "MARSHAL": "E0E070", "NEPHEW": "C0E0A0", "OFFICER": "FFB4E6",
          "SCIENTIST": "E0A0FF", "GUIDE": "FF90C0", "TOURIST": "60B0FF"}
NAMES = {"MORRIS": "FRANK MORRIS", "JOHN": "JOHN ANGLIN", "CLARENCE": "CLARENCE ANGLIN", "WEST": "ALLEN WEST",
         "GUARD": "GUARD", "WARDEN": "WARDEN", "AGENT": "FBI AGENT", "MARSHAL": "U.S. MARSHAL", "NEPHEW": "NEPHEW",
         "OFFICER": "POLICE OFFICER", "SCIENTIST": "SCIENTIST", "GUIDE": "GUIDE", "TOURIST": "BOY"}

S = [
    (0, [("GUARD", "Seven o'clock. Morning count. One, two, three..."),
         ("GUARD", "Morris? Morris! Wake up! It's count time!")],
     "JUNE 12, 1962", "count_guard"),
    (0, [("GUARD", "What the...? His head! It's fake! It's a fake head!"),
         ("GUARD", "Sound the alarm! Morris is gone!")],
     "THE HEAD WAS FAKE", "head_falls"),
    (0, [("MORRIS", "They said nobody escapes from Alcatraz."),
         ("MORRIS", "My name is Frank Morris. And this is how we did it.")],
     "THE GREAT ESCAPE", "title_island"),

    (1, [("GUARD", "Welcome to Alcatraz, gentlemen. A rock in the middle of San Francisco Bay."),
         ("GUARD", "Since 1934, home to the most dangerous criminals in America."),
         ("GUARD", "The city is so close you can see it every day. And so far, you will never reach it.")],
     "ALCATRAZ ISLAND", "island"),
    (1, [("WARDEN", "Al Capone was locked up here. So was Machine Gun Kelly."),
         ("WARDEN", "So remember one thing, gentlemen. Nobody escapes from Alcatraz. Nobody.")],
     "\"THE ROCK\"", "famous"),
    (1, [("MORRIS", "Five feet wide. Nine feet long. A bed, a sink, a toilet. That's your whole world. Wake up, count, eat, work, count, sleep. Every day the same."),
         ("MORRIS", "And on quiet nights, you could hear music and laughter from the city, across the water. That was the worst part.")],
     "5 FT x 9 FT", "cell_life"),
    (1, [("GUARD", "Walls. Fences. Guard towers. We count you again and again, every single day."),
         ("GUARD", "And out there, the water is freezing, and the currents will drag you out to sea. Even the strongest swimmer wouldn't last long.")],
     "NO WAY OUT", "defenses"),
    (1, [("GUARD", "Thirty-six men have tried to escape. We caught most of them. Some were shot. Some drowned in the bay. Some came back half-frozen, begging to be pulled out of the water."),
         ("GUARD", "Not one of them ever made it.")],
     "36 MEN TRIED", "tries"),

    (2, [("GUARD", "New prisoner. Frank Morris. Escaped from several prisons already. They say he's unusually smart. Robbery, burglary, escape... this man has spent his whole life behind bars."),
         ("MORRIS", "Nice place you have here."),
         ("GUARD", "Move it, Morris.")],
     "FRANK MORRIS", "morris"),
    (2, [("JOHN", "Frank Morris! Remember us? From the prison in Atlanta!"),
         ("CLARENCE", "John and Clarence Anglin, at your service. Bank robbers... retired, for now. And already tired of this place."),
         ("MORRIS", "Boys, I think we're going to be very good friends.")],
     "THE ANGLIN BROTHERS", "anglins"),
    (2, [("WEST", "Hey, Frank. You ever think about getting out of this place?"),
         ("MORRIS", "Every single night, Allen. Every night."),
         ("WEST", "I've got an idea. But we need all four of us."),
         ("MORRIS", "Tell me everything. Quietly."),
         ("JOHN", "Then let's stop thinking about it... and start working.")],
     "THE PLAN", "plan"),

    (3, [("MORRIS", "Look at this little air vent, at the back of the cell."),
         ("MORRIS", "The salty sea air has made the concrete around it soft. Like old bread. If we make the hole bigger, a man could crawl through.")],
     "THE AIR VENT", "vent"),
    (3, [("MORRIS", "A spoon from the dining room, sharpened on the floor. Scrape, scrape... every night."),
         ("JOHN", "A little more every night, and hide the dust. But this is too slow, Frank. We need something faster."),
         ("MORRIS", "Then we'll build a drill. From the motor of a vacuum cleaner.")],
     "SPOONS & A DRILL", "digging"),
    (3, [("CLARENCE", "Music hour! Play louder, boys! Louder!"),
         ("MORRIS", "Perfect. Nobody can hear the scraping under all this noise.")],
     "MUSIC HOUR", "music"),
    (3, [("GUARD", "Lights out! Everybody in bed! Morris, Anglin, West... all here. Good night, boys."),
         ("JOHN", "Cardboard, painted gray, just like the real vent. And he walked right past it. Again.")],
     "FAKE VENTS", "fake_vent"),
    (3, [("CLARENCE", "Behind the wall, there's a dark corridor full of pipes. We climb up, up, all the way to the top."),
         ("CLARENCE", "Our own secret workshop, right on top of the cell block!"),
         ("JOHN", "Nobody ever comes up here. Nobody.")],
     "THE SECRET WORKSHOP", "workshop"),

    (4, [("MORRIS", "Soap, toilet paper and concrete dust. A little paint for the skin..."),
         ("MORRIS", "Meet my new roommate. He doesn't talk much."),
         ("CLARENCE", "Ha! Frank, he's got your nose!")],
     "THE DUMMY HEADS", "dummy_make"),
    (4, [("MORRIS", "Real hair, from the prison barbershop. In the dark, he looks just like me, fast asleep."),
         ("GUARD", "All quiet. Everybody sleeping like babies.")],
     "REAL HAIR", "dummy_bed"),
    (4, [("JOHN", "Fifty raincoats, Frank. Fifty! Stolen one by one."),
         ("MORRIS", "Glue them together. Six feet wide, fourteen feet long. That's our boat. And we make life jackets from more raincoats.")],
     "50 RAINCOATS", "raft_build"),
    (4, [("JOHN", "We seal the seams on the hot steam pipes. And this little accordion... is our air pump!"),
         ("CLARENCE", "Squeeze, squeeze! She's filling up!")],
     "THE RAFT", "raft_pump"),
    (4, [("WEST", "The roof vent is loose now. One good push, and it opens."),
         ("MORRIS", "Then we go. Tonight. June eleventh. Heads, raft, paddles, pump. Everyone ready?"),
         ("WEST", "I'll be right behind you.")],
     "READY", "roof_vent"),

    (5, [("MORRIS", "Heads in the beds. Lights out. Go, go!"),
         ("JOHN", "Up the pipes. Quiet now. Not a sound.")],
     "JUNE 11, 10 PM", "night_climb"),
    (5, [("WEST", "Come on, come on! I cemented this thing in too well! It won't move!"),
         ("WEST", "Frank? John? Wait for me! Wait..."),
         ("WEST", "They're gone.")],
     "LEFT BEHIND", "west"),
    (5, [("CLARENCE", "Down the pipe! Fifty feet! Don't look down!"),
         ("MORRIS", "Over the fences. Watch the barbed wire!"),
         ("CLARENCE", "The searchlight! Get down! Get down!")],
     "OVER THE FENCES", "fences"),
    (5, [("JOHN", "Pump it up! Faster!"),
         ("MORRIS", "Everybody in. Now paddle. Paddle! Don't stop!"),
         ("JOHN", "The water is ice cold! Keep paddling!"),
         ("CLARENCE", "Goodbye, Alcatraz!")],
     "INTO THE BAY", "raft_launch"),
    (5, [("MORRIS", "So... did we make it across that freezing water? And what did the guards find the next morning?"),
         ("MORRIS", "Before you find out, subscribe to the channel. It really helps more than you think.")],
     "SUBSCRIBE", "follow"),

    (6, [("GUARD", "Warden! Three cells! Three fake heads! Morris and both Anglins!"),
         ("WARDEN", "Count again! Every cell, every man!"),
         ("WARDEN", "Sound the alarm! Lock down the island! And call the FBI!")],
     "THE ALARM", "alarm"),
    (6, [("AGENT", "Boats, planes, soldiers. Search the whole bay, and every mile of the coast! Three men don't just disappear!"),
         ("GUARD", "Sir! We found a paddle in the water... and a piece of a raincoat life jacket!")],
     "THE SEARCH", "search"),
    (6, [("AGENT", "A small package, wrapped in rubber, floating in the bay."),
         ("AGENT", "Inside... letters, and photos of the Anglin family."),
         ("AGENT", "Why would they leave this behind? Did they lose it... or throw it in the water to fool us?")],
     "A PACKAGE", "package"),
    (6, [("AGENT", "No bodies. No footprints on the shore. No witnesses. Nothing. Either the bay swallowed them... or they pulled off the perfect escape."),
         ("WARDEN", "And less than a year later, they closed this prison for good.")],
     "NO BODIES", "no_bodies"),

    (7, [("MARSHAL", "The FBI says they most likely drowned in that freezing water. But nobody could ever prove it."),
         ("MARSHAL", "So the U.S. Marshals kept the case open, for decades. If they're alive, they're very old men now. But a wanted man is a wanted man.")],
     "CASE OPEN", "marshals"),
    (7, [("NEPHEW", "My uncles sent the family messages for years. And look at this photo."),
         ("NEPHEW", "They say it's from Brazil, 1975. Two men who look just like John and Clarence. Experts still argue about it today.")],
     "A PHOTO FROM BRAZIL?", "brazil"),
    (7, [("OFFICER", "2013. A letter for the San Francisco police. It says..."),
         ("JOHN", "My name is John Anglin. I escaped from Alcatraz in June 1962, with my brother Clarence and Frank Morris."),
         ("JOHN", "Yes, we all made it that night... but barely!"),
         ("OFFICER", "He said he was eighty-three years old, and very sick. And he wanted to make a deal.")],
     "THE LETTER", "letter"),
    (7, [("SCIENTIST", "The FBI tested the letter. The results were inconclusive. So we tested the tides."),
         ("SCIENTIST", "If they left at just the right time, the currents could have carried them to land. Too early or too late... and they would be swept out to sea, under the Golden Gate.")],
     "COULD IT WORK?", "currents"),
    (7, [("GUIDE", "Welcome to Alcatraz. Today, it's a museum. Look closely, you can still see the holes behind the vents. Over a million people visit this island every year."),
         ("TOURIST", "Wow! So this is where they escaped! There's even a movie about them, with Clint Eastwood!")],
     "A LEGEND", "museum"),
    (7, [("MORRIS", "So, what do you think? Did we drown that night... or did we pull off the greatest escape in history?"),
         ("MORRIS", "Tell me in the comments. And subscribe, for more incredible true stories.")],
     "WHAT DO YOU THINK?", "end"),
]

if __name__ == "__main__":
    words = sum(len(l.split()) for x in S for _, l in x[1])
    md = [f"# {TITLE}\n\nTold only by the characters (no narrator). Hook: {HOOK_VOICE[0]}: {HOOK_VOICE[1]}\n"]
    ch = None
    for i, (c, ls, ttl, key) in enumerate(S, 1):
        if c != ch:
            md.append(f"\n## {('CHAPTER %d: ' % c + CHAPTERS[c]) if c else 'COLD OPEN'}\n")
            ch = c
        md.append(f"\n**Scene {i}** ({key}) — on screen: {ttl}\n")
        md += [f"- **{NAMES[w]}:** {l}\n" for w, l in ls]
    open(os.path.join(DIR, "script.md"), "w").write("".join(md))
    print(len(S), "scenes,", words, "words")
