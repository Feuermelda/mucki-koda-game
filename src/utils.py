import os
import random
from datetime import datetime
from PIL import Image
from traits import (
    mucki_hidden_traits,
    mucki_trait_combos,
    koda_hidden_traits,
    koda_trait_combos,
)
from chapters import mucki_chapters, koda_chapters


# ====================
# Game Setup & Display
# ====================


def introduce_characters():
    """
    Introduces the two playable characters and lets the player choose.

    Args:
    None

    Returns:
    int: Integer number of assigned and selected character. Either 1 or 2.
    """

    print("Mucki - His Imperial Fluffness\n")
    print(
        """
    Mucki is no ordinary housecat — he’s a seasoned emperor 
    of the household. 
    His personality is layered: 
    Age has given him wisdom and a sharp eye for justice. 
    He can be astonishingly kind one moment, 
    and fiercely grudging the next. 
    He exudes authority when the moment calls for it, 
    yet carries himself with elegance and restraint. 
    His sass is playful, his gluttony refined. 
    He never loses composure — for Mucki, dignity is not a trait, 
    it’s a lifestyle.\n
    """
    )
    print("Koda - The Tumbling Heart\n")
    print(
        """
    Koda is all bark, wiggles, and wonder — a puppy overflowing with 
    curiosity and emotion. 
    Every moment is a new adventure: 
    he’s brave enough to face brooms and fences, 
    yet cautious when the unknown gets too close. 
    His playfulness is endless, his friendliness sincere. 
    Impulses often win over plans, and pride only shows when he 
    thinks he’s done something smart. He’s not here to dominate; 
    he’s here to be loved — and maybe chew on a few table legs 
    along the way.\n
    """
    )
    while True:
        player_char = (
            input("Choose your character:\nM - Mucki\nK - Koda\n").lower().strip()
        )
        if player_char not in ["k", "m"]:
            print("Invalid choice. Try again.\n")
        else:
            break

    pet = 1 if player_char == "m" else 2
    show_character(pet)

    if pet == 1:
        print("\nYou chose Mucki - The Tomcat\n")
    else:
        print("\nYou chose Koda - The Pup.")

    input("\nPress Enter to Start...")

    return pet


def shuffle_chapters(pet):
    """
    Shuffles all the chapters, except for the first and last for replay variety.

    Args:
    pet (int): The selected character as integer for simplicity.

    Returns:
    dict: Dictionary mapping chapter number to chapter content.
    """

    # selects character-specific chapters and randomizes the middle sequence for variety
    if pet == 1:
        chapters = mucki_chapters
    else:
        chapters = koda_chapters

    # extracts fixed and shuffleable parts
    first_chapter = {1: chapters[1]}
    last_chapter = {7: chapters[7]}

    middle_chapters_keys = [x for x in range(2, 7)]
    random.shuffle(middle_chapters_keys)

    # renumbers and maps shuffled middle chapters to new keys (2-6)
    shuffle_middle = {i + 2: chapters[k] for i, k in enumerate(middle_chapters_keys)}

    # reassembles the full chapter dict
    shuffled_chapters = {}
    shuffled_chapters.update(first_chapter)
    shuffled_chapters.update(shuffle_middle)
    shuffled_chapters.update(last_chapter)

    return shuffled_chapters


def shuffle_answers(shuffled_chapters):
    """
    Shuffles answer options in-place for each chapter (except first/last).

    Args:
    shuffled_chapters (dict): The dictionary of the previously shuffled chapters.

    Returns:
    dict: Returns the updated chapter dictionary.
    """

    for chapter in shuffled_chapters.values():
        if "answers" in chapter:
            random.shuffle(chapter["answers"])

    return shuffled_chapters


def display_chapters(chapter):
    """
    Displays the current chapter.

    Args:
    chapter (dict values): The current chapter's data.

    Returns:
    None
    """

    print(chapter["text"])
    input("Press Enter to continue...")


def display_answers(chapter):
    """
    Displays the answer options with indexed numbers.

    Args:
    chapter (dict values): The current chapter's data.

    Returns:
    None
    """

    print("\nWhat do you do?\n")

    for idx, answer in enumerate(chapter["answers"], start=1):
        print(f"{idx}. {answer["text"]}\n")


# ========================
# Visuals & Output Helpers
# ========================


def show_character(pet):
    """
    Displays a real-life image of the selected character.

    Args:
    pet (int): The selected character as integer

    Returns:
    None
    """

    if pet == 1:
        img_path = os.path.join("..", "assets", "images", "Mucki_Character.jpeg")
    else:
        img_path = os.path.join("..", "assets", "images", "Koda_Character.jpeg")

    if os.path.exists(img_path):
        img = Image.open(img_path)
        img.show()


def show_pawmeter(player_tier):
    """
    Displays an image of the pawmeter based on the player's current friendship level.

    Args:
    player_tier (str): The players current friendship level as string.

    Returns:
    None
    """

    # formats to match filename
    format_tier = player_tier.replace(" ", "_").replace("/", "_").lower()
    image_path = os.path.join("..", "assets", "pawmeter", f"pawmeter_{format_tier}.png")

    if os.path.exists(image_path):
        img = Image.open(image_path)
        img.show()
    else:
        print(f"Pawmeter Image not found for tier: {player_tier}")


def show_image(player_tier):
    """
    Displays an image based on the player's final friendship level.

    Args:
    player_tier (str): The final friendship score tier.

    Returns:
    None
    """

    format_tier = player_tier.replace(" ", "_").replace("/", "_").lower()
    image_path = os.path.join(
        "..", "assets", "images", f"mucki_koda_{format_tier}.jpeg"
    )

    if os.path.exists(image_path):
        img = Image.open(image_path)
        if player_tier == "strangers/enemies":
            img = img.rotate(90, expand=True)
        img.show()


def show_picture(filename):
    """
    Displays the selected image of the listed gallery with real life pictures.

    Args:
    filename (str): The filename of the selected picture as a string.

    Returns:
    None
    """

    img_path = os.path.join("..", "assets", "images", f"{filename}")

    if os.path.exists(img_path):
        img = Image.open(img_path)
        if (filename == "Mucki_Koda_Arrival.jpeg") or (
            filename == "mucki_koda_strangers_enemies.jpeg"
        ):
            img = img.rotate(90, expand=True)
        img.show()
    else:
        print("Sorry, image not found.")


def list_gallery():
    """
    Lists the gallery with all available real life pictures of Mucki and Koda.

    Args:
    None

    Returns:
    None
    """

    mucki_koda_pictures = [
        "Koda_Broom.jpeg",
        "Koda_Broom2.jpeg",
        "Koda_Fence.jpeg",
        "Koda_Flowers.jpeg",
        "Koda_Loves_Leaves.jpeg",
        "Mucki_Breakfast_Time.jpeg",
        "Mucki_Breakfast_Time2.jpeg",
        "mucki_koda_acquaintances.jpeg",
        "Mucki_Koda_Arrival.jpeg",
        "mucki_koda_best_friends.jpeg",
        "mucki_koda_friends.jpeg",
        "mucki_koda_friends_for_life.jpeg",
        "mucki_koda_friends2.jpeg",
        "mucki_koda_good_friends.jpeg",
        "Mucki_Koda_Livingroom.jpeg",
        "mucki_koda_strangers_enemies.jpeg",
        "Mucki_Throne.jpeg",
        "Mucki_Treats.jpeg",
        "Mucki_Grudge.jpeg",
    ]

    for idx, picture in enumerate(mucki_koda_pictures):
        print(f"[{idx}] {picture}")
    while True:
        try:
            player_number = int(input("\nPlease enter the number of the image:\n"))
            if player_number in range(0, len(mucki_koda_pictures)):
                break
        except ValueError:
            print("\nPlease enter a number.\n")

    print(mucki_koda_pictures[player_number])
    show_picture(mucki_koda_pictures[player_number])


# ==================
# Input & Validation
# ==================


def get_player_choice():
    """
    Gets the player's choice of answer. Will validate the input.

    Args:
    None

    Returns:
    choice (int): The number of the choice
    random.randint(1, 3) (int): If the player types an invalid input, it will return a random integer.
    """

    choice = input("Choose an answer:\n")

    if validate_user_input(choice):
        return int(choice)

    # if the player fails to enter a valid number, they will get a snarky response and a random answer chosen.
    random_responses = [
        "Hmm… numbers are hard, huh? Guessing for you.",
        "You blinked. The game chose.",
        "Your typing license has been revoked. Let's spin the wheel.",
        "Fine. Mucki picks one.",
        "Koda fetches choices better than you do.",
        "Did Mucki walk over your keyboard?",
    ]
    print("\n")
    print(random.choice(random_responses))
    return random.randint(1, 3)


def validate_user_input(userinput):
    """
    Validates the user input and checks if the number is an integer.

    Args:
    userinput (str): Player's raw input string to validate as integer 1-3.

    Returns:
    Boolean
    """

    try:
        num = int(userinput)
        if 1 <= num <= 3:
            return True
        else:
            return False

    except ValueError:
        return False


# ===========================
# Game Logic & State Tracking
# ===========================


def update_trait_count(traits_dict, trait):
    """
    Updates the trait dictionary with the selected trait.

    Args:
    traits_dict (dict): Current dictionary of traits and their counts.
    trait (str): Trait selected by the player in the current chapter.

    Returns:
    dict: Updated trait dictionary with incremented count.
    """

    # increments trait count, initializing it to 0 if it doesn't exist yet
    traits_dict[trait] = traits_dict.get(trait, 0) + 1

    return traits_dict


def update_friendship_tier(current_score, amount):
    """
    Updates the friendship tier with the right amount based on the player's answer.

    Args:
    current_score (int): The current friendship score value from 0-100.
    amount (int): The amount added or deducted based on the player's choice of answer.

    Returns:
    level (str): The title of the current friendship level.
    updated_score (int): An integer of the updated friendship score.
    """

    friendship_levels = {
        "strangers/enemies": range(0, 20),
        "acquaintances": range(20, 40),
        "friends": range(40, 60),
        "good friends": range(60, 80),
        "best friends": range(80, 100),
        "friends for life": range(100, 101),
    }

    updated_score = current_score + amount

    # keeps the score between 0 and 100
    updated_score = max(0, min(updated_score, 100))

    # determines which friendship tier the updated score falls into
    for level, score_points in friendship_levels.items():
        if updated_score in score_points:
            return level, updated_score


def check_for_hidden_traits(traits_dict, pet):
    """
    Checks for any unlocked hidden traits at the end of the game.

    Args:
    traits_dict (dict): A dictionary of all the player's achieved traits and their counts.
    pet (int): Integer based on the player's selected character.

    Returns:
    dict: The first unlocked trait (or empty dict if none found).
    """

    trait_unlocked = {}

    if pet == 1:
        hidden_traits = mucki_hidden_traits
    else:
        hidden_traits = koda_hidden_traits

    for hidden in hidden_traits:  # goes through all hidden trait definitions
        counter_cond = 0  # tracks how many trait conditions have been met
        for k, v in hidden.items():
            if k == "conditions":
                for trait, rang in v.items():  # checks each trait-condition pair
                    if (trait in traits_dict.keys()) and (traits_dict[trait] in rang):
                        counter_cond += 1
                    # all conditions satisfied, unlock trait
                    if counter_cond == len(v):

                        trait_unlocked.update(hidden)
                        return trait_unlocked

    return trait_unlocked


def check_for_trait_combo(traits_dict, pet):
    """
    Checks for any unlocked secret trait combo at the end of the game.

    Args:
    traits_dict (dict): A dictionary of all the player's achieved traits and their counts.
    pet (int): Integer based on the player's selected character.

    Returns:
    dict: The first unlocked trait (or empty dict if none found).
    """

    trait_unlocked = {}

    if pet == 1:
        trait_combos = mucki_trait_combos
    else:
        trait_combos = koda_trait_combos

    # trait combo logic is almost identical to hidden trait detection
    for combo in trait_combos:  # goes through all hidden trait definitions
        counter_cond = 0  # tracks how many trait conditions have been met
        for k, v in combo.items():
            if k == "conditions":
                for trait, rang in v.items():  # checks each trait-condition pair
                    if (trait in traits_dict.keys()) and (traits_dict[trait] in rang):
                        counter_cond += 1
                # all conditions satisfied, unlock trait
                if counter_cond == len(v):

                    trait_unlocked.update(combo)

                    return trait_unlocked

    return trait_unlocked


def trait_summary(traits_dict, width):
    """
    Reveals the summary of all the player's achieved normal traits and their scores.

    Args:
    traits_dict (dict): A dictionary of all the player's achieved traits and their counts.
    width (int): The current width of the terminal to apply the layout properly.

    Returns:
    None
    """

    print("\n")
    print("=" * width)
    print("Final Trait Summary".center(width))
    print("=" * width)
    print("\n")
    for trait, value in sorted(traits_dict.items()):
        print(f"{trait.capitalize():<15}: {value:>3}")
    print("_" * width)
    input("\nPress Enter to see if you unlocked any hidden traits or trait combos...")


def save_stats(hidden_trait, combo_unlocked, pet):
    """
    Asks the player if they want to save their unlocked achievements.
    Will only show if the player has either unlocked hidden trait or secret trait combo.

    Args:
    hidden_trait (dict): The dictionary with the hidden trait. Empty if none unlocked.
    combo_unlocked (dict): The dictionary with the trait combo unlocked. Empty if none unlocked.

    Returns:
    None
    """

    # gets current time without microseconds for cleaner display
    current_time = datetime.now().replace(microsecond=0)
    player_name = input("Please enter your name:\n").capitalize().strip()
    log_line = ""
    pet_name = "Mucki" if pet == 1 else "Koda"

    if combo_unlocked:
        log_line = f"[{current_time}] {player_name} as {pet_name} unlocked following secret trait combo: {combo_unlocked['title']} - Rarity: {combo_unlocked['rarity'].title()}\n"

    elif hidden_trait:

        log_line = f"[{current_time}] {player_name} as {pet_name} unlocked following hidden trait: {hidden_trait['title']}\n"

    else:
        return

    check_line = log_line.split("] ", 1)[1]

    try:
        with open(f"stats_{player_name}.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()
    except FileNotFoundError:
        lines = []

    mucki_counter = 0
    koda_counter = 0

    old_logs = lines[2:] if len(lines) >= 2 else lines

    if lines:

        for line in old_logs:

            if check_line.strip() in line.strip():
                print("\nAchievement already achieved.\n")
                return
            else:
                if "Mucki" in line:
                    mucki_counter += 1
                elif "Koda" in line:
                    koda_counter += 1

    if pet_name == "Mucki":
        mucki_counter += 1
    else:
        koda_counter += 1

    header = [
        f"Total Achievements unlocked as Mucki: {mucki_counter}/8\n",
        f"Total Achievements unlocked as Koda: {koda_counter}/8\n\n",
    ]

    all_logs = old_logs + [log_line]

    with open(f"stats_{player_name}.txt", "w", encoding="utf-8") as f:
        f.writelines(header + all_logs)
