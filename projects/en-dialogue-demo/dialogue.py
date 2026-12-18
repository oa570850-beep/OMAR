"""Dialogue test clip (D.B. Cooper): each character has its own Kokoro voice.
SHOTS: (background key, [(speaker, line), ...])."""

VOICES = {  # voice, speed, pitch (pitch < 1 = deeper)
    "NARRATOR": ("am_michael", 0.92, 0.96),
    "COOPER": ("am_onyx", 0.86, 0.90),
    "FLO": ("af_bella", 1.00, 1.03),
    "PILOT": ("am_eric", 0.98, 0.97),
}
COLORS = {"NARRATOR": "FFFFFF", "COOPER": "8E8EFF", "FLO": "FFB4E6", "PILOT": "7FE0FF"}  # ASS BGR hex
NAMES = {"COOPER": "COOPER", "FLO": "FLORENCE", "PILOT": "CAPTAIN"}

SHOTS = [
    ("cabin_wide", [("NARRATOR", "November, 1971. A quiet man in seat 18C hands a note to the flight attendant.")]),
    ("cabin_two", [
        ("FLO", "Oh... thank you, sir. I'll read it later."),
        ("COOPER", "Miss. You'd better look at that note. I have a bomb."),
        ("FLO", "A bomb?!"),
    ]),
    ("cockpit", [
        ("FLO", "Captain! The man in 18C has a bomb! He wants two hundred thousand dollars, and four parachutes!"),
        ("PILOT", "Four parachutes? Okay. Stay calm, Flo. We give him whatever he wants."),
    ]),
    ("cabin_end", [
        ("COOPER", "No funny stuff... or I'll do the job."),
    ]),
    ("night_jump", [
        ("NARRATOR", "Hours later, he jumped into the night... and vanished forever."),
    ]),
]
