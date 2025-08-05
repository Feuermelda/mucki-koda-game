"""
Defines hidden traits and secret trait combos for Mucki and Koda.

Each hidden trait requires specific thresholds in one or more traits.
Each trait combo represents a unique personality outcome and has a rarity level.
These are evaluated at the end of the game to reward the player based on their choices.
"""

# --- Mucki ---

mucki_hidden_traits = [
    {
        "title": "Fluff of Fury",
        "conditions": {"grudge": range(5, 6)},
        "text": "Beneath the fluff lies fire. Mucki carries every insult like a stone in his chest – not to crumble under, but to build his fortress.",
    },
    {
        "title": "The Velvet Paw",
        "conditions": {"kindness": range(5, 6)},
        "text": "He could've scratched, hissed, or bitten. But instead, he purred. A creature of softness who chose warmth",
    },
    {
        "title": "The Observer in the Shadows",
        "conditions": {"composure": range(2, 3), "authority": range(1, 3)},
        "text": "Mucki didn't crave power - just peace. He stayed out of the spotlight, eyes half closed but always watching. You thought he was dozing. He wasn't. He never missed a thing.",
    },
]

mucki_trait_combos = [
    {
        "title": "Guardian of the Fridge",
        "conditions": {
            "gluttony": range(3, 4),
            "sass": range(3, 4),
            "composure": range(1, 2),
        },
        "text": "No snack escapes his watch. He patrols the kitchen like royalty in a land of crinkly plastic.",
        "rarity": "legendary",
    },
    {
        "title": "Velvet Tyrant",
        "conditions": {
            "authority": range(3, 4),
            "composure": range(2, 3),
            "kindness": range(1, 3),
        },
        "text": "He rules with a flick of the tail and a stare that can curdle milk. Kindness is optional.",
        "rarity": "ultra rare",
    },
    {
        "title": "Grandma's Favorite",
        "conditions": {"kindness": range(3, 6), "gluttony": range(2, 4)},
        "text": "Purrs like a sewing machine and always shows up when the ham hits the table.",
        "rarity": "rare",
    },
    {
        "title": "The Silent Judge",
        "conditions": {"grudge": range(2, 6), "sass": range(3, 4)},
        "text": "He doesn’t strike. He stares. Judgments are passed with a flick of the ear. Meals feel uneasy under his gaze.",
        "rarity": "rare",
    },
    {
        "title": "The Well-Rounded Rascal",
        "conditions": {
            "grudge": range(1, 3),
            "kindness": range(1, 3),
            "sass": range(1, 3),
            "gluttony": range(1, 3),
            "authority": range(1, 3),
            "composure": range(1, 3),
        },
        "text": "An unpredictable feline of many moods. One moment he’s a couch cushion, the next a culinary warlord.",
        "rarity": "ultra rare",
    },
]


# --- Koda ---

koda_hidden_traits = [
    {
        "title": "The Heart on Four Paws",
        "conditions": {"friendliness": range(4, 5)},
        "text": "Some hearts needed time. His never did. He loved first, trusted easily, and waited with open paws.",
    },
    {
        "title": "The Joy Seeker",
        "conditions": {"playfulness": range(4, 5), "pride": range(0, 2)},
        "text": "No pretense, no need to impress. Koda plays not to win, but to feel alive.",
    },
    {
        "title": "The Guardian Pup",
        "conditions": {"bravery": range(4, 5), "impulsiveness": range(0, 2)},
        "text": "The world saw a pup. But beneath the fur was a sentinel. Not loud. Not reckless. Just ready.",
    },
]

koda_trait_combos = [
    {
        "title": "The Unhinged Flower Muncher",
        "conditions": {
            "impulsiveness": range(3, 4),
            "playfulness": range(2, 3),
            "bravery": range(1, 2),
            "pride": range(1, 2),
        },
        "text": "A blur of dirt, petals, and disaster. The garden may never recover. But the joy? Very real.",
        "rarity": "legendary",
    },
    {
        "title": "Sentinel of the Living Room",
        "conditions": {
            "bravery": range(3, 5),
            "friendliness": range(2, 5),
            "pride": range(1, 3),
        },
        "text": "His armor was soft and soaked. His loyalty never wavered. His bark echoed through quiet halls. He never asked for thanks.",
        "rarity": "ultra rare",
    },
    {
        "title": "The Cautious Knight",
        "conditions": {"caution": range(4, 5), "bravery": range(1, 5)},
        "text": "He fears the vacuum but still stands between you and danger. A noble soul in a trembling body.",
        "rarity": "rare",
    },
    {
        "title": "Tornado in a Fur Coat",
        "conditions": {"playfulness": range(3, 5), "impulsiveness": range(2, 4)},
        "text": "Zoomies at dawn. Tail wags at unsafe velocities. Valuables were not consulted.",
        "rarity": "rare",
    },
    {
        "title": "The Goodest Boy",
        "conditions": {
            "bravery": range(1, 3),
            "caution": range(1, 3),
            "friendliness": range(1, 3),
            "playfulness": range(1, 3),
            "impulsiveness": range(1, 3),
            "pride": range(1, 3),
        },
        "text": "He chased the squirrel. He shared his snack. He tripped over a stick. A symphony of chaos and cuddles.",
        "rarity": "ultra rare",
    },
]
