import random
import copy
import time
import json

colour_com = {
}
guess_dict = {
}

def get_input():
    user_input = input().lower().strip()
    return user_input

def welcome():
    print("Welcome to Mastermind, type 's' to start!")
    while True:
        if get_input() == "s":
            break
        else:
            print("Please type 's' to begin")

names_list = []

def get_user():
    with open ("data.json") as f:
        data = json.load(f)

        print("\nChoose from list of current users or type 'create new'")
        for x in data:
            names_list.append(x["name"])
            print(x["name"])

    while True:
            user = get_input()
            if user in names_list:
                break
            elif user == "create new":
                new_profile, new_name = create_new()
                data.append(new_profile)
                user = new_name
                names_list.append(user)
                break
            else:
                print("Choose from list of current users or type 'create new'")
    return user, data, names_list

def create_new():
    print("\nPlease enter your name:")
    new_name = get_input()
    new_profile = {"name": new_name, "easytime": "n/a", "mediumtime": "n/a", "hardtime": "n/a"}
    return new_profile, new_name

def instructions():
    print("\nDo you know how to play Mastermind?(yes/no)")
    while True:
        know = get_input()
        if know == "yes":
            break
        if know == "no":
            print("""
\nWelcome to Mastermind!

In this game, the computer will choose a secret code made up of coloured pegs.
Your goal is to guess the exact sequence before you run out of turns!

Difficulty settings:
- Easy:   4-colour code, 4 possible colours (R, Y, G, B), 8 guesses
- Medium: 4-colour code, 6 possible colours (R, Y, G, B, O, P), 10 guesses
- Hard:   6-colour code, 6 possible colours (R, Y, G, B, O, P), 10 guesses

After each guess, you'll receive clues:
⬛ = right colour in the right position  
⬜ = right colour in the wrong position  

Use these clues to deduce the secret code before your guesses run out!
""")
            break
        else:
            print("Please enter yes or no")

def get_difficulty():
    print("\n\nWhat difficulty would you like to play?\nEasy =\nCode Length 4, 4 Colour options, 8 guesses\n\nMedium =\nCode Length 4, 6 Colour options, 10 guesses\n\nHard =\nCode Length 6, 6 Colour options, 10 guesses")
    while True:
        difficulty = get_input()
        if difficulty ==  "easy":
            round_limit = 9
            colour_count = 4
            code_length = 5
            break
        if difficulty == "medium":
            round_limit = 11
            colour_count = 6
            code_length = 5
            break
        if difficulty == "hard":
            round_limit = 11
            colour_count = 6
            code_length = 7
            break
        else:
            print("Please enter easy, medium, hard")
    return difficulty, round_limit, colour_count, code_length

def get_colours(code_length, colour_count):
    for x in range(1, code_length):
        colour_com[x] = random.randint(1, colour_count)

    for x in colour_com:
        match colour_com[x]:
            case 1:
                colour_com[x] = "r"
            case 2:
                colour_com[x] = "y"
            case 3:
                colour_com[x] = "g"
            case 4:
                colour_com[x] = "b"
            case 5:
                colour_com[x] = "o"
            case 6:
                colour_com[x] = "p"
    return colour_com

def display_colours():
    for x in colour_com.values():
        print(x.capitalize(), end = "")

def display_peg_list():
    for x in peg_list:
        print(x, end = "")

def get_guess(difficulty, code_length):
    if difficulty == "easy":
        print("Please enter your guess as a string of 4 letters (e.g. RGBB for red, green, blue)\nThe four colour choices are R, Y, G, B")
    if difficulty == "medium":
        print("Please enter your guess as a string of 4 letters (e.g. RGBB for red, green, blue)\nThe six colour choices are R, Y, G, B, O, P")
    if difficulty == "hard":
        print("Please enter your guess as a string of 6 letters (e.g. RGBBYP for red, green, blue, yellow, purple)\nThe six colour choices are R, Y, G, B, O, P")

    while True:
        gs_valid = True
        guess = get_input().replace(" ", "")
        if len(guess) != (code_length - 1):
            if difficulty != "hard":
                print("Please ensure your guess is 4 letters long")
                gs_valid = False
            else:
                print("Please ensure your guess is 6 letters long")
                gs_valid = False
        if difficulty == "easy":
            for x in guess:
                if x not in ("r", "y", "g", "b"):
                    print("A letter outside of RYGB was entered, please reenter your guess:")
                    gs_valid = False
                    break
        if difficulty != "easy":
            for x in guess:
                if x not in ("r", "y", "g", "b", "o", "p"):
                    print("A letter outside of RYGBOP was entered, please reenter your guess:")
                    gs_valid = False
                    break            
        if gs_valid == True:
            break
    return guess

def get_guess_dict(difficulty, code_length):
    guess = get_guess(difficulty, code_length)
    for x, y in enumerate(guess, start = 1):
        guess_dict[x] = y
    return guess_dict

def mark_blacks():
    for x in guess_dict.keys():
        if guess_dict[x] == colour_com[x]:
            peg_list.append("\u2B1B")
            guess_dict.update({x: "x"})
            temp_colour.update({x: "x"})
    return peg_list, temp_colour, guess_dict

tc_count = {
}

times_used = {
}

def mark_whites():

    for x in temp_colour:   #set tc count = 0 for remaining colours in the temp_colour dic
        match temp_colour[x]:
            case "r":
                tc_count[temp_colour[x]] = int(0)
            case "y":
                tc_count[temp_colour[x]] = int(0)
            case "g":
                tc_count[temp_colour[x]] = int(0)
            case "b":
                tc_count[temp_colour[x]] = int(0)
            case "o":
                tc_count[temp_colour[x]] = int(0)
            case "p":
                tc_count[temp_colour[x]] = int(0)

    for x in temp_colour:    #count the remaining instances of colours in temp_colour dic
        match temp_colour[x]:
            case "r":
                tc_count[temp_colour[x]] += int(1)
            case "y":
                tc_count[temp_colour[x]] += int(1)
            case "g":
                tc_count[temp_colour[x]] += int(1)
            case "b":
                tc_count[temp_colour[x]] += int(1)
            case "o":
                tc_count[temp_colour[x]] += int(1)
            case "p":
                tc_count[temp_colour[x]] += int(1)

    for x in guess_dict:
        if guess_dict[x] != "x":     #adds the remaining colours to a dic with a counter
            if guess_dict[x] in temp_colour.values():
                times_used[guess_dict[x]] = int()
            
    for x in guess_dict:
        if guess_dict[x] != "x":                         #comp logic
            if guess_dict[x] in temp_colour.values():
                if times_used[guess_dict[x]] < tc_count[guess_dict[x]]:
                    times_used[guess_dict[x]] += 1
                    peg_list.append("\u2B1C")
        
    return tc_count, times_used, peg_list

def comp_score(totaltime, difficulty, data, names_list, user):
    pos = names_list.index(user)
    stats_dict = data[pos]

    match difficulty:
        case "easy":
            try:
                if float(totaltime) < stats_dict["easytime"]:
                    stats_dict["easytime"] = totaltime
            except:
                stats_dict["easytime"] = totaltime

        case "medium":
            try:
                if float(totaltime) < stats_dict["mediumtime"]:
                    stats_dict["mediumtime"] = totaltime
            except:
                stats_dict["mediumtime"] = totaltime

        case "hard":
            try:
                if float(totaltime) < stats_dict["hardtime"]:
                    stats_dict["hardtime"] = totaltime
            except:
                stats_dict["hardtime"] = totaltime
    return stats_dict, pos

def view_leaderboard(stats_dict):
    print("\nWould you like to see your stats? (yes or no)")
    stat_dec = get_input()
    if stat_dec == "yes":
        print(f"\n\nEasy mode best time: {stats_dict["easytime"]}s\nMedium mode best time: {stats_dict["mediumtime"]}s\nHard mode best time: {stats_dict["hardtime"]}s")

#--------------------------------------------------------

welcome()
instructions()
user, data, names_list = get_user()

while True:
    difficulty, round_limit, colour_count, code_length = get_difficulty()
    colour_com = get_colours(code_length, colour_count)
    rnd_cnt = int(0)

    time1  = time.time()

    while True:
        temp_colour = copy.deepcopy(colour_com)
        peg_list = []
        rnd_cnt += 1
        if rnd_cnt == round_limit:
            print("No more guesses, the code was:")

            totaltime = "n/a"
            stats_dict, pos = comp_score(totaltime, difficulty, data, names_list, user)

            display_colours()
            break
        else:
            print(f"\n\nGuess {rnd_cnt}")
            print(colour_com)
            guess_dict = get_guess_dict(difficulty, code_length)
            peg_list, temp_colour, guess_dict = mark_blacks()
            tc_count, times_used, peg_list = mark_whites()
            
            if peg_list == ["\u2B1B","\u2B1B","\u2B1B","\u2B1B"]:
                win = True
            elif peg_list == ["\u2B1B","\u2B1B","\u2B1B","\u2B1B","\u2B1B","\u2B1B"]:
                win = True
            else:
                win = False
                
            if win == True:
                print("\nYou win! The code was:")
                display_colours()

                time2 = time.time()
                totaltime = round(time2 - time1, 2)

                stats_dict, pos = comp_score(totaltime, difficulty, data, names_list, user)

                print(f"\nYour time was {totaltime}s")
                break
            else:
                display_peg_list()

    print("\n\nWould you like to play again? (yes or no)")
    while True:
        again = get_input()
        if again == "yes":
            print("Have fun!")
            break
        elif again == "no":
            view_leaderboard(stats_dict)
            print("\nHope you had fun!")
            
            data[pos] = stats_dict

            with open ("data.json", "w") as f:
                json.dump(data, f)
            break
        else:
            print("Please enter yes or no")
    if again == "no":
        break


# print(f"guess_dict:{guess_dict}\ntemp_colour:{temp_colour}\n{peg_list}")   for checking mark blacks
# print(f"guess_dict:{guess_dict}\ntemp_colour:{temp_colour}\ntimes_used:{times_used}\ntc_count:{tc_count}\n{peg_list}")    for checking mark whites

# extreme 15s per guess???


# 1. High Scores / Stats File
# Why: Saves data between sessions; natural after replay system.
# Concepts: File handling (open/write/read), data persistence

# 2. Player Profiles
# Why: Adds structured player data on top of scores.
# Concepts: Dictionaries, nested data, file integration

# 3. Better Interface / Table Formatting
# Why: Makes results readable; practice formatting.
# Concepts: f-strings, string alignment, text-based UI

# 4. Hint System
# Why: Adds branching game logic; use randomness strategically.
# Concepts: Logic flow, random choice, state tracking

# 5. Split into Multiple Files
# Why: Structure long programs; maintainable code.
# Concepts: Modular programming, custom imports, file structure

# 6. Refactor into Classes
# Why: Cleanly bundle game state with OOP.
# Concepts: Classes, init, methods, encapsulation

# 7. GUI Version (Tkinter)
# Why: Event-driven shift from console; do last.
# Concepts: GUI design, events, widgets, program structure