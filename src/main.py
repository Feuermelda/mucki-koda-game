from utils import (
    get_player_choice,
    shuffle_chapters,
    shuffle_answers,
    display_chapters,
    display_answers,
    update_friendship_tier,
    update_trait_count,
    show_pawmeter,
    check_for_hidden_traits,
    check_for_trait_combo,
    save_stats,
    show_image,
    list_gallery,
    introduce_characters,
    trait_summary,
)

import sys
import os
import shutil


terminal_width = shutil.get_terminal_size(fallback=(80, 20)).columns


def play_game():
    """
    Runs the main game sequence for Mucki and Koda - Friendship Game.

    Handles character selection, chapter progression, trait and score updates,
    image displays, trait summary, hidden trait and trait combo checks,
    and optional achievement saving.
    """

    print("\nNow introducing the main characters:\n\n")

    pet = introduce_characters()  # lets player choose Mucki or Koda

    score = 0
    player_traits = {}

    # randomizes chapter order and answers
    chapters = shuffle_answers(shuffle_chapters(pet))

    # loops through each chapter and handles player choices
    for key, chapter in chapters.items():
        print("\n")
        print(f"--- Chapter {key} ---")
        print("\n")
        display_chapters(chapter)
        display_answers(chapter)
        answer = get_player_choice()
        answer -= 1  # adjusts from 1-based input to 0-based index
        player_traits = update_trait_count(
            player_traits, chapter["answers"][answer]["trait"]
        )
        player_level, score = update_friendship_tier(
            score, chapter["answers"][answer]["score"]
        )
        show_pawmeter(player_level)
        print(f"\nCurrent friendship score: {score}/100\n")
        input("\nPress Enter to continue...")

    print(
        f"\nBased on your current friendship level: {player_level.title()}. You have unlocked this image:\n"
    )
    input("Press Enter to display image...")

    # shows image and display trait summary
    show_image(player_level)
    input("Press Enter to continue...")

    trait_summary(player_traits, terminal_width)

    # checks if any hidden traits or secret trait combos were unlocked
    hidden_trait = check_for_hidden_traits(player_traits, pet)
    trait_combo = check_for_trait_combo(player_traits, pet)

    if hidden_trait or trait_combo:
        if hidden_trait:
            print("\nYou've unlocked the following hidden trait:\n")
            print(f"{hidden_trait["title"]}\n")
            print(f"{hidden_trait["text"]}\n")
        if trait_combo:
            print("\nYou've unlocked the following secret trait combo:\n")
            print(f"{trait_combo["title"]}\n")
            print(f"{trait_combo["text"]}\n")
            print(f"Rarity: {trait_combo["rarity"].title()}\n")

        player_save = (
            input("Want to save unlocked achievements now?\nY for Yes, N for No\n")
            .lower()
            .strip()
        )
        if player_save == "y":
            save_stats(hidden_trait, trait_combo, pet)
    else:
        print("\nSorry, you didn't unlock any hidden traits or secret trait combos.\n")

    print("\nThank you for playing!\n")

    print("\nReturning to main menu...\n")
    input("Press Enter to continue...\n")
    return


intro = True
while True:
    # shows start screen once, then go to main menu loop
    if not intro:
        print("\nWelcome back, friend!")

    print("\n\n")
    while intro:
        print("Welcome to the".center(terminal_width))
        print("=" * terminal_width)
        print("Mucki and Koda - Friendship Game".center(terminal_width))
        print("=" * terminal_width)
        input("\nPress Enter to continue...")
        intro = False

    # Menu: Play, Stats, Gallery, or Quit
    userinput = (
        input(
            "What do you want to do?\nP: Play\nS: Show Stats\nG: Paw-Gallery\nQ: Quit\n"
        )
        .lower()
        .strip()
    )
    if userinput not in ["p", "s", "g", "q"]:
        print("\nInvalid Command.")
        print("Mucki turns his back on you.")
        print("Koda looks disappointed but hopeful.")
        print(
            "They know you can do it. Next time you will be able to choose a valid letter.\n"
        )
        print("_" * terminal_width)
        print("\n" * 2)
    elif userinput == "p":
        play_game()

    elif userinput == "s":
        playername = input("Please enter your name:\n").lower().strip()
        if os.path.exists(f"stats_{playername}.txt"):
            with open(f"stats_{playername}.txt", "r", encoding="utf-8") as f:
                stats = f.readlines()
                print(f"\n{playername.title().capitalize()}'s Stats:\n")
                for idx, stat in enumerate(stats, start=1):
                    print(f"{idx}: {stat}")
        else:
            print(f"Sorry, no stats entry with name {playername}, yet.\n")
        input("Press Enter to get back to Start Menu...\n\n")

    elif userinput == "g":
        print("\nWelcome to the Paw-Gallery\n")

        while True:
            list_gallery()
            player_input = (
                input(
                    "\nWould you like to see more pictures?\nY to continue\nN to exit gallery\n"
                )
                .lower()
                .strip()
            )
            if player_input not in "y":
                print("\n")
                break

    elif userinput == "q":
        print("Goodbye, thanks for visiting!")
        break

sys.exit()
