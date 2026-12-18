"""Long English video told ONLY by the characters (no narrator), 16:9: the theft of the Mona Lisa (Paris, 1911).
S entries: (chapter, [(speaker, line), ...], on-screen title, scene key in anim.py). Chapter 0 = cold open.
VOICES: speaker -> (Kokoro voice, speed, pitch, fx). Run it to write script.md."""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "He Stole the Mona Lisa… and Hid It Under His Bed for 2 Years"
HOOK_BIG = ("THE MONA LISA", "IS GONE!")
HOOK_VOICE = ("BEROUD", "The Mona Lisa... is gone!")
HOOK_SCENE = ("empty_wall", 3.0, 6.0)

VOICES = {
    "VINCENZO": ("im_nicola", 0.95, 1.0, ""),     # the thief, Italian accent
    "GUARD": ("am_adam", 1.0, 0.98, ""),
    "BEROUD": ("bm_fable", 0.98, 1.0, ""),        # the painter who noticed
    "WORKER": ("am_eric", 1.05, 1.0, ""),
    "PLUMBER": ("am_puck", 1.0, 1.0, ""),
    "LEPINE": ("bm_george", 0.92, 0.93, "deep"),  # chief of the Paris police
    "COP": ("am_echo", 1.0, 1.0, ""),
    "BERTILLON": ("bm_daniel", 0.95, 1.0, ""),    # fingerprint expert
    "NEWSBOY": ("am_puck", 1.12, 1.10, ""),
    "WOMAN": ("ff_siwis", 0.98, 1.0, ""),
    "MAN": ("am_liam", 1.0, 0.97, ""),
    "APOLLINAIRE": ("am_fenrir", 1.0, 1.02, ""),
    "PICASSO": ("em_alex", 0.98, 1.0, ""),        # Spanish accent
    "GERI": ("am_michael", 1.0, 1.04, ""),        # art dealer, Florence
    "POGGI": ("bm_lewis", 0.95, 0.98, ""),        # director of the Uffizi
    "JUDGE": ("am_onyx", 0.9, 0.92, "deep"),
}
COLORS = {  # ASS BGR hex of each name in the captions
    "VINCENZO": "28C4FF", "GUARD": "E0C080", "BEROUD": "8EE08E", "WORKER": "C0C0C0", "PLUMBER": "60B0FF",
    "LEPINE": "6060FF", "COP": "FFB070", "BERTILLON": "D0A0FF", "NEWSBOY": "A0FFFF", "WOMAN": "D0A0FF",
    "MAN": "C0E0A0", "APOLLINAIRE": "80D8FF", "PICASSO": "8080FF", "GERI": "A0E0FF", "POGGI": "E0E070", "JUDGE": "B0B0E0",
}
NAMES = {"VINCENZO": "VINCENZO", "GUARD": "GUARD", "BEROUD": "BÉROUD", "WORKER": "WORKER", "PLUMBER": "PLUMBER",
         "LEPINE": "CHIEF LÉPINE", "COP": "POLICEMAN", "BERTILLON": "BERTILLON", "NEWSBOY": "NEWSBOY", "WOMAN": "WOMAN",
         "MAN": "MAN", "APOLLINAIRE": "APOLLINAIRE", "PICASSO": "PICASSO", "GERI": "GERI", "POGGI": "POGGI", "JUDGE": "JUDGE"}
CHAPTERS = {0: "", 1: "THE GLASS MAN", 2: "THE THEFT", 3: "THE EMPTY WALL", 4: "THE WRONG SUSPECTS",
            5: "TWO YEARS IN A TRUNK", 6: "FLORENCE", 7: "THIEF OR HERO?"}

S = [
    (0, [("BEROUD", "Guard! Where is the Mona Lisa?"),
         ("GUARD", "The photographers took her, monsieur. She'll be back soon."),
         ("BEROUD", "Then go and check. Now!")],
     "PARIS, AUGUST 22, 1911", "empty_wall"),
    (0, [("GUARD", "Chief! She's not with the photographers! She's not anywhere!"),
         ("LEPINE", "Close every door. Nobody leaves the Louvre!")],
     "THE LOUVRE MUSEUM", "alarm"),
    (0, [("VINCENZO", "They searched the whole world for her. But she was with me, in my little room, under my bed, for more than two years."),
         ("VINCENZO", "My name is Vincenzo Peruggia. And this is how I stole the most famous painting on Earth.")],
     "VINCENZO PERUGGIA", "reveal"),

    (1, [("GUARD", "Careful with that glass, Italian! That's the Mona Lisa!"),
         ("VINCENZO", "Don't worry. I built this box for her myself.")],
     "THE LOUVRE, 1910", "glass_work"),
    (1, [("VINCENZO", "I came to Paris from a small village in the north of Italy. Paris was beautiful... but not kind to Italians."),
         ("MAN", "Hey, macaroni! Go back to your country!"),
         ("VINCENZO", "They laughed at me. They called me names. But one day, all of Paris would be talking about me.")],
     "AN ITALIAN IN PARIS", "paris_street"),
    (1, [("VINCENZO", "In 1910, the Louvre hired me to put its most famous paintings behind glass. I learned every door, every staircase... and every guard's habits.")],
     "A GLASS FITTER", "corridors"),
    (1, [("VINCENZO", "Look at this place. Raphael, Titian, Leonardo! Italian paintings, all of them. Napoleon stole them from Italy!"),
         ("WORKER", "Vincenzo, that was a hundred years ago. Drink your coffee."),
         ("VINCENZO", "One day, my friend, I will take one of them home.")],
     "\"NAPOLEON STOLE THEM\"", "cafe"),
    (1, [("VINCENZO", "Monday, August 21st, 1911. On Mondays the Louvre is closed for cleaning. No visitors. Only workers inside."),
         ("VINCENZO", "Workers... like me.")],
     "MONDAY: MUSEUM CLOSED", "closed_monday"),

    (2, [("VINCENZO", "A white smock. Every worker in the museum wears one. Nobody looks twice at a man in a white smock."),
         ("WORKER", "Morning!"),
         ("VINCENZO", "Good morning!")],
     "7:00 AM", "smock"),
    (2, [("VINCENZO", "The Salon Carré. Empty. And there she is."),
         ("VINCENZO", "Four iron hooks. That's all that holds her. Easy... easy... Mamma mia, she's heavy!")],
     "THE SALON CARRÉ", "salon"),
    (2, [("WORKER", "Hey! Have you seen the foreman? I'm looking for him everywhere."),
         ("VINCENZO", "The foreman? No, no. Maybe downstairs."),
         ("WORKER", "Thanks. What a morning!"),
         ("VINCENZO", "Mamma mia... my heart is beating like a drum.")],
     "FOOTSTEPS", "footsteps"),
    (2, [("VINCENZO", "The frame and the glass stay here, on the stairs. I only need the wooden panel."),
         ("VINCENZO", "Seventy-seven centimeters by fifty-three. Small enough to hide under a smock.")],
     "THE SERVICE STAIRS", "stairs"),
    (2, [("VINCENZO", "No, no, no! The door is locked! And the handle is gone!"),
         ("PLUMBER", "Hey, you! What's the problem?"),
         ("VINCENZO", "The door is stuck, and somebody took the handle."),
         ("PLUMBER", "Again? Those idiots! Here, let me open it for you."),
         ("VINCENZO", "Thank you, my friend! Thank you!")],
     "A LOCKED DOOR", "locked_door"),
    (2, [("VINCENZO", "And just like that, I walked out of the Louvre with the Mona Lisa under my arm."),
         ("VINCENZO", "Nobody noticed she was missing. Not that day. Not that night.")],
     "OUT INTO THE STREET", "street"),

    (3, [("BEROUD", "Good morning! I've come to paint a copy of the Mona Lisa."),
         ("BEROUD", "But... where is she? There are only four hooks on the wall!"),
         ("GUARD", "Relax, monsieur. The photographers borrow paintings all the time.")],
     "TUESDAY MORNING", "beroud"),
    (3, [("GUARD", "Excuse me, do you have the Mona Lisa?"),
         ("MAN", "The Mona Lisa? No. We haven't touched her."),
         ("GUARD", "Oh no. Oh, no, no, no!")],
     "THE PHOTO STUDIO", "photo_studio"),
    (3, [("LEPINE", "Close the museum! Search every room, every closet, every roof!"),
         ("COP", "Chief! We found the frame and the glass, on the service stairs!"),
         ("LEPINE", "Then the thief took only the painting. He planned this.")],
     "60 POLICE OFFICERS", "search"),
    (3, [("LEPINE", "And where is the director of the Louvre?"),
         ("COP", "On vacation, Chief. At the seaside."),
         ("LEPINE", "A painting this famous, stolen in the middle of the morning... Somebody will lose his job for this.")],
     "WHO IS RESPONSIBLE?", "director"),
    (3, [("BERTILLON", "There's a fingerprint on the glass. A thumb. Very clear."),
         ("LEPINE", "Then find the man! You have thousands of fingerprints in your files!"),
         ("BERTILLON", "Yes, but my cards are sorted by measurements, not by prints. It could take years.")],
     "THE FINGERPRINT", "bertillon"),
    (3, [("NEWSBOY", "Extra! Extra! The Mona Lisa stolen from the Louvre!"),
         ("WOMAN", "Who would steal a painting? You can't even sell it!"),
         ("MAN", "Maybe the Germans. Maybe a crazy millionaire in America!")],
     "THE WHOLE WORLD IS TALKING", "newsboy"),
    (3, [("WOMAN", "The museum is open again. Look, everyone is staring at the empty wall."),
         ("MAN", "Ha! More people come to see the hole than ever came to see the painting!")],
     "THE EMPTY SPACE", "crowd"),
    (3, [("MAN", "They say it was a gang of master criminals. Professionals, with a secret plan!"),
         ("VINCENZO", "A gang of master criminals? Ha! It was one glass fitter, with a white smock and a screwdriver.")],
     "A MASTER CRIMINAL?", "cafe_news"),

    (4, [("LEPINE", "Guillaume Apollinaire. Poet. You once wrote that the Louvre should be burned down."),
         ("APOLLINAIRE", "It was poetry, Chief! Just words!"),
         ("LEPINE", "And your friend stole little statues from this very museum. Where are they?")],
     "SEPTEMBER 1911: ARRESTED", "apollinaire"),
    (4, [("LEPINE", "Pablo Picasso. Do you know this man?"),
         ("PICASSO", "Him? No. I have never seen him in my life."),
         ("APOLLINAIRE", "Pablo! We're best friends!"),
         ("LEPINE", "Hm. Release them both. They don't have her.")],
     "PABLO PICASSO", "picasso"),
    (4, [("COP", "Vincenzo Peruggia? You worked at the Louvre last year."),
         ("VINCENZO", "Yes, sir. I put glass on the paintings."),
         ("COP", "And where were you on Monday, August 21st?"),
         ("VINCENZO", "At work, in another place. Ask anyone."),
         ("COP", "Fine. Thank you for your time.")],
     "A VISIT FROM THE POLICE", "police_visit"),
    (4, [("VINCENZO", "The policeman stood one meter from the Mona Lisa... and walked away."),
         ("VINCENZO", "So, did I keep her forever? Before you find out, subscribe to the channel. It really helps us. Grazie!")],
     "SUBSCRIBE", "follow"),

    (5, [("VINCENZO", "Twenty-eight months. Every night I locked the door, opened the trunk, lifted the false bottom... and looked at her."),
         ("VINCENZO", "And every night, she smiled at me.")],
     "1911 - 1913", "trunk"),
    (5, [("VINCENZO", "But I had no money. Paris was expensive, and I was getting nervous. Every time someone knocked on my door, I thought: this is it."),
         ("VINCENZO", "I had to finish what I started. I had to take her to Italy.")],
     "NERVOUS", "knock"),
    (5, [("VINCENZO", "November 1913. Dear Mister Geri. I have the Mona Lisa. I want to bring her home to Italy, where she belongs."),
         ("VINCENZO", "Signed... Leonardo.")],
     "THE LETTER", "letter"),
    (5, [("GERI", "Another madman, Poggi. Every week, someone has the Mona Lisa."),
         ("POGGI", "Maybe. But what if this one is real? Tell him to bring it to Florence.")],
     "FLORENCE, ITALY", "geri_shop"),

    (6, [("VINCENZO", "December 1913. I took her home on the train, in my trunk, under my shirts."),
         ("VINCENZO", "Five hundred thousand lire... and the thanks of all of Italy.")],
     "THE TRAIN TO FLORENCE", "train"),
    (6, [("GERI", "So, Signor Leonardo. Where is she?"),
         ("VINCENZO", "In the trunk. Under the shoes, under the shirts, under the false bottom. Here."),
         ("POGGI", "Mother of God...")],
     "THE HOTEL ROOM", "hotel"),
    (6, [("POGGI", "The Louvre stamp on the back. The old crack in the wood. It's her. It's really her."),
         ("GERI", "We must take her to the museum, to compare her with photographs. Just for one hour."),
         ("VINCENZO", "Of course. I'll wait here.")],
     "IS IT REAL?", "stamp"),
    (6, [("COP", "Vincenzo Peruggia? You're under arrest!"),
         ("VINCENZO", "Arrest? Me? I'm a hero! I brought her back to Italy!")],
     "ARRESTED", "arrest"),
    (6, [("WOMAN", "Look at this line! Thousands of people came to the Uffizi to see her!"),
         ("MAN", "The Mona Lisa, home in Florence, where Leonardo painted her. I never thought I'd see this day.")],
     "THE UFFIZI GALLERY", "uffizi"),

    (7, [("POGGI", "You think Napoleon stole her? No. Leonardo himself took her to France, four hundred years ago. The King of France bought her."),
         ("VINCENZO", "What? Nobody told me that...")],
     "THE TRUTH", "truth"),
    (7, [("JUDGE", "Vincenzo Peruggia. You stole the Mona Lisa."),
         ("VINCENZO", "I did it for Italy!"),
         ("JUDGE", "One year and fifteen days in prison.")],
     "THE TRIAL, 1914", "trial"),
    (7, [("VINCENZO", "In the end, I spent only about seven months in prison. Many Italians called me a hero."),
         ("WOMAN", "She's back! The Mona Lisa is back in Paris!")],
     "JANUARY 1914", "return"),
    (7, [("VINCENZO", "Before me, she was just one beautiful painting among many. After me, she became the most famous painting in the world."),
         ("VINCENZO", "So tell me. Was I a thief... or a hero? Write it in the comments, and subscribe for more true stories.")],
     "THIEF OR HERO?", "end"),
]

if __name__ == "__main__":
    words = sum(len(l.split()) for x in S for _, l in x[1])
    md = [f"# {TITLE}\n", f"Hook: {HOOK_VOICE[0]}: {HOOK_VOICE[1]}\n"]
    ch = None
    for i, (c, ls, ttl, key) in enumerate(S, 1):
        if c != ch:
            md.append(f"\n## {('CHAPTER %d: ' % c + CHAPTERS[c]) if c else 'COLD OPEN'}\n")
            ch = c
        md.append(f"\n**Scene {i}** ({key}) — on screen: {ttl}\n")
        md += [f"- **{NAMES[w]}:** {l}\n" for w, l in ls]
    open(os.path.join(DIR, "script.md"), "w").write("".join(md))
    print(len(S), "scenes,", words, "words")
