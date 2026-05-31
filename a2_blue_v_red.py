"""
CP5639 Assignment 2
Blue v Red
Student Name: B M Nahid Hasan Adnan
Date started: 01/04/2026

Pseudocode:

function main()
    print welcome message
    wins = 0
    losses = 0
    initialise_csv()
    print menu
    get choice
    while choice != MENU_QUIT
        if choice == MENU_PLAY
            game_result = play_game()
            if game_result
                wins = wins + 1
            else
                losses = losses + 1
        else if choice == MENU_STATS
            show_stats(wins, losses)
        else if choice == MENU_ANALYSIS
            show_data_analysis()
        else
            print invalid choice message
        print menu
        get choice
    if wins > losses
        print farewell champion message
    else
        print better luck next time message


function play_game()
    number_of_players = get_valid_number(prompt, MIN_PLAYERS, MAX_PLAYERS)
    blue_team = empty list
    for i from 1 to number_of_players
        player_name = get_non_empty_string(prompt)
        add player_name to blue_team
    red_team = load_computer_team(number_of_players)
    while blue_team is not empty and red_team is not empty
        print_teams(blue_team, red_team)
        print who will compete message
        for each name in blue_team (with index)
            print index, name
        player_choice = get_valid_number(prompt, 1, length of blue_team)
        blue_player = blue_team[player_choice - 1]
        red_player = random choice from red_team
        print red chose red_player
        probability_blue = length of blue_player / (length of blue_player + length of red_player)
        winner = compete(blue_player, red_player)
        append round data to CSV file
        if winner == "Blue"
            remove red_player from red_team
            print blue_player wins message
        else
            remove blue_player from blue_team
            print red_player wins message
    print_teams(blue_team, red_team)
    if blue_team is empty
        print red wins game message
        return False
    else
        print blue wins game message
        return True
"""

import random
import csv
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Team size limits for validation
MIN_PLAYERS = 1
MAX_PLAYERS = 10

# File names used throughout the program
NAMES_FILE = "names.txt"
CSV_FILE = "blue_v_red_results.csv"

# Menu choice values
MENU_PLAY = "1"
MENU_STATS = "2"
MENU_ANALYSIS = "3"
MENU_QUIT = "4"


def main():
    """Run the Blue v Red game with a menu loop until the user quits."""
    print("Welcome to Blue v Red (DS version)")

    wins = 0
    losses = 0
    initialise_csv()

    print_menu()
    choice = input("Enter your choice: ")

    while choice != MENU_QUIT:
        if choice == MENU_PLAY:
            game_result = play_game()
            if game_result:
                wins += 1
            else:
                losses += 1
        elif choice == MENU_STATS:
            show_stats(wins, losses)
        elif choice == MENU_ANALYSIS:
            show_data_analysis()
        else:
            print("Invalid choice.")
        print_menu()
        choice = input("Enter your choice: ")

    # Farewell message depends on overall performance
    if wins > losses:
        print("Farewell champion!")
    else:
        print("Goodbye and better luck next time.")


def play_game():
    """
    Play one full game of Blue v Red.
    Return True if Blue wins, False if Red wins.
    """
    number_of_players = get_valid_number(
        "Enter the number of players in each team: ",
        MIN_PLAYERS,
        MAX_PLAYERS
    )

    # Get blue team player names from user input
    blue_team = []
    for i in range(1, number_of_players + 1):
        player_name = get_non_empty_string(f"Enter name for player {i}: ")
        blue_team.append(player_name)

    # Load red team names randomly from the names file
    red_team = load_computer_team(number_of_players)

    while len(blue_team) > 0 and len(red_team) > 0:
        print_teams(blue_team, red_team)
        print("Who will compete for your team?")
        for index, name in enumerate(blue_team, start=1):
            print(f"{index}. {name}")

        # User picks blue player, computer picks red player randomly
        player_choice = get_valid_number(
            f"Choose your player number (1-{len(blue_team)}): ",
            1,
            len(blue_team)
        )
        blue_player = blue_team[player_choice - 1]
        red_player = random.choice(red_team)
        print(f"Red chose {red_player}")

        # Longer name = higher chance of winning this round
        probability_blue = len(blue_player) / (len(blue_player) + len(red_player))
        winner = compete(blue_player, red_player)

        # Save round result to CSV for data analysis
        append_round_to_csv(blue_player, red_player, probability_blue, winner)

        # Remove the losing player from their team
        if winner == "Blue":
            red_team.remove(red_player)
            print(f"{blue_player} (Blue) wins!")
        else:
            blue_team.remove(blue_player)
            print(f"{red_player} (Red) wins :(")

    print_teams(blue_team, red_team)

    if len(blue_team) == 0:
        print("Red wins the game :(")
        return False
    else:
        print("Blue wins the game :)")
        return True


def load_computer_team(size):
    """Read names from the names file and return a random selection for the red team."""
    all_names = []
    with open(NAMES_FILE, "r") as names_file:
        for line in names_file:
            name = line.strip()
            if name != "":  # Skip blank lines
                all_names.append(name)
    return random.sample(all_names, size)


def compete(blue_name, red_name):
    """
    Decide the winner of a round using name length probability.
    Return 'Blue' or 'Red'.
    """
    # Longer name gives a higher probability of winning
    probability_blue = len(blue_name) / (len(blue_name) + len(red_name))
    if random.random() < probability_blue:
        return "Blue"
    return "Red"


def append_round_to_csv(blue_player, red_player, probability_blue, winner):
    """Add one round of data as a new row in the results CSV file."""
    with open(CSV_FILE, "a", newline="") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow([
            blue_player,
            red_player,
            len(blue_player),
            len(red_player),
            probability_blue,
            winner
        ])


def show_stats(wins, losses):
    """Print the number of wins, losses and win percentage so far."""
    total = wins + losses
    if total > 0:
        win_percentage = wins / total * 100
    else:
        win_percentage = 0.0
    print(f"Wins:    {wins:>4}")
    print(f"Losses:  {losses:>4}")
    print(f"Win %:   {win_percentage:>5.1f}")


def show_data_analysis():
    """
    Read the CSV into a DataFrame and display:
    - Blue win rate
    - Average winner name length
    - Four visualization plots
    """
    if not os.path.exists(CSV_FILE):
        print("No data available.")
        return

    results_df = pd.read_csv(CSV_FILE)

    if len(results_df) == 0:
        print("No data available.")
        return

    # Calculate blue win rate as a percentage using numpy mean
    blue_win_rate = np.mean(results_df["winner"] == "Blue") * 100
    print(f"Blue win rate: {blue_win_rate:.2f}%")

    # Use numpy.where to get the winning player's name length each round
    winner_lengths = np.where(
        results_df["winner"] == "Blue",
        results_df["blue_length"],
        results_df["red_length"]
    )
    avg_winner_length = np.mean(winner_lengths)
    print(f"Average winner name length: {avg_winner_length:.2f}")

    plot_name_length_histogram(results_df)
    plot_win_rate_by_name_length(results_df)
    plot_probability_vs_outcome(results_df)
    plot_cumulative_win_rate(results_df)


def plot_name_length_histogram(results_df):
    """Show a histogram of blue player name lengths."""
    plt.figure()
    plt.hist(results_df["blue_length"])
    plt.title("Distribution of Blue Player Name Lengths")
    plt.xlabel("Name Length")
    plt.ylabel("Frequency")
    plt.show()


def plot_win_rate_by_name_length(results_df):
    """Show a bar chart of blue win rate grouped by name length."""
    # Group rounds by blue name length and find win rate for each group
    groups = results_df.groupby("blue_length")
    lengths = []
    win_rates = []
    for length, group in groups:
        lengths.append(length)
        win_rates.append(np.mean(group["winner"] == "Blue"))
    plt.figure()
    plt.bar(lengths, win_rates)
    plt.title("Win Rate by Blue Player Name Length")
    plt.xlabel("Name Length")
    plt.ylabel("Win Rate")
    plt.show()


def plot_probability_vs_outcome(results_df):
    """Show a scatter plot of blue's win probability vs the actual round result."""
    # Convert winner to 1 for Blue and 0 for Red for plotting
    actual_outcomes = []
    for result in results_df["winner"]:
        if result == "Blue":
            actual_outcomes.append(1)
        else:
            actual_outcomes.append(0)
    plt.figure()
    plt.scatter(results_df["probability_blue"], actual_outcomes, alpha=0.5)
    plt.title("Probability of Blue Winning vs Actual Outcome")
    plt.xlabel("Probability Blue Wins")
    plt.ylabel("Actual Outcome (1 = Blue, 0 = Red)")
    plt.show()


def plot_cumulative_win_rate(results_df):
    """Show a line chart of blue's running win rate across all rounds."""
    cumulative_wins = []
    running_total = 0
    # Track running win rate after each round
    for index, result in enumerate(results_df["winner"], start=1):
        if result == "Blue":
            running_total += 1
        cumulative_wins.append(running_total / index)

    round_numbers = []
    for i in range(1, len(results_df) + 1):
        round_numbers.append(i)

    plt.figure()
    plt.plot(round_numbers, cumulative_wins)
    plt.title("Cumulative Win Rate Across Rounds")
    plt.xlabel("Round Number")
    plt.ylabel("Cumulative Win Rate")
    plt.show()


def print_teams(blue_team, red_team):
    """Print both teams on separate lines with names separated by spaces."""
    blue_names = ""
    for name in blue_team:
        blue_names += name + "  "
    red_names = ""
    for name in red_team:
        red_names += name + "  "
    print(f"Blue Team: {blue_names}")
    print(f"Red Team: {red_names}")


def print_menu():
    """Print the main menu options on one line."""
    print(f"{MENU_PLAY}. Play Game | {MENU_STATS}. Show Stats | "
          f"{MENU_ANALYSIS}. Show Data Analysis | {MENU_QUIT}. Quit")


def get_valid_number(prompt, minimum, maximum):
    """
    Ask the user for a number and keep asking until a valid one is entered.
    Return the valid integer.
    """
    value = input(prompt)
    while not value.isdigit() or not (minimum <= int(value) <= maximum):
        print(f"Invalid input. Please enter a number between {minimum} and {maximum}.")
        value = input(prompt)
    return int(value)


def get_non_empty_string(prompt):
    """
    Ask the user for a name and keep asking until they enter something.
    Return the non-empty string.
    """
    value = input(prompt).strip()
    while value == "":
        print("You can't have an empty player name.")
        value = input(prompt).strip()
    return value


def initialise_csv():
    """Create the CSV file with a header row if it does not exist yet."""
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="") as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow([
                "blue_player",
                "red_player",
                "blue_length",
                "red_length",
                "probability_blue",
                "winner"
            ])


if __name__ == "__main__":
    main()
