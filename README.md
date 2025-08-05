# Mucki and Koda - Friendship Game

A light-hearted terminal game about rivalry, snacks, and becoming best friends - one paw at a time.

---

## Description
A simple terminal-based game written in Python as part of my Coding Competition Project for University.
The story follows two pets - Mucki the cat and Koda the puppy - as they navigate their new life together.
The player's choices shape the evolving friendship between them.
Some chapters are based on real-life experiences.

---

## Installation
1. **Python 3.8+**
2. Install the required library: `pip install pillow`
3. Run the game: `main.py`
> Works best in a terminal that supports `shutil.get_terminal_size()`.

---

## Usage
- When the game starts, you'll see a menu with 4 options:
  - `Play`: Begin the game by choosing Mucki or Koda.
  - `Show Stats`: View your saved unlocked trait achievements.
  - `Paw-Gallery`: Browse a curated collection of real-life pet photos used for inspiration and flavor.
  - `Quit`: Exit the game.
- Play through 7 short chapters, each with 3 choices.
- Each choice affects the **Pawmeter** and contributes to visible and hidden traits.
- Try to reach *at least* "Good Friends" status by the end!

---

## Saving Achievements
At the end of the game, if the player **unlocks any hidden traits or secret trait combos**, they will be prompted with the option to save their discovery in a stats file.
- If accepted, a file named `stats_<playername>.txt` will be created (e.g., `stats_Melda.txt`).
- The entry will include:
  - The current **data and time**
  - The **player's name**
  - The **hidden trait** or **secret trait combo** they discovered
  - If a **secret trait combo** was found, its **rarity** will also be noted

This lets players track special accomplishments across playthroughs - like a quiet hall of fame for curious explorers.

---

## Features
- Normal traits are visible during gameplay.
- Hidden traits and trait combos are revealed after the game ends.
- A dynamic **Pawmeter** appears after each chapter, visualizing the current friendship level.
- Designed with replayability and combo logic in mind.
- See `design/game_flow_sketch.jpeg` for the full visual layout and trait system planning.

---

## Status
- ✔ Full story content
- ✔ Implemented trait logic and hidden combos
- ✔ Built Pawmeter graphics
- ✔ Final score + secret trait evaluation included
- ✔ Player stats can be saved and reviewed
- ✔ Fully cleaned and documented codebase

---

## Licence

This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0.
If a copy of the MPL was not distributed with this file, you can obtain one at [mozilla.org/MPL/2.0](https://www.mozilla.org/MPL/2.0/).