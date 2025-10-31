import random
import copy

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

def instructions():
    print("\nDo you know how to play Mastermind?(yes/no)")
    while True:
        know = get_input()
        if know == "yes":
            break
        if know == "no":
            print("""
\nWelcome to Mastermind!

The computer has chosen a secret code of 4 colours:
Red (R), Yellow (Y), Green (G), Blue (B)

You have 8 rounds to guess the exact sequence.

After each guess, you'll receive clues:
⬛ = right colour, right position
⬜ = right colour, wrong position

Use these clues to find the correct 4-colour code before your 8th turn!
""")
            break
        else:
            print("Please enter yes or no")

def get_colours():
    for x in range(1, 5):
        colour_com[x] = random.randint(1, 4)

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
    return colour_com

def display_colours():
    for x in colour_com.values():
        print(x.capitalize(), end = "")

def display_peg_list():
    for x in peg_list:
        print(x, end = "")

def get_guess():
    print("Please enter your guess as a string of 4 letters (e.g. RGBB for red, green, blue, blue)\nThe four colour choices are R, Y, G, B")

    while True:
        gs_valid = True
        guess = get_input().replace(" ", "")
        if len(guess) != 4:
            print("Please ensure your guess is 4 letters long")
            gs_valid = False
        for x in guess:
            if x not in ("r", "y", "g", "b"):
                print("A letter outside of RYGB was entered, please reenter your guess:")
                gs_valid = False
                break
        if gs_valid == True:
            break

    return guess

def get_guess_dict():
    guess = get_guess()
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

#--------------------------------------------------------

welcome()
instructions()

while True:
    colour_com = get_colours()
    rnd_cnt = int(0)

    while True:
        temp_colour = copy.deepcopy(colour_com)
        peg_list = []
        rnd_cnt += 1
        if rnd_cnt == 9:
            print("No more guesses, the code was:")
            display_colours()
            break
        else:
            print(f"\n\nGuess {rnd_cnt}")
            guess_dict = get_guess_dict()
            peg_list, temp_colour, guess_dict = mark_blacks()
            tc_count, times_used, peg_list = mark_whites()
            
            if peg_list == ["\u2B1B","\u2B1B","\u2B1B","\u2B1B"]:
                print("\nYou win! The code was:")
                display_colours()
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
            print("Hope you had fun!")
            break
        else:
            print("Please enter yes or no")
    if again == "no":
        break

#print(f"guess_dict:{guess_dict}\ntemp_colour:{temp_colour}\n{peg_list}")   for checking mark blacks
#print(f"guess_dict:{guess_dict}\ntemp_colour:{temp_colour}\ntimes_used:{times_used}\ntc_count:{tc_count}\n{peg_list}")    for checking mark whites