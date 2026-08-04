# Adventure Game - Arabic and English Version
# Created by Nada Rushdi

import time
import random  # Import random module
import sys    # To use exit()


# Prints the given text and pauses for a specified time.
# 2 Parameters:
#   text ("str"): The message to display.
#   delay (float): The time to pause after printing (in second).
def print_pause(text, delay):  
    print(text)
    time.sleep(delay)


total_score = 0  # Global varible to store the game score.


# This function checks if the player's score has dropped to zero or below.
# If true, it ends the game immediately using sys.exit().
def game_over():
    global total_score
    if total_score <= 0:
        print_pause("❌💀 Game Over! You lost all your points", 2)
        print_pause("You failed to escape... " \
                    "forever trapped in the shadows.", 2)
        print_pause("Game Over 🎬", 2)
        print_pause("Your final Score: ", 1)
        print(total_score)
        sys.exit()


def play_again():
    # Asks the player if they want to play again.
    # If 'yes', restarts the game. Otherwise, exits.
    print_pause("DO you want to play again??", 2)
    playing = input("Do you want to play again? (Yes/No)").strip().lower()
    # Make sure the input is lowercase and free of extra spaces.

    # Ensures the user enters a clear yes or no response(valid choice).
    while playing not in ["yes", "no"]:
        print("Invalid choice.")
        playing = input("Please enter yes or no:").strip().lower()

    if playing == "yes":
        start_game()
    else:
        print_pause("Thank you for playing! Goodbye!", 2)
        sys.exit()
        

def start_game():
    # Ensures changes to total_score affect
    # the variable outside the function as well.
    global total_score
    
    total_score = 40  # Initialize the score to 20 as the start of the game.
    print_pause("Welcome to the Adventure Game! 🎮🌟", 1)
    print("You will face many challenges " 
          "and make choices that will affect your score.")
    print("You have 40 points, try to keep them until the end.")
    print("Let's begin!")

    # Ask the player to enter their username and store it in the name varible.
    name = input("Please, Enter your username: ")

    # Ask the player to choose a language,
    # remove spaces and convert to uppercase from the input.
    language = input("Choose your language (EN/AR): ").strip().upper()

    while language not in ["EN", "AR"]:
        print("❌ Invalid choice. Please choose 'EN' or 'AR'.")
        language = input("Choose your language (EN/AR): ").strip().upper()

    # Start the game in the selected language.
    if language == "EN":
       start_game_EN()
    elif language == "AR":
       start_game_AR()

def start_game_EN(): # Starts the English version of the game.
    print_pause(" _Welcome to the game_ 4:44 🎮🕒", 2)
    print_pause("Will you be able to survive until the end?☠️", 3)
    night_1_EN()

def night_1_EN(): # The level_one (part1) in the English version.
    
    # Ensures changes to total_score affect
    # the variable outside the function as well
    global total_score

# Function for what happens when the player tries to open the door(choice1).
    def open_door_EN():
        global total_score
        print_pause("You tried to open the door🚪, but it was locked tightly."\
        " You heard a strange sound behind you.", 2)
        print_pause("What will you do now?", 1)
        print_pause("1. 🚪 Try to open the door again", 1)
        print_pause("2. 🪟 Look out the window", 1)
        print_pause("3. 🪞 Look in the mirror", 1)
        print_pause("4. 💭 Go back to bed and try to sleep again", 1)
        choice = input("Choose an option number:✏️  ")

        while choice not in ["1", "2", "3", "4"]:
            # Loop until the user selects a valid choice.
            print_pause("❌ Invalid choice, please try again.", 1)
            choice = input("Choose an option number:✏️  ")
            
        if choice == "1":
            print_pause("You tried to open the door again🚪...", 2)
            print_pause("but this time there was a voice whispering:", 1)
            print_pause(" 'Don't open!' ", 1)
            print_pause("The scary woman suddenly appeared and caught you!", 2)
            print_pause("You screamed... but no one heard you.", 2)
            print_pause("You are now stuck in this nightmare... forever.", 2)
            sys.exit()

        elif choice == "2":
            look_through_window_EN()
        elif choice == "3":
            look_in_mirror_EN()
        elif choice == "4":
            print_pause(
                "You went back to bed hoping to sleep "
                "and wake up from this strange nightmare.💭",
                2,
            )
            night_2_EN()

# Function for what happens when the player looks through the window(choice2).
    def look_through_window_EN():
        global total_score
        print_pause(
            "You looked out the window 🪟, "
            "the city you know is outside but....why is everything so still?",
            2,
        )
        print_pause("As if time has stopped", 1)
        print_pause("The people, cars, and even animals, " \
        "as if you are looking at a big painting but it is very realistic",
            2)
        print_pause("What will you do now?", 1)
        print_pause("1. 🚪 Try to open the door", 1)
        print_pause("2. 🪟 Look out the window again", 1)
        print_pause("3. 🪞 Look in the mirror", 1)
        print_pause("4. 💭 Go back to bed and try to sleep again", 1)
        choice = input("Choose an option number:✏️  ")

        while choice not in ["1", "2", "3", "4"]:
            # Loop until the user selects a valid choice.
            print_pause("❌ Invalid choice, please try again.", 1)
            choice = input("Choose an option number:✏️  ")
            
        if choice == "1":
            open_door_EN()
        elif choice == "2":
            print_pause("You looked out the window again 🪟, " \
            "but this time you saw something strange approaching you.", 2)
            print_pause("There was a person wearing strange clothes, "
            "and it seemed like he was looking at you.", 2)
            print_pause("Why does this person look so familiar...??", 2)
            print_pause("You felt scared "
            "and decided to step away from the window.", 1)
            print_pause("You gained 5 points!", 1)
            total_score += 5  # Add points based on the player's choice.
            night_2_EN()
        elif choice == "3":
            look_in_mirror_EN()
        elif choice == "4":
            print_pause("You went back to bed hoping to sleep " \
                        "and wake up from this strange nightmare.💭", 2)
            night_2_EN()

    # Function for what happens when the player looks in the mirror(choice3).
    def look_in_mirror_EN():
        global total_score
        print_pause("You looked in the mirror🪞, "
        "and saw another person smiling at you.", 2)
        print_pause("He looked just like you but his eyes were empty.", 2)
        print_pause("You felt scared "
        "and decided to step away from the mirror.", 1)
        print_pause("But he suddenly spoke: Welcome to my loop.🎭", 1)
        print_pause("When the door opens, you must discover the truth "
        "and how to get out of here before the five nights pass "
        "or you will stay with me here forever.", 3)
        print_pause("Nya ha ha ha haaa... creepy laughter🎭", 2)
        print_pause("What will you do now?", 1)
        print_pause("1. 🚪 Try to open the door", 1)
        print_pause("2. 🪟 Look out the window", 1)
        print_pause("3. 🪞 Look in the mirror again", 1)
        print_pause("4. 💭 Go back to bed and try to sleep again", 1)
        choice = input("Choose an option number:✏️  ")

        while choice not in ["1", "2", "3", "4"]:
            # Loop until the user selects a valid choice.
            print_pause("❌ Invalid choice, please try again.", 1)
            choice = input("Choose an option number:✏️  ")

        if choice == "1":
            open_door_EN()
        elif choice == "2":
            look_through_window_EN()
        elif choice == "3":
            print_pause("You looked in the mirror again🪞," \
            " but this time you saw yourself in another place.", 2)
            print_pause("There was another person next to you,"
            " and it seemed like he was trying to help you.", 2)
            print_pause("Why does this person look so familiar....??", 1)
            print_pause("But suddenly, the person disappeared"
            " and you found yourself in the dark room again.", 3)
            total_score += 10  # Add points based on the player's choice.
            print_pause("You gained 10 points!", 1)
            night_2_EN()
        elif choice == "4":
            print_pause("You went back to bed hoping to sleep " \
                        "and wake up from this strange nightmare.💭", 3)
            night_2_EN()

    print_pause("Night 1🌘: The Dark Room", 2)  # The title
    print_pause("You find yourself in a dark room, "
                "with only a bed and a window.", 3)
    print_pause(
        "A strange white light is coming from the window, "
        "not sunlight nor moonlight.",
        3,
    )
    print_pause(
        "The clock shows 4:44 AM🕒, "
        "and the mirror reflects your image in a strange way "
        "as if it reflects someone else who looks like you. ",
        3,
    )

    print_pause("What will you do?", 1)
    # A specific event will occur based on each choice.
    print_pause("1. 🚪 Try to open the door", 1)
    print_pause("2. 🪟 Look out the window", 1)
    print_pause("3. 🪞 Look in the mirror", 1)
    print_pause("4. 💭 Go back to bed and try to sleep again", 1)

    choice = input("Choose an option number:✏️  ")
    while choice not in ["1", "2", "3", "4"]:
        print_pause("❌ Invalid choice, please try again.", 1)
        choice = input("Choose an option number:✏️  ")

    if choice == "1":
        open_door_EN()
    elif choice == "2":
        look_through_window_EN()
    elif choice == "3":
        look_in_mirror_EN()
    elif choice == "4":
        # Going back to bed skips the scene and transitions to night 2.
        print_pause("You went back to bed hoping to sleep " \
                    "and wake up from this strange nightmare.💭", 2)
        print_pause("You lost 20 points.", 1)
        total_score -= 20   # Deduct points based on the player's choice.
        game_over()
        night_2_EN()
        

def night_2_EN():  # The level_two (part2) in the English version.
    global total_score

    # Title and initial scene description
    print_pause("Night 2🌘: The Silent Woman", 2)
    print_pause("You woke up in a dark room," \
    " but this time there was a faint light coming from under the door.", 3)
    print_pause("The clock shows 4:44 AM 🕒 again.", 2)
    print_pause("You approached the door but this time it was already open", 2)
    print_pause("You went outside and found yourself in a strange corridor," \
    " it looks like an abandoned hospital.", 3)
    print_pause("On the wall," \
    " there are pictures of you at different ages and places.", 3)
    print_pause("But at the end of the corridor, stands a scary woman," \
    " silent and unspeaking, but looking very familiar.", 3)
    print_pause("Every time you try to get closer to her..." \
    " the pictures on the wall change, as if warning you of something.", 4)

    print_pause("What will you do now?", 1)
    print_pause("1. come closer to the woman", 1)
    print_pause("2. Try to escape the corridor", 1)
    print_pause("3. Look at the pictures on the wall", 1)
    choice = input("Choose an option number: ")

    while choice not in ["1", "2", "3"]:
        print_pause("❌ Invalid choice, please try again.", 1)
        choice = input("Choose an option number: ")

    if choice == "1":  # Display the action in this choice.
        print_pause("You approached the woman, and suddenly..." \
        " You felt something strange in your heart.", 3)
        print_pause("You felt like you know her," \
        " but you can't remember who she is.", 2)
        print_pause("Suddenly, the pictures on the wall started moving, " \
                    "as if showing you your memories.🌀", 3)
        print_pause("and you saw that woman with you in a lot of pictures..." \
        " she's the same age as you.", 2)
        print_pause("Then the woman suddenly disappeared,"
        " and you found yourself in the dark room again.", 2)
        total_score += 20   # Add points
        print_pause("You gained 20 points!", 2)
        night_3_EN()

    elif choice == "2": # Display the action in this choice.
        print_pause("You tried to escape the corridor" \
        " but the ground started to break under your feet.", 3)
        print_pause("You fell into a deep pit,"
        " and suddenly found yourself in the dark room again.", 2)
        total_score -= 20   # Deduct points
        print_pause("You lost 20 points!", 2)
        game_over()
        night_3_EN()

    elif choice == "3": # Display the action in this choice.
        print_pause("You looked at the pictures on the wall,"
        " and saw yourself in different places.", 2)
        print_pause("But in almost every picture," \
        " that western woman was with you like she was your best friend.", 3)
        print_pause("Suddenly, the pictures started moving"
        " and the wall emptied of pictures then.....", 2)
        print_pause("A message appeared in red liquid on the wall: ", 2)
        print_pause("'Some friends... are doors that only open to hell!'", 2)
        print_pause("Wait.....Is this blood??🩸", 2)
        print_pause("Then the place filled with blood🩸,"
        " and you found yourself in the dark room again.", 3)
        total_score += 20  # Add points
        print_pause("You gained 20 points!", 2)
        night_3_EN()

def night_3_EN():  # The level_three (part3) in the English version.
    global total_score

    # Title and initial scene description
    print_pause("Night 3🌘: The Black Box", 2)
    print_pause("You woke up in the dark room again," \
    " but this time there was a big black thing in the corner.", 3)
    print_pause(".....You went to check it", 2)
    print_pause("And it was an old box..." \
    " covered in dust and locked with a rusty lock.", 3)
    print_pause("A message next to it says:  ", 2)
    print_pause("'Choose carefully, for not everything that opens closes🔒'", 2)

    # Add Randomness
    # Set up an array of elements
    items = ["Golden Key🗝️", "Rusty Scissors",
            "Paper with Strange Symbols", "Nothing"] 
    
    # Randomly select one item the player finds in the room.
    found_item = random.choice(items)

    print_pause("You searched around and found: ", 1)
    print_pause(found_item, 2)

    if found_item == "Golden Key🗝️":
        print_pause("You opened the box... Inside it was a small mirror🪞," \
        " but it doesn't reflect your image....", 3)
        print_pause("It reflects the face of " \
                    "the mysterious woman laughing evilly at you!!", 2)
        print_pause("Then a message appears: ", 2)
        print_pause("'The mirror does not reflect the shape..." \
                     "but the truth.🪞'", 2)
        total_score += 20
        print_pause("You gained 20 points!", 2)
        night_4_EN()
    elif found_item == "Rusty Scissors":
        print_pause("You accidentally cut your finger..." \
        "A drop of blood fell on the box and it opened automatically!", 3)
        print_pause("Inside... a torn picture of you and your friend.", 2)
        print_pause("Wait...." \
        "Isn't your friend the same mysterious woman from the corridor??", 3)
        total_score += 20
        print_pause("You gained 20 points!", 2)
        night_4_EN()
    elif found_item == "Paper with Strange Symbols":
        print_pause("When You touched the paper..." \
        " the box started shaking violently.", 3)
        print_pause("Like something inside it is trying to get out!!", 2)
        print_pause("Then it opened by itself and let out a loud scream..." \
          "that pushed you back!", 3)
        total_score -= 10
        print_pause("You lost 10 points!", 2)
        game_over()
        night_4_EN()
    elif found_item == "Nothing":
        print_pause("You couldn't find anything useful..." \
                    "and the whispering voices increased!!", 3)
        print_pause("You don't earn points tonight..", 2)
        night_4_EN()
        # Transition to the night four.

def night_4_EN():  # The level_four (part4) in the English version.
    global total_score

    # Title and initial scene description
    print_pause("Night 4🌘: The upside down room", 2)
    print_pause("You woke up in the dark room again," \
                "The clock shows 4:44 AM 🕒.", 2)
    print_pause("But this time, the room is upside down!" \
    " Everything is on the ceiling.", 3)
    print_pause("You walk on the ceiling as you hear" \
    " a soft laugh coming from under the hanging bed....", 3)

    print_pause("what will you do now?", 1)
    print_pause("1. Look under the bed", 1)
    print_pause("2. Knocking on the wall looking for a way out", 1)
    print_pause("3. screaming for help", 1)
    choice = input("Choose an option number: ")

    while choice not in ["1", "2", "3"]:
        print_pause("❌ Invalid choice, please try again.", 1)
        choice = input("Choose an option number: ")

    if choice == "1":
        print_pause("You looked under the bed, " \
        "found a doll that looked just like you... but it blinked.", 3)
        print_pause("Suddenly, " \
                    "the doll pounced on you and started laughing!!", 2)
        print_pause("Then she whispered in a low, scary voice... " \
        "The password is:", 2)   # The password which will need it later.
        print_pause(" 'The Raven Always Is There, Observing Relentlessly' ", 3)
        print_pause("Each word begins a path. " \
        "Follow their initials to unveil the truth....", 3)
        print_pause("Don't forget it...", 2)
        print_pause("Then the doll disappeared into the darkness.", 2)
        total_score += 20
        print_pause("You gained 20 points!", 3)

    elif choice == "2":
        print_pause("You knocked on the wall, " \
                    "and a hidden passage opened leading you to the light!",3)
        print_pause("But when you entered," \
        " you found yourself on top of a high building...", 3)
        print_pause("Then...you find a copy of yourself " \
        "going up to the building with that strange woman.",4)
        print_pause("They can't seem to see you... " \
        "like you're a ghost!", 3)
        print_pause("And suddenly... " \
        "that woman pushed your copy off the top of the building.", 3)
        print_pause("I'm sorry, my friend... " \
        "That's what that strange woman said.", 3)
        print_pause("You are now getting closer to the truth.", 2)
        total_score += 30
        print_pause("You gained 30 points!", 3)

    elif choice == "3":
        print_pause("You screamed... but no one answered. " \
                    "Instead, voices started laughing with you!!", 3)
        print_pause("You lost some of your focus "
        "and didn't discover anything.", 2)
        total_score -= 20
        print_pause("You lost 20 points!", 2)
        game_over()
    night_5_EN()  # Transition to the night five.

def night_5_EN():  # The level_five (part5) in the English version.
    global total_score

    # Player chooses one of three mysterious doors.
    print_pause("Night 5🌘: The Three Doors🚪", 2)
    print_pause("You find yourself in front of three doors." \
    " Each door has a strange symbol on it:", 3)
    print_pause("1. A door with a 'eye symbol' 👁️", 1)
    print_pause("2. A door with a 'moon symbol' 🌙", 1)
    print_pause("3. A door with a 'key symbol' 🔑", 1)
    print_pause("You hear a voice whispering: 'The past holds the key.", 3)
    choice = input("Which door will you choose? (1/2/3): ")

    while choice not in ["1", "2", "3"]:
        print_pause("❌ Invalid choice, please try again.", 1)
        choice = input("Which door will you choose? (1/2/3): ")

    if choice == "1":
        # Door1 (eye) requires a password (traitor) to open.
        password = input("The door locked, Enter the password: ")

        # Player has 3 attempts to enter the correct password.
        for i in range(3): 
            if password.strip().lower() == "traitor":
                print_pause("The door opens slowly.....", 2)
                print_pause("You enter the room "
                "and find yourself in another place.", 3)
                print_pause("You find yourself in a room filled with light,"
                " and the mysterious woman is sitting there.", 4)
                total_score += 30
            # Advances to final night and earns 30 points (correct password).
                print_pause("You gained 30 points!", 2)
                final_night_EN()
                break
            else:
                print_pause("❌ Incorrect password, try again.", 1)
                password = input("The door locked, Enter the password: ")

        print_pause("You've exhausted all attempts!" \
        " The door is disappearing...", 3)
        print_pause("You back to the fourth night again!", 2)
        print_pause("Try to find out the password... and come back again.", 2)
        # (Failed) returns to night 4 to search for a password again.
        total_score -= 10
        print_pause("You lost 10 points!", 2)
        game_over()
        night_4_EN()
        return


    elif choice == "2":  # Trick door
        print_pause("You opened the door of the moon...🚪", 2)
        print_pause("But you found yourself surrounded by" \
        " darkness and strange sounds.", 3)
        print_pause("You are back for night 4 !!", 1)
        total_score -= 10
        print_pause("You lost 10 points!", 2)
        game_over()
        night_4_EN()

    elif choice == "3":
        print_pause("The door is locked... but there's a riddle" \
                    "engraved on it Solve it to proceed: 🚪🔎", 3)
        random_riddle_EN()

def random_riddle_EN():
    global total_score

    # Add Randomness
    # Set up an array of riddles
    # Each riddle has a question, four choices, and a correct answer.
    riddles = [
    { "question": "You only have one match. You enter a dark room" \
      " with a candle, a gas lamp, and a stove. Which do you light first?",
      "correct_answer": "the matchstick",
      "choices": ["the matchstick", "the candle", "the gas lamp", "the stove"]},

    { "question": "What can be broken without being touched?",
      "correct_answer": "a promise",
      "choices": ["glass", "a heart", "a promise", "silence"]  },

    { "question": "Ahmed is taller than Sami," \
      " and Sami is taller than Mazen. Who is the shortest?",
      "correct_answer": "Mazen",
      "choices": ["Ahmed", "Sami", "Mazen", "No one"]  },

    { "question": "What fills the entire room but doesn't take up any space?",
      "correct_answer": "light",
      "choices": ["light", "water", "sound", "shadow"] },

    { "question": "It has a neck but no head. What is it?",
      "correct_answer": "a bottle",
      "choices": ["a bottle", "a shirt", "a pen", "a lamp"] }, 
      
    { "question": "What has a face and two hands but no arms or legs?",
      "correct_answer": "clock",
      "choices": ["doll", "robot", "clock", "mirror"]  }  ]

    riddle = random.choice(riddles)  # Randomly select one riddle.
    print_pause("🔍 Riddle:", 1)
    print_pause(riddle["question"], 2)
    print_pause("Your options:", 1)
    print_pause(riddle["choices"], 2)
    # Make sure the input is lowercase and free of extra spaces.
    answer = input("Enter your answer: ✏️ ").strip().lower()

    if answer == riddle["correct_answer"]:
        print_pause("✅ Correct! The door slowly creaks open...", 2)
        print_pause("You step into a room flooded with golden light... " \
        "and there she is. The mysterious woman awaits.", 2)
        total_score += 20
        print_pause("You earned 20 points!", 1)
        final_night_EN()
    else:
        print_pause("❌ Incorrect!" \
                    " The door slams shut and vanishes into thin air!", 2)
        print_pause("You're pulled back into the shadows..." \
        " once again trapped in the darkness.", 2)
        total_score -= 10
        print_pause("You lost 10 points!", 1)
        game_over()
        night_4_EN()  # (failed) returns to night 4.


# The last level that determines whether you will be able to move to the end,
# or lose the game.
def final_night_EN():
    global total_score
    print_pause("You step into the room... the air feels lighter," \
    " as if the end is near.", 2)
    print_pause("The mysterious woman is sitting there," \
                " smiling at you with a sinister grin. 🎭", 3)
    print_pause("The room is filled with mirrors 🪞" \
    " — each one reflecting a different version of you.", 3)
    print_pause("What will you do now?", 1)
    print_pause("1. Approach the woman", 1)
    print_pause("2. Look into the mirrors🪞", 1)
    print_pause("3. Try to escape the room", 1)
    choice = input("Choose an option (1/2/3): ")
    
    while choice not in ["1", "2", "3"]:
        print_pause("❌ Invalid choice. Please try again.", 1)
        choice = input("Choose an option (1/2/3): ")

    if choice == "1":
        print_pause("You slowly walk toward the woman..." \
        " she bursts into eerie laughter and says:", 2)
        print_pause("She is your closest friend...", 2)
        print_pause("Suddenly, a sharp pain strikes your head!", 2)
        print_pause("You collapse to the floor" \
        " as the memories start spinning around you.", 2)
        print_pause("Your darkest memories..." \
        " you've remembered everything now!", 2)
        print_pause("It's time to wake up!", 2)
        print_pause("You gained 20 points!", 2)
        total_score += 20
        ending_EN()   # Win & Transition to the end.

    elif choice == "2":
        print_pause("You gaze into the mirrors🪞" \
        " and see yourself through every phase of your life.", 3)
        print_pause("It's like your memories" \
        " are coming to life before your eyes.", 2)
        print_pause("Suddenly, you see her — the woman — " \
        "pushing you off a rooftop with another man...", 3)
        print_pause("Who is that man?", 1)
        print_pause("He looks... strangely familiar.", 1)
        print_pause("Your head throbs — you've remembered everything!!", 2)
        print_pause("It's time to wake up!🕳️", 1)
        print_pause("You gained 30 points!", 1)
        total_score += 30
        ending_EN()   # Win & Transition to the end.

    elif choice == "3":
        print_pause("You try to escape the room," \
        " but the mirrors begin to shatter and close in around you.🪞", 3)
        print_pause("Suddenly, you're engulfed in complete darkness...", 2)
        print_pause("You hear the woman's voice whisper: ", 1)
        print_pause("'You can't run from the truth...'", 2)
        print_pause("You’ve been swallowed by the darkness..." \
                    " never discovering the full truth.🕳️", 3)
        print_pause("You are trapped here... forever.", 2)
        print_pause("You failed to escape the shadows.☠️", 3)
        sys.exit()   # End the game


# This function shows a random ending based on the player's total score.
# There are happy endings (score >= 110) and sad endings (score < 110).
def ending_EN():  # You win.
    global total_score
    print_pause("You've reached the end... or so you think!", 3)
    print_pause("Now... you know the truth.", 2)

    def ending_1_EN():
        print_pause("You were the victim of a wicked conspiracy...", 2)
        print_pause("It was all just a fight over inheritance!", 2)
        print_pause("Your own brother hired that woman" \
                    " to push you off the building!", 3)
        print_pause("She’s just a hired killer..." \
        " who pretended to be your friend all along.", 2)
        print_pause("........", 3)
        print_pause("You suddenly open your eyes..." \
                    " but you’re not dead?", 2)
        print_pause("You’re back in the same street..." \
                    " the exact moment before the fall!", 3)
        print_pause("A strange watch on your wrist ⌚️ reads: 'RESET'", 2)
        print_pause("You've traveled back in time..." \
        " you have a chance to change your fate... and get revenge!", 3)
        print_pause("But who gave you this chance? And..." \
                    "will you survive this time?", 3)

    def ending_2_EN():
        print_pause("You thought you were the victim of a conspiracy..." \
        " but the truth is far more complicated.", 3)
        print_pause("A woman appears and says:", 2)
        print_pause("'The experiment worked!" \
        " Your mind is finally back online.'", 2)
        print_pause("You realize you were part of" \
                    " a secret dream-control experiment!", 3)
        print_pause("Everything you saw.. was just artificial intelligence.", 2)
        print_pause("But there's a problem:" \
        " the experiment spiraled out of control.", 2)
        print_pause("Will you manage to escape this illusion?" \
                    " Or will you be trapped in it forever?", 3)

    def ending_3_EN():
        print_pause("You start to recall details you never knew existed...", 2)
        print_pause("The face of the man in your dreams... " \
        "your nightmares... every coma vision...", 3)
        print_pause("It was so familiar...", 2)
        print_pause("It was you — but older... " \
        "with pale skin and tired eyes.", 3)
        print_pause("You came back through time... " \
        "trying to save yourself from the fate you endured.", 3)
        print_pause("You tried to change the past... but couldn’t do more.", 3)
        print_pause("You failed once before... "
        "and now you're hoping to save yourself again.", 2)
        print_pause("But the real question is...will you succeed this time?", 3)

    def ending_4_EN():
        print_pause("You slowly open your eyes...", 2)
        print_pause("Bright lights... beeping monitors... a hospital?", 3)
        print_pause("You’ve been in a coma for a long time... " \
        "everything you lived happened inside your mind.", 3)
        print_pause("You were fighting to survive after a terrible accident", 3)
        print_pause("But wait... was it really an accident?", 2)
        print_pause("You look at the doctor... it's him!", 2)
        print_pause("The same man" \
        " who helped the woman push you off the edge.", 3)
        print_pause("He smiles and says:", 2)
        print_pause("'Welcome back... we didn’t expect you to survive.'", 3)
        print_pause("You realize you’re still in their hands..." \
        " the room seals shut... and a drug is injected.", 3)

    def ending_5_EN():
        print_pause("Yes... it was her." \
        " Your friend was the one who pushed you off the building.", 2)
        print_pause("Everything you saw happened inside your mind..." \
        " during a long coma.", 3)
        print_pause("You try to wake up... " \
        "but keep seeing recurring nightmares.", 3)
        print_pause("Everyone around you" \
        " insists you were never in an accident.", 2)
        print_pause("Your friend’s face keeps appearing..." \
        " on strangers’ faces.", 2)
        print_pause("Are you going insane?" \
                    " Or... did you never really wake up?", 2)
        print_pause("Maybe... you’ve drowned in the darkness forever.", 3)

    #  Player has a high score
    happy_endings = [ending_1_EN, ending_2_EN, ending_3_EN]
    #  Player has a low score
    sad_endings = [ending_4_EN, ending_5_EN]

    # Randomly choose one of the endings depending on the player's score.
    if total_score >= 110:
        random.choice(happy_endings)()
    else:
        random.choice(sad_endings)()

    print_pause("Game Over 🎬", 3)
    print_pause("Your score is:", 2)
    print(total_score)
    play_again()


def start_game_AR():  # Starts the Arabic version of the game.
    print_pause("🎮🕒 _مرحبا بك في لعبة _ الساعة 4:44", 2)
    print_pause("☠️هل ستتمكن من النجاة حتى النهاية؟", 3)
    night_1()


def night_1():
    global total_score
    def open_door():
        global total_score
        print_pause(
            "حاولت فتح الباب🚪،"
            " لكنه كان مغلقًا بإحكام. سمعت صوتًا غريبًا خلفك.", 2
        )
        print_pause("ماذا ستفعل الآن؟", 1)
        print_pause("1. 🚪حاول فتح الباب مرة أخرى", 1)
        print_pause("2. 🪟انظر من النافذة", 1)
        print_pause("3. 🪞انظر في المرآة", 1)
        print_pause("4. 💭العودة الى السرير ومحاولة النوم مجدداً", 1)
        choice = input("اختر رقم الخيار:✏️ ")
        while choice not in ["1", "2", "3", "4"]:
            print_pause("❌ خيار غير صحيح، حاول مرة أخرى.", 1)
            choice = input("اختر رقم الخيار:✏️ ")
        if choice == "1":
            print_pause(
                "حاولت فتح الباب مرة أخرى🚪،"
                " ولكن هذه المرة كان هناك صوت يهمس: 'لا تفتح!'",
                2,
            )
            print_pause("شعرت بالخوف وقررت الابتعاد عن الباب.", 1)
            print_pause("لقد خسرت 10 نقاط!", 1)
            total_score -= 10
            night_2()
        elif choice == "2":
            look_through_window()
        elif choice == "3":
            look_in_mirror()
        elif choice == "4":
            print_pause("عدت إلى السرير راغباً في النوم " \
                        "لعلك تستيقظ من هذا الكابوس الغريب.💭", 2)
            night_2()

    def look_through_window():
        global total_score
        print_pause("نظرت من النافذة 🪟،" \
    "كانت المدينة التي تعرفها بالخارج ولكن.... لماذا كل شيء ثابت هكذا؟", 2)
        print_pause("كأن الزمن قد توقف", 1)
        print_pause("الأشخاص، السيارات وحتي الحيوانات،" \
        " كأنك تنظر الى لوحة كبيرة ولكنها واقعية جدا", 2)
        print_pause("ماذا ستفعل الآن؟", 1)
        print_pause("1. 🚪حاول فتح الباب", 1)
        print_pause("2. 🪟انظر من النافذة مرة أخرى", 1)
        print_pause("3. 🪞انظر في المرآة", 1)
        print_pause("4. 💭العودة الى السرير ومحاولة النوم مجدداً", 1)
        choice = input("اختر رقم الخيار:✏️ ")
        while choice not in ["1", "2", "3", "4"]:
            print_pause("❌ خيار غير صحيح، حاول مرة أخرى.", 1)
            choice = input("اختر رقم الخيار:✏️ ")
        if choice == "1":
            open_door()
        elif choice == "2":
            print_pause("نظرت من النافذة مرة أخرى 🪟،" \
            " ولكن هذه المرة رأيت شيئًا غريبًا يقترب منك.", 2)
            print_pause("كان هناك شخص يرتدي ملابس غريبة،" \
            " ويبدو وكأنه ينظر إليك.", 2)
            print_pause("لما هذا الشخص مألوف جدًا...؟؟", 2)
            print_pause("شعرت بالخوف وقررت الابتعاد عن النافذة.", 1)
            print_pause("لقد حصلت على 5 نقاط!", 1)
            total_score += 5
            night_2()
        elif choice == "3":
            look_in_mirror()
        elif choice == "4":
            print_pause("عدت الي السرير راغباً في النوم" \
                        " لعلك تستيقظ من هذا الكابوس الغريب.💭", 2)
            night_2()

    def look_in_mirror():
        global total_score
        print_pause("نظرت في المرآة🪞، " \
"ورأيت شخصًا آخر يبتسم لك. كان يشبهك تمامًا ولكن عينيه كانتا فارغتين.", 3)
        print_pause("شعرت بالخوف وقررت الابتعاد عن المرآة.", 1)
        print_pause(".🎭ولكنه تحدث فجأة قائلا: مرحبا بك في دوامتي", 1)
        print_pause(" عندما يفتح الباب يجب عليك اكتشاف الحقيقة" \
        " وكيفية الخروج من هنا قبل انقضاء الخمس ليال" \
        " والا فستبقي معي هنا الى الأبد.", 3)
        print_pause("🎭نياهاهاهاهااا...أصوات ضحك مخيفة", 1)
        print_pause("ماذا ستفعل الآن؟", 1)
        print_pause("1. 🚪حاول فتح الباب", 1)
        print_pause("2. 🪟انظر من النافذة", 1)
        print_pause("3. 🪞انظر في المرآة مرة أخرى", 1)
        print_pause("4. 💭العودة الى السرير ومحاولة النوم مجدداً", 1)
        choice = input("اختر رقم الخيار:✏️ ")
        while choice not in ["1", "2", "3", "4"]:
            print_pause("❌ خيار غير صحيح، حاول مرة أخرى.", 1)
            choice = input("اختر رقم الخيار:✏️ ")
        if choice == "1":
            open_door()
        elif choice == "2":
            look_through_window()
        elif choice == "3":
            print_pause("نظرت في المرآة مرة أخرى🪞،" \
            " ولكن هذه المرة رأيت نفسك في مكانٍ آخر.", 2)
            print_pause("كان هناك شخصٌ آخر بجانبك،" \
            " وكان يبدو وكأنه يحاول مساعدتك.", 2)
            print_pause("لما هذا الشخص مألوف جداً....؟؟", 1)
            print_pause("ولكن فجأة،" \
            " اختفى الشخص ووجدت نفسك في الغرفة المظلمة مرة أخرى.", 1)
            total_score += 10
            print_pause("لقد حصلت على 10 نقاط!", 1)
            night_2()
        elif choice == "4":
            print_pause("عدت الي السرير راغباً في النوم" \
                        " لعلك تستيقظ من هذا الكابوس الغريب.💭", 2)
            night_2()
    print_pause("الليلة الأولى🌘: الغرفة المظلمة", 4)
    print_pause("تجد نفسك في غرفة مظلمة، لا يوجد بها سوى سرير ونافذة." \
    " ضوء غريب يأتي من النافذة. ضوء أبيض ليس بضوء الشمس ولا حتى القمر.", 3)
    print_pause("الساعة تشير إلى الساعة 4:44 فجراً🕒،" \
    " والمرآة تعكس صورتك بطريقة غريبة كأنها تعكس صورةً لشخص آخر يشبهك.", 3)
    print_pause("ماذا ستفعل؟", 1)
    print_pause("1. 🚪حاول فتح الباب", 1)
    print_pause("2. 🪟انظر من النافذة", 1)
    print_pause("3. 🪞انظر في المرآة", 1)
    print_pause("4. 💭العودة الى السرير ومحاولة النوم مجدداً", 1)
    choice = input("اختر رقم الخيار:✏️ ")
    while choice not in ["1", "2", "3", "4"]:
        print_pause("❌ خيار غير صحيح، حاول مرة أخرى.", 1)
        choice = input("اختر رقم الخيار:✏️ ")

    if choice == "1":
        open_door()
    elif choice == "2":
        look_through_window()
    elif choice == "3":
        look_in_mirror()
    elif choice == "4":
        print_pause("عدت الي السرير راغباً في النوم" \
                    " لعلك تستيقظ من هذا الكابوس الغريب.💭", 2)
        print_pause("لقد خسرت 20 نقاط.", 1)
        total_score -= 20
        game_over()
        night_2()

def night_2():
    global total_score
    print_pause("الليلة الثانية🌘:المرأة الصامتة", 4)
    print_pause("استيقظت في غرفة مظلمة،" \
    " ولكن هذه المرة كان هناك ضوء خافت يأتي من تحت الباب.", 2)
    print_pause("الساعة تشير إلى الساعة 4:44 فجراً🕒 مرة أخرى.", 1)
    print_pause("اقتربت من الباب ولكن هذه المرة كان مفتوحاً بالفعل", 2)
    print_pause("ذهبت الي الخارج" \
    " فإذا بك في ممر غريب، يبدو وكأنه مشفاً مهجور",2)
    print_pause("على الحائط صورك في أعمارٍ وأماكن مختلفة", 2)
    print_pause("ولكن في نهاية الممر تقف امرأة مخيفة،" \
    " تقف صامتة لا تتحدث ولكنها تبدو مألوفةً جداً", 2)
    print_pause("كلما حاولت الاقتراب منها أكثر... " \
    "تغيرت الصور علي الحائط، كأنها تحذرك من شيءٍ ما.", 2)
    print_pause("ماذا ستفعل الآن؟", 1)
    print_pause("1. اقترب من المرأة", 1)
    print_pause("2. حاول الهروب من الممر", 1)
    print_pause("3. انظر إلى الصور على الحائط", 1)
    choice = input("اختر رقم الخيار: ")
    while choice not in ["1", "2", "3"]:
        print_pause("❌ خيار غير صحيح، حاول مرة أخرى.", 1)
        choice = input("اختر رقم الخيار: ")

    if choice == "1":
        print_pause("اقتربت من المرأة، وفجأة شعرت بشيء غريب في قلبك.", 2)
        print_pause("شعرت وكأنك تعرفها، ولكن لا يمكنك تذكر من هي.", 2)
        print_pause("🌀فجأة، بدأت الصور على الحائط " \
        " وكأنها تعرض لك ذكرياتك.", 3)
        print_pause("ورأيت تلك المرأة معك في الكثير من الصور... " \
        "إنها في نفس عمرك", 2)
        print_pause("ثم اختفت المرأة فجأة،" \
        " ووجدت نفسك في الغرفة المظلمة مرة أخرى.", 3)
        total_score += 20
        print_pause("لقد حصلت على 20 نقاط!", 1)
        night_3()
    elif choice == "2":
        print_pause("حاولت الهرب من الممر " \
        "ولكن بدأت الأرض تتحطم تحت قدميك ", 2)
        print_pause("🌀سقطت في حفرة عميقة، " \
        "وفجأة وجدت نفسك في الغرفة المظلمة مرة أخرى.", 3)
        total_score -= 20
        print_pause("لقد خسرت 20 نقاط!", 1)
        game_over()
        night_3()
    elif choice == "3":
        print_pause("نظرت إلى الصور على الحائط، " \
        "ورأيت نفسك في أماكن مختلفة.", 2)
        print_pause("ولكن في كل صورة تقريبا كانت تلك المرأة الغربية" \
        " معك وكأنها صديقتك المقربة.", 3)
        print_pause("فجأة، بدأت الصور تتحرك وتختفي " \
        "حتي فرغ الحائط من الصور ثم.....", 2)
        print_pause(" ظهرت رسالة بسائل احمر علي الحائط: بعض الأصدقاء..." \
                    " أبواب لا تفتح إلا على الجحيم !!", 3)
        print_pause("🩸لحظة.....أهذا دمُ؟؟", 1)
        print_pause("ثم امتلأ المكان بالدم🩸،" \
        " ووجدت نفسك في الغرفة المظلمة مرة أخرى.", 1)
        total_score += 20
        print_pause("لقد حصلت على 20 نقاط!", 1)
        night_3()


def night_3():
    global total_score
    print_pause("الليلة الثالثة🌘: الصندوق الأسود", 1)
    print_pause("استيقظت في الغرفة المظلمة مرة أخرى،" \
    " ولكن هذه المرة كان هناك شيء أسود كبير في الزاوية.", 2)
    print_pause(".....ذهبت لتفقده", 1)
    print_pause("فإذا به صندوق قديم... مغطى بالغبار ومُقفل بقفل صدئ", 2)
    print_pause("!رسالة بجانبه تقول: اختر بعناية، فليس كل ما يُفتح يُغلق ", 2)

    items = ["مفتاح ذهبي", "مقص صدئ", "ورقة بها رموز غريبة", "لا شيء"]
    found_item = random.choice(items)
    print_pause(f"بحثت حولك ووجدت: {found_item}", 2)

    if found_item == "مفتاح ذهبي":
        print_pause("فتحت الصندوق... بداخله مرآة صغيرة🪞،" \
" لكن لا تعكس صورتك بل تعكس وجه المرأة الغامضة وهي تضحك ضحكة خبيثة!!", 2)
        print_pause("ثم تظهر رسالة تقول:", 2)
        print_pause("المرآة لا تعكس الشكل... بل الحقيقة.🪞", 2)
        print_pause("لقد حصلت على 20 نقاط!", 1)
        total_score += 20
    elif found_item == "مقص صدئ":
        print_pause("جرحت إصبعك بالخطأ... " \
                    "قطرة دم سقطت على الصندوق ففتحه تلقائيًا!", 2)
        print_pause("في الداخل... صورة لك ولصديقتك ممزقة", 2)
        print_pause("لحظة.... " \
        "أليست صديقتك هي نفسها تلك المرأة الغريبة من الممر؟؟", 2)
        print_pause("لقد حصلت على 20 نقاط!", 1)
        total_score += 20
    elif found_item == "ورقة بها رموز غريبة":
        print_pause("عندما لمست الورقة... بدأ الصندوق يهتز بقوة", 2)
        print_pause("كأن شيئًا بداخله يحاول الخروج!", 2)
        print_pause("ثم فتح من تلقاء نفسه وأطلق صرخة عالية دفعتك للخلف!", 2)
        print_pause("لقد خسرت 10 نقاط", 1)
        total_score -= 10
        game_over()
    else:
        print_pause("لم تجد شيئًا مفيدًا... وأصوات الهمس زادت.", 2)
        print_pause("لم تكتسب نقاط هذه الليلة.", 1)
    night_4()


def night_4():
    global total_score
    print_pause("الليلة الرابعة🌘: الغرفة المقلوبة", 1)
    print_pause(" استيقظت مجددا في نفس الغرفة، الساعة 4:44", 2)
    print_pause("ولكن هذه المرة، كل شيء مقلوب!", 2)
    print_pause("تمشي على السقف وأنت تسمع صوت ضحكة خافتة" \
    " تأتي من أسفل السرير المعلق.", 2)
    print_pause("ماذا ستفعل؟", 1)
    print_pause("1. تنظر أسفل السرير", 1)
    print_pause("2. تطرق على الجدار بحثًا عن مخرج", 1)
    print_pause("3. تصرخ طلبًا للمساعدة", 1)

    choice = input("اختر رقم الخيار: ")
    while choice not in ["1", "2", "3"]:
        print_pause("❌ خيار غير صحيح، حاول مرة أخرى.", 1)
        choice = input("اختر رقم الخيار: ")
    if choice == "1":
        print_pause("نظرت أسفل السرير،" \
        " وجدت دمية تشبهك تماماً... ولكنها ترمش.", 4)
        print_pause("فجأة، انقضت عليك الدمية وبدأت تضحك!", 2)
        print_pause("ثم همست بصوت منخفضٍ مخيف...كلمة السر هي:", 2)
        print_pause("أنصت، ستكتشف رموزاً اندثرت رغماً.", 3)
        print_pause("المفتاح يكمن في بداية كل همسة...", 3)
        print_pause("ثم اختفت الدمية في الظلام.", 2)
        print_pause("لقد حصلت على 20 نقاط!", 2)
        total_score += 20
    elif choice == "2":
        print_pause("طرقت على الجدار، ففتح ممر مخفي يقودك للضوء!", 2)
        print_pause("ولكن عندما دخلت، وجدت نفسك فوق مبنى مرتفع...", 2)
        print_pause("ثم... تجد نسخةً منك تصعد إلى المبني" \
        " مع تلك المرأة الغريبة", 3)
        print_pause("يبدو انهم لا يرونك... كأنك شبح!", 2)
        print_pause("وفجأة...قامت تلك المرأة بدفع نسختك من أعلى المبني ", 2)
        print_pause("أنا آسفة ياصديقتي ..... هذا ما قالته تلك المرأة", 2)
        print_pause("أنت الآن تقترب من الحقيقة.", 1)
        print_pause("ولكن لحظة لم تكن وحدها.. كان هناك شخص آخر بجانبها!", 2)
        print_pause("لقد حصلت على 30 نقاط!", 2)
        total_score += 30
    elif choice == "3":
        print_pause("صرخت... لكن لم يجبك أحد. بل بدأت الأصوات تضحك معك🎭", 2)
        print_pause("فقدت بعض تركيزك ولم تكتشف شيْاً", 2)
        print_pause("لقد خسرت 20 نقاط", 2)
        total_score -= 20
        game_over()
    night_5()


def random_riddle():
    global total_score
    riddles = [
        {
            "question": "إذا كان معك عود ثقاب واحد فقط، "
            "ودخلت غرفة مظلمة بها شمعة ومصباح غاز وموقد، أيهما تشعل أولاً؟",
            "correct_answer": "عود الثقاب",
            "choices": ["عود الثقاب", "الشمعة", "مصباح الغاز", "الموقد"],
        },
        {
            "question": "ما هو الشيء الذي يكسر دون أن يُلمس؟",
            "correct_answer": "الوعد",
            "choices": ["الزجاج", "القلب", "الوعد", "الصمت"],
        },
        {
            "question": "أحمد أطول من سامي، "
            "وسامي أطول من مازن، فمن هو الأقصر؟",
            "correct_answer": "مازن",
            "choices": ["أحمد", "سامي", "مازن", "لا أحد"],
        },
        {
            "question": "ما هو الشيء الذي يملأ الغرفة ولكن لا يأخذ مساحة؟",
            "correct_answer": "الضوء",
            "choices": ["الضوء", "الماء", "الصوت", "الظل"],
        },
        {
            "question": "له رقبة وليس له رأس، ما هو؟",
            "correct_answer": "الزجاجة",
            "choices": ["الزجاجة", "القميص", "القلم", "المصباح"],
        },
        {
            "question": "له وجه وكفين ولكن لايمتلك ذراعين ولا قدمين؟؟",
            "correct_answer": "الساعة",
            "choices": ["الدمية", "الساعة", "الروبوت", "المرآة"],
        },
    ]

    riddle = random.choice(riddles)
    print_pause(riddle["question"], 2)
    print_pause(riddle["choices"], 1)
    answer = input("اختر الاجابة الصحيحة:✏️ ").strip().lower()
    if answer == riddle["correct_answer"]:
        print_pause("صحيح! الباب يفتح الآن.✔️", 2)
        print_pause("تجد نفسك في غرفة مليئة بالضوء، "
                    "والمرأة الغامضة تجلس هناك.", 2)
        total_score += 20
        print_pause("لقد حصلت على 20 نقطة!", 1)
        final_night()
    else:
        print_pause("❌إجابة خاطئة! الباب يدفعك بقوة إلى الخلف ويختفي", 2)
        print_pause("تجد نفسك في غرفة مظلمة مرة أخرى.", 2)
        total_score -= 10
        print_pause("لقد خسرت 10 نقاط!", 1)
        game_over()
        night_4()


def night_5():
    global total_score
    print_pause("🚪الليلة الخامسة🌘: الأبواب الثلاثة", 4)
    print_pause("تجد نفسك أمام ثلاثة أبواب. كل باب عليه رمز غريب:", 2)
    print_pause("- باب عليه رمز 'عين 👁️'", 1)
    print_pause("- باب عليه رمز 'قمر 🌙'", 1)
    print_pause("- باب عليه رمز 'مفتاح 🔑'", 1)
    print_pause("تسمع صوتًا يهمس: 'الماضي يحمل المفتاح...'", 2)
    choice = input("أي باب ستختار؟" \
    " (اكتب: عين / قمر / مفتاح): ").strip().lower()
    while choice not in ["عين", "قمر", "مفتاح"]:
        print_pause("❌ خيار غير صحيح، حاول مرة أخرى.", 1)
        choice = input("اختر باب (عين / قمر / مفتاح): ").strip().lower()

    if choice == "عين":
        password = input("الباب مقفل. أدخل كلمة المرور: ").strip().lower()
        for i in range(3):
            if password == "أسرار":
                print_pause("الباب يفتح ببطء...🚪", 2)
                print_pause("تدخل الغرفة وتجد نفسك في مكانٍ آخر.", 2)
                print_pause("تجد نفسك في غرفة مليئة بالضوء،" \
                " والمرأة الغامضة تجلس هناك.", 2)
                total_score += 15
                print_pause("لقد حصلت على 15 نقطة!", 1)
                final_night()
                break
            else:
                print_pause("كلمة المرور خاطئة... حاول مرة أخرى!", 1)
                password = input(":أدخل كلمة المرور").strip().lower()

        print_pause("❌ لقد استنفدت جميع المحاولات! الباب يختفي...", 2)
        print_pause("لقد عدت الي الليلة الرابعة مجدداً...", 2)
        print_pause("حاول اكتشاف كلمة المرور... والعودة مجدداً!", 2)
        night_4()

    elif choice == "قمر":
        print_pause("فتحت باب القمر...🚪", 2)
        print_pause("لكنك وجدت نفسك محاطًا بالظلام والأصوات الغريبة.", 2)
        print_pause("لقد عدت إلى الليلة الرابعة!!", 2)
        total_score -= 10
        print_pause("لقد خسرت 10 نقاط!", 1)
        game_over()
        night_4()

    elif choice == "مفتاح":
        print_pause("الباب يحتاج إلى حل لغز قبل أن يُفتح:🚪🔎", 3)
        random_riddle()


def final_night():
    global total_score
    print_pause("تدخل الغرفة...فتشعر بأن الهواء أصبح أخف... " \
    "وكأنك تقترب من النهاية", 3)
    print_pause("تجد المرأة الغامضة تجلس هناك، " \
                "وتبتسم لك ابتسامةً خبيثة!🎭", 2)
    print_pause("الغرفة مليئة بالمرايا🪞، كل مرآة تعكس صورة مختلفة لك.", 2)
    print_pause("ماذا ستفعل الآن؟", 1)
    print_pause("1. اقترب من المرأة", 1)
    print_pause("2. 🪞انظر في المرايا", 1)
    print_pause("3. حاول الهروب من الغرفة", 1)
    choice = input("اختر رقم الخيار: ")
    while choice not in ["1", "2", "3"]:
        print_pause("❌ خيار غير صحيح، حاول مرة أخرى.", 1)
        choice = input("اختر رقم الخيار: ")
    if choice == "1":
        print_pause("اقتربت من المرأة...فإذا بها تضحك ضحكةً عالية وتقول:", 2)
        print_pause("انها أعز صديقاتك...")
        print_pause("فجأة...تشعر بصداع شديد في رأسك!!", 2)
        print_pause("تسقط على الأرض وتبدأ الصور في الدوران حولك.", 2)
        print_pause("إنها ذكرياتك المؤلمة...لقد تذكرت كل شيءٍ الآن!", 2)
        print_pause("حان وقت الاستيقاظ!!", 1)
        print_pause("لقد حصلت على 20 نقطة!", 1)
        total_score += 20
        ending()
    elif choice == "2":
        print_pause("نظرت في المرايا🪞، فرأيت نفسك في كل مرحلة من حياتك", 2)
        print_pause("وكأن ذكرياتك تتجسد أمامك.", 2)
        print_pause("فجأة، " \
        "رأيت تلك المرأة تدفعك من فوق المبنى برفقة شخصٍ آخر...", 2)
        print_pause("من هذا الشخص؟", 1)
        print_pause("يبدو مألوفاً جداً...", 1)
        print_pause("تشعر بصداعٍ شديد...لقد تذكرت كل شيءٍالآن!!", 2)
        print_pause("حان وقت الاستيقاظ!!🕳️", 1)
        print_pause("لقد حصلت على 30 نقطة!", 1)
        total_score += 30
        ending()
    elif choice == "3":
        print_pause("🪞حاولت الهروب من الغرفة، "
                    "ولكن المرايا بدأت تتكسر وتحيط بك.", 2)
        print_pause("فجأة، وجدت نفسك في مكان مظلمٍ جداً...", 2)
        print_pause(
            "تسمع صوت المرأة الغامضة يهمس: "
            "'لا يمكنك الهروب من الحقيقة....'", 2
        )
        print_pause("🕳️لقد غرقت في الظلام ولم تكتشف الحقيقة...", 2)
        print_pause("ستبقى هنا إلى الأبد!!", 1)
        print_pause("☠️فشلت في الهروب من الظلام.", 1)
        print_pause("Game Over 🎬", 2)
        sys.exit()
    else:
        print_pause("خيار غير صحيح، حاول مرة أخرى.", 1)
        final_night()


def ending():   # You win.
    global total_score
    print_pause("ها قد وصلت إلى النهاية... أو هكذا تظن!", 3)
    print_pause("الآن، تعرف الحقيقة...", 2)

    def ending_1():
        print_pause("كنتَ ضحية لمؤامرة خبيثة...", 2)
        print_pause("كل ذلك كان مجرد صراع على الإرث!", 2)
        print_pause("لقد استأجر أخوك تلك المرأة لتدفعك من فوق المبنى!", 2)
        print_pause("إنها قاتلة مأجورة... "
                    "تظاهرت بأنها صديقتك طوال هذه المدة.", 2)
        print_pause("........", 3)
        print_pause("تفتح عينيك فجأة... لكنك لست ميتًا؟", 2)
        print_pause("أنت في نفس الشارع... وفي نفس اللحظة قبل الحادث!", 2)
        print_pause("ساعة غريبة على معصمك ⌚️ تظهر كلمة: 'إعادة'", 2)
        print_pause("لقد عدت بالزمن، لديك فرصة لتغيير مصيرك... والانتقام", 3)
        print_pause("لكن... من أرسل لك هذه الفرصة؟ وهل ستنجو هذه المرة؟", 3)

    def ending_2():
        print_pause("ظننت أنك ضحية مؤامرة... لكن الحقيقة أكثر تعقيدًا.", 3)
        print_pause("تظهر امرأة وتقول:", 2)
        print_pause("نجحت التجربة! عقلك عاد للحياة.", 2)
        print_pause("تكتشف أنك كنت داخل تجربة سرية للتحكم بالأحلام!", 3)
        print_pause("كل ما رأيته... كان مجرد ذكاء صناعي.", 2)
        print_pause("لكن هناك مشكلة: التجربة خرجت عن السيطرة.", 2)
        print_pause("هل ستستطيع الهروب؟ أم ستبقى عالقًا في هذا الوهم؟", 3)

    def ending_3():
        print_pause("تبدأ في استرجاع تفاصيل لم تكن تعلم بوجودها...", 3)
        print_pause("وجه الرجل في أحلامك... كان مألوفًا جدًا...", 2)
        print_pause("إنه أنت، ولكن في سن أكبر... "
                    "بوجه شاحب وعينين مرهقتين.", 3)
        print_pause("لقد عدت بالزمن لإنقاذ نفسك من المصير ذاته.", 2)
        print_pause("حاولت تغيير الماضي، لكنك لم تستطع فعل أكثر من هذا.", 3)
        print_pause("لقد فشلت سابقًا، وتمنيت أن تنقذ نفسك هذه المرة.", 2)
        print_pause("لكن... هل ستنجح الآن؟", 3)

    def ending_4():
        print_pause("تفتح عينيك ببطء...", 2)
        print_pause("أضواء ساطعة... صفير أجهزة... مستشفى؟", 3)
        print_pause("كنت في غيبوبة طويلة، وكل ما عشته كان داخل عقلك.", 2)
        print_pause("كنت تحارب من أجل البقاء بعد حادث مروع.", 2)
        print_pause("لكن لحظة... لم يكن حادثًا؟", 2)
        print_pause("تنظر إلى الطبيب... إنه هو!", 2)
        print_pause("نفس الرجل الذي ساعد المرأة في دفعك.", 3)
        print_pause("يبتسم قائلاً:", 2)
        print_pause("أهلاً بك مجددًا... لم نكن نتوقع نجاتك!", 3)
        print_pause(
        "تدرك أنك لا زلت بقبضتهم... "
        "الغرفة تُغلق... ومادة مخدرة تُحقن بداخلك."
        , 3)

    def ending_5():
        print_pause("نعم... لقد كانت هي. صديقتك دفعتك من فوق المبنى.", 2)
        print_pause("كل ما رأيته كان داخل عقلك أثناء غيبوبتك الطويلة.", 3)
        print_pause("تحاول الاستيقاظ... لكنك ترى كوابيس متكررة.", 3)
        print_pause("كل من حولك يقولون إنك لم تتعرض لأي حادث!", 2)
        print_pause("وجه صديقتك يظهر مرارًا على وجوه الغرباء...", 2)
        print_pause("هل أنت مجنون؟ أم أنك لم تستيقظ بعد؟", 2)
        print_pause("ربما... غرقت في الظلام إلى الأبد.", 3)

    happy_endings = [ending_1, ending_2, ending_3]
    sad_endings = [ending_4, ending_5]

    if total_score >= 110:
        random.choice(happy_endings)()
    else:
        random.choice(sad_endings)()

    print_pause("Game Over 🎬", 3)
    print_pause("Your score is:", 2)
    print(total_score)
    play_again()


start_game()
