"""Long English video (7-9 min, horizontal 16:9): "The Man Who Hijacked a Plane… and Vanished Forever" (D.B. Cooper, 1971).
Told ONLY by the characters (no narrator): every line has its own voice.
S entries: (chapter, [(speaker, line), ...], on-screen title, scene key in anim.py). Chapter 0 = cold open (no chapter card).
VOICES: speaker -> (Kokoro voice, speed, pitch, fx). Run it to write script.md."""
import os

DIR = os.path.dirname(os.path.abspath(__file__))

TITLE = "He Hijacked a Plane, Took $200,000… and Vanished Forever"
HOOK_BIG = ("HE JUMPED", "AND VANISHED!")
HOOK_VOICE = ("AGENT", "He jumped... and vanished!")
HOOK_SCENE = ("jump", 2.4, 6.0)  # (scene key, time, duration) drawn as the hook image
CHAPTERS = {0: "", 1: "THE PASSENGER IN 18C", 2: "THE NOTE", 3: "THE RANSOM", 4: "THE JUMP",
            5: "THE MANHUNT", 6: "THE MONEY IN THE SAND", 7: "WHO WAS D.B. COOPER?"}

VOICES = {
    "COOPER": ("am_onyx", 0.86, 0.90, "deep"),     # the hijacker: deep, slow, calm
    "FLO": ("af_bella", 1.0, 1.03, ""),            # flight attendant Florence Schaffner
    "TINA": ("af_sarah", 1.0, 1.0, ""),            # flight attendant Tina Mucklow
    "PILOT": ("am_eric", 0.98, 0.97, ""),          # Captain William Scott
    "TICKET": ("am_puck", 1.02, 1.0, ""),          # airline ticket agent
    "PASSENGER": ("am_echo", 1.0, 1.0, ""),
    "PRESIDENT": ("bm_george", 0.94, 0.95, "deep"),  # the airline's president
    "AGENT": ("am_adam", 0.97, 0.97, ""),          # FBI agent
    "SKYDIVER": ("am_fenrir", 1.0, 1.0, ""),       # skydiving instructor
    "WORKER": ("am_liam", 1.0, 1.0, ""),           # airline worker with the money
    "SOLDIER": ("bm_daniel", 1.05, 1.0, ""),
    "REPORTER": ("bm_lewis", 1.02, 1.0, ""),
    "FAN": ("af_nicole", 1.0, 1.0, ""),
    "DAD": ("am_michael", 1.0, 1.0, ""),
    "BRIAN": ("am_puck", 1.08, 1.22, ""),          # eight-year-old boy
}
COLORS = {"COOPER": "8E8EFF", "FLO": "FFB4E6", "TINA": "E0A0FF", "PILOT": "7FE0FF", "TICKET": "60B0FF",
          "PASSENGER": "C0E0A0", "PRESIDENT": "6060FF", "AGENT": "FFC080", "SKYDIVER": "80FFB0", "WORKER": "C0C0C0",
          "SOLDIER": "90C090", "REPORTER": "A0FFFF", "FAN": "FF90C0", "DAD": "A0D0FF", "BRIAN": "28C4FF"}
NAMES = {"COOPER": "COOPER", "FLO": "FLORENCE", "TINA": "TINA", "PILOT": "CAPTAIN", "TICKET": "TICKET AGENT",
         "PASSENGER": "PASSENGER", "PRESIDENT": "AIRLINE PRESIDENT", "AGENT": "FBI AGENT", "SKYDIVER": "INSTRUCTOR",
         "WORKER": "AIRLINE WORKER", "SOLDIER": "SOLDIER", "REPORTER": "REPORTER", "FAN": "FAN", "DAD": "DAD", "BRIAN": "BRIAN"}

S = [
    (0, [("COOPER", "November 24th, 1971. Portland, Oregon. The day before Thanksgiving."),
         ("COOPER", "Nobody at this airport knew my real name. And nobody ever would.")],
     "NOVEMBER 24, 1971", "airport"),
    (0, [("PILOT", "Did you feel that? The tail just jerked upward!"),
         ("TINA", "Captain... is he gone? Did he really jump?")],
     "THE PERFECT CRIME?", "storm"),
    (0, [("AGENT", "He hijacked a jet, took two hundred thousand dollars, and jumped into a storm at night."),
         ("AGENT", "More than fifty years later, we still don't know who he was. This is the story of D.B. Cooper.")],
     "D.B. COOPER", "wanted"),

    (1, [("COOPER", "One ticket to Seattle, please. One way."),
         ("TICKET", "Flight 305, leaving at two fifty. And your name, sir?"),
         ("COOPER", "Cooper. Dan Cooper. I'll pay cash."),
         ("TICKET", "Thank you, Mister Cooper. Have a nice Thanksgiving!")],
     "PORTLAND AIRPORT", "counter"),
    (1, [("COOPER", "White shirt. Thin black tie. A raincoat. And this black briefcase, which never leaves my hand."),
         ("COOPER", "Nobody looks twice at a quiet businessman.")],
     "\"DAN COOPER\"", "portrait"),
    (1, [("PASSENGER", "Busy flight today, huh? Everybody's going home for the holiday."),
         ("COOPER", "Mm-hm. Seat 18C. The last row."),
         ("PASSENGER", "Quiet guy...")],
     "SEAT 18C", "boarding"),
    (1, [("FLO", "Can I get you anything to drink, sir?"),
         ("COOPER", "Bourbon and soda, please."),
         ("FLO", "Coming right up. We'll be taking off in a minute.")],
     "2:50 PM", "drink"),

    (2, [("COOPER", "Miss. This is for you."),
         ("FLO", "Oh... thank you, sir.")],
     "THE NOTE", "note"),
    (2, [("FLO", "Another businessman giving me his phone number. I'll read it later."),
         ("FLO", "Into the purse you go.")],
     "A PHONE NUMBER?", "purse"),
    (2, [("COOPER", "Miss. You'd better look at that note. I have a bomb."),
         ("FLO", "A... a bomb? Sir, is this a joke?"),
         ("COOPER", "No, miss. This is no joke.")],
     "\"I HAVE A BOMB\"", "whisper"),
    (2, [("COOPER", "Sit down next to me. Now look inside. Don't scream."),
         ("FLO", "Red sticks... wires... a big battery. Oh my God."),
         ("COOPER", "One wire... and this whole plane goes up.")],
     "THE BRIEFCASE", "briefcase"),
    (2, [("COOPER", "Write this down. Two hundred thousand dollars, in twenty-dollar bills. Four parachutes. And a fuel truck waiting in Seattle."),
         ("COOPER", "No funny stuff... or I'll do the job."),
         ("FLO", "Yes, sir. I'll tell the captain.")],
     "THE DEMANDS", "demands"),
    (2, [("FLO", "Captain! The man in 18C has a bomb! He wants two hundred thousand dollars and four parachutes!"),
         ("PILOT", "Okay, Flo. Stay calm. I'm calling the ground right now."),
         ("PILOT", "Seattle, this is Flight 305. We have a hijacking.")],
     "THE COCKPIT", "cockpit"),

    (3, [("PRESIDENT", "Give the man everything he wants. The money, the parachutes, all of it."),
         ("PRESIDENT", "I will not risk a bomb on a plane full of people."),
         ("PRESIDENT", "Call the bank. Call the FBI. Get that money together, fast.")],
     "THE AIRLINE'S DECISION", "boss"),
    (3, [("PILOT", "Ladies and gentlemen, this is your captain. We have a small mechanical problem."),
         ("PILOT", "We'll be circling over Seattle for a little while. Thank you for your patience.")],
     "CIRCLING FOR 2 HOURS", "circling"),
    (3, [("PASSENGER", "A mechanical problem? We've been flying in circles for two hours!"),
         ("COOPER", "Look out the window. That's McChord Air Force Base, down there."),
         ("PASSENGER", "Huh. You know this area pretty well.")],
     "NOBODY KNEW", "passengers"),
    (3, [("AGENT", "Ten thousand twenty-dollar bills. Before this money leaves the building, photograph every single one."),
         ("AGENT", "I want every serial number on record. If this man ever spends one of these bills, we will find him.")],
     "THE FBI", "fbi_money"),
    (3, [("SKYDIVER", "He refused the military parachutes? Smart man."),
         ("SKYDIVER", "He wants civilian ones, with ripcords he can pull himself. This guy knows something about jumping."),
         ("SKYDIVER", "And one of the four is a dummy, a training chute sewn shut. I hope he doesn't pick that one.")],
     "FOUR PARACHUTES", "parachutes"),
    (3, [("PILOT", "Five thirty-nine PM. We're on the ground in Seattle."),
         ("COOPER", "Park far from the terminal, somewhere bright. And keep everybody away from this plane.")],
     "SEATTLE, 5:39 PM", "landing"),
    (3, [("WORKER", "Here's your money, sir. Two hundred thousand dollars. Count it if you want. It's heavy!"),
         ("COOPER", "Good. Now bring the parachutes."),
         ("COOPER", "Thank you. Now let the passengers go. All of them.")],
     "THE EXCHANGE", "exchange"),

    (4, [("COOPER", "Now listen carefully. Fly to Mexico City. Stay under ten thousand feet. Landing gear down."),
         ("COOPER", "And take off with the back stairs open."),
         ("PILOT", "Sir, we can't take off with the stairs down. It's too dangerous!"),
         ("COOPER", "Then we stop in Reno for fuel. Let's go.")],
     "STRANGE ORDERS", "orders"),
    (4, [("PILOT", "Low and slow, with the gear down... we'll burn fuel like crazy."),
         ("PILOT", "We'll never reach Mexico without stopping. Reno, then.")],
     "DESTINATION: MEXICO?", "mexico_map"),
    (4, [("PILOT", "Seven forty PM. Taking off for Reno."),
         ("PILOT", "Rain, wind, total darkness. God help us.")],
     "7:40 PM", "takeoff_night"),
    (4, [("COOPER", "Go to the cockpit, miss. Close the curtain, and stay there."),
         ("TINA", "Please... when you go, take the bomb with you."),
         ("COOPER", "I will."),
         ("TINA", "Captain... he's all alone back there now.")],
     "ALONE IN THE CABIN", "alone"),
    (4, [("PILOT", "A red light! The back stairs are open!"),
         ("PILOT", "Is everything okay back there? Is there anything we can do?"),
         ("COOPER", "No!")],
     "8:00 PM", "red_light"),
    (4, [("PILOT", "Eight thirteen. The tail just jumped up..."),
         ("PILOT", "And then... nothing. Only the sound of the wind.")],
     "8:13 PM", "jump"),
    (4, [("COOPER", "So... did I survive that jump? And what will they find on that plane?"),
         ("COOPER", "Before you find out, subscribe to the channel. It really helps more than you think.")],
     "SUBSCRIBE", "follow"),

    (5, [("AGENT", "Reno, ten fifteen PM. Go, go, go!"),
         ("AGENT", "The cabin is empty! Search under every seat! He's gone!"),
         ("PILOT", "Gone? But we never stopped flying!")],
     "RENO, NEVADA", "empty"),
    (5, [("AGENT", "The money's gone. Two parachutes are gone."),
         ("AGENT", "All he left was his black clip-on tie, a tie clip, and eight cigarette butts."),
         ("AGENT", "That tie is the only real piece of him we have.")],
     "WHAT HE LEFT BEHIND", "tie"),
    (5, [("SOLDIER", "Spread out! Search every inch of this forest!"),
         ("SOLDIER", "Nothing here, sir! No body, no parachute, no money!"),
         ("SOLDIER", "Four hundred soldiers, sir, and this forest is enormous."),
         ("AGENT", "Keep looking. He has to be somewhere.")],
     "THE MANHUNT", "manhunt"),
    (5, [("REPORTER", "Breaking news! The hijacker, D.B. Cooper, is still missing!"),
         ("REPORTER", "His real name was Dan Cooper. But a reporter made a mistake... and now the whole world calls him D.B. Cooper."),
         ("FAN", "Go, Cooper! There are songs about him, even T-shirts! I hope he got away with it!")],
     "A LEGEND IS BORN", "legend"),

    (6, [("DAD", "February 1980. What a day for a picnic, kids! Right here by the river."),
         ("BRIAN", "Dad, can I clear the sand and make the campfire?"),
         ("DAD", "Go ahead, Brian.")],
     "COLUMBIA RIVER, 1980", "river"),
    (6, [("BRIAN", "Dad! Dad! Look! Money! Lots of old money!"),
         ("DAD", "Twenty-dollar bills... all rotten and stuck together. Brian, don't touch it!"),
         ("BRIAN", "Is it treasure, Dad?"),
         ("DAD", "I think we'd better call the police.")],
     "$5,800 IN THE SAND", "found"),
    (6, [("AGENT", "Let me check the serial numbers..."),
         ("AGENT", "They match. They match! This is Cooper's money!")],
     "IT MATCHES!", "match"),
    (6, [("AGENT", "But how did it end up on this beach, so far from where he jumped? Did he bury it? Did the river carry it?"),
         ("AGENT", "And where is the rest of the money?")],
     "THE REST IS MISSING", "missing"),

    (7, [("AGENT", "Over eight hundred suspects. Soldiers, skydivers, even men who confessed on their deathbeds."),
         ("AGENT", "Some of them even looked like the drawing. But not one of them could be proven.")],
     "800+ SUSPECTS", "suspects"),
    (7, [("AGENT", "There's one strange clue. Dan Cooper was also the hero of a French comic book."),
         ("AGENT", "A pilot... who jumps out of planes. Did our man read it somewhere abroad? We'll never know.")],
     "A COMIC BOOK HERO", "comic"),
    (7, [("AGENT", "Most of us believe he died that night. Rain, darkness, a business suit, loafers, and a wild forest below. And the money? Except for the bills on that beach, not one has ever turned up."),
         ("COOPER", "Or maybe... I didn't.")],
     "DID HE SURVIVE?", "survive"),
    (7, [("AGENT", "In 2016, after forty-five years, the FBI stopped actively investigating."),
         ("AGENT", "The case is closed. But it was never solved.")],
     "CASE CLOSED", "closed"),
    (7, [("AGENT", "Bags on the table, please. Next!"),
         ("PASSENGER", "Why do we need all these security checks now?"),
         ("AGENT", "Because of men like D.B. Cooper.")],
     "AIRPORTS CHANGED FOREVER", "security"),
    (7, [("COOPER", "So, what do you think? Did I die in that forest... or did I get away with it?"),
         ("COOPER", "Tell me in the comments. And subscribe, for more incredible true stories.")],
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
