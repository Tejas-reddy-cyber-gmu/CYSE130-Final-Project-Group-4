# hey 
# ============================================================
# ESCAPE FROM MASON — AGREED CLASSES AND FUNCTION NAMES
# ============================================================


# -------------------- CLASS --------------------

# class Player:
#     def __init__(self, name, planet):
#         # self.name
#         # self.planet
#         # self.health
#         # self.energy
#         # self.inventory
#         # self.shield_uses
#         # self.last_loss_reason
#         pass


# -------------------- INPUT FUNCTIONS --------------------

# def get_word(message):
#     # Gets a valid name or planet using letters only.
#     pass


# def get_choice(message, valid_choices):
#     # Repeats the question until the player enters a valid choice.
#     pass


# -------------------- PLAYER FUNCTIONS --------------------

# def show_status(player):
#     # Prints health, energy, inventory, and Shield uses.
#     pass


# def add_item(player, item):
#     # Adds an item to the player's inventory.
#     pass


# def remove_item(player, item):
#     # Removes an item from the player's inventory.
#     pass


# def use_energy_drink(player):
#     # Restores 20 energy without going above 100.
#     pass


# -------------------- SHIELD FUNCTIONS --------------------

# def use_shield(player, incoming_damage):
#     # Reduces an incoming attack by a set amount.
#     # The Shield remains in the inventory and can be reused.
#     # Increases player.shield_uses when used effectively.
#     # Returns the reduced damage.
#     pass


# def give_shield_energy_bonus(player):
#     # Gives the player 15 energy after every 3 effective Shield uses.
#     # Helps the player reach the Quantum Engine's 30-energy requirement.
#     pass


# -------------------- SAVE AND LOAD --------------------

# def save_game(player, scene_number):
#     # Saves the player's progress in a text file.
#     pass


# def load_game():
#     # Loads the Player object and current scene.
#     # Returns the loaded player and scene number.
#     pass


# -------------------- STORY SCENES --------------------

# def new_game():
#     # Scene 1: Gets the player's name and home planet.
#     # Explains the crash, missing beacon, and sunrise deadline.
#     pass


# def johnson_center(player):
#     # Scene 2: Player meets Rebecca Lane.
#     # Rebecca gives the Campus Map.
#     pass


# def innovation_hall(player):
#     # Scene 3: Player meets Tanvir Arafin.
#     # Contains the == debugging challenge.
#     # Awards the Superposition Core.
#     pass


# def enterprise_hall(player):
#     # Scene 4: Player meets Peggy Brouse.
#     # Player may earn the Temporary CTF Pass.
#     # Awards the Entanglement Matrix.
#     pass


# def david_king_hall(player):
#     # Scene 5: Player meets Mohamed Gebril.
#     # Starts the practice cybersecurity battle.
#     # Awards the reusable Shield.
#     pass


# def fenwick_library(player):
#     # Scene 6: Contains the Python list question.
#     # Awards the Debugger and Energy Drink.
#     pass


# def horizon_hall(player):
#     # Scene 7: Player collects the Collapse Regulator.
#     # Handles the CTF Pass checkpoint.
#     # Introduces Professor Saad and starts the final battle.
#     pass


# -------------------- ATTACK FUNCTIONS --------------------

# def port_scan(player):
#     # Costs 0 energy and causes 10 damage.
#     pass


# def brute_force(player):
#     # Costs 15 energy and causes 25 damage.
#     pass


# def sql_injection(player):
#     # Costs 20 energy and causes 20 damage.
#     # Bypasses Firewall.
#     pass


# def choose_player_attack(player):
#     # Lets the player select Port Scan, Brute Force,
#     # SQL Injection, an item, or a special device.
#     pass


# -------------------- MOHAMED PRACTICE BATTLE --------------------

# def choose_mohamed_move():
#     # Randomly selects Firewall, Access Denied, or Counterattack.
#     pass


# def resolve_mohamed_round(player, mohamed_health,
#                            player_attack, mohamed_move):
#     # Calculates the effects of both selected moves.
#     # Returns Mohamed's updated health.
#     pass


# def mohamed_practice_battle(player):
#     # Runs the Red Team vs. Blue Team practice battle.
#     # Allows the player to retry after losing.
#     pass


# -------------------- FENWICK CHALLENGE --------------------

# def fenwick_python_question():
#     # Asks the append() question.
#     # Returns True for the correct answer.
#     pass


# -------------------- QUANTUM ENGINE --------------------

# def has_all_engine_components(player):
#     # Checks for the Superposition Core,
#     # Entanglement Matrix, and Collapse Regulator.
#     pass


# def combine_quantum_engine(player):
#     # Removes the three components and adds the
#     # Quantum Singularity Engine to the inventory.
#     pass


# def quantum_engine_ready(player):
#     # Returns True when:
#     # health is below 15
#     # energy is at least 30
#     # Engine is in the inventory
#     pass


# def activate_quantum_engine(player):
#     # Instantly defeats Professor Saad when requirements are met.
#     pass


# -------------------- PROFESSOR SAAD MOVES --------------------

# def choose_saad_move(available_moves):
#     # Randomly selects one of Professor Saad's moves.
#     pass


# def get_saad_clue(saad_move):
#     # Prints the clue connected to Saad's selected move.
#     pass


# def handle_firewall(player_attack):
#     # Blocks attacks except SQL Injection.
#     pass


# def handle_ddos_attack(player):
#     # Removes 15 energy.
#     pass


# def handle_malware_injection(player):
#     # Causes health damage unless the Shield reduces it.
#     pass


# def handle_access_denied(player_action):
#     # Blocks an item or special action for one turn.
#     pass


# def handle_infinite_loop(player, selected_action):
#     # Player must select Debugger during the same turn.
#     # Returns False if the player becomes trapped.
#     pass


# def handle_syntax_error(player):
#     # Handles the Syntax Error attack and its damage/effect.
#     pass


# def handle_counterattack(player):
#     # Causes health damage unless reduced by the Shield.
#     pass


# def saad_pop_quiz(player):
#     # Asks the final Python question.
#     # Correct answer allows the player's attack.
#     # Incorrect answer cancels the attack and removes 10 energy.
#     pass


# -------------------- FINAL BATTLE --------------------

# def resolve_final_round(player, saad_health,
#                         player_action, saad_move):
#     # Resolves the player's action and Saad's move.
#     # Applies Shield reduction, damage, and energy changes.
#     # Returns Saad's updated health.
#     pass


# def final_battle(player):
#     # Runs the complete Professor Saad battle.
#     # Checks the Debugger and Infinite Loop.
#     # Checks Shield uses and energy rewards.
#     # Checks Quantum Engine requirements.
#     # Returns the reason if the player loses.
#     pass


# -------------------- LOSS TIP SYSTEM --------------------

# def record_final_loss(player, loss_reason):
#     # Saves the reason the player lost:
#     # Infinite Loop, Syntax Error, health, energy, etc.
#     pass


# def show_helpful_tip(loss_reason):
#     # Prints a useful tip based on the previous loss.
#     #
#     # Infinite Loop tip:
#     # Use the Debugger during the same turn.
#     #
#     # Syntax Error tip:
#     # Save health or use the Shield.
#     #
#     # Low-energy tip:
#     # Use the Shield effectively 3 times to gain 15 energy.
#     pass


# def restart_after_final_loss(player):
#     # Prints the helpful tip and sends the player back to Scene 1.
#     pass


# -------------------- ENDINGS --------------------

# def victory_ending(player):
#     # Saad returns the beacon and the player goes home.
#     pass


# def defeated_ending(player, loss_reason):
#     # Prints Game Over and calls the helpful-tip system.
#     pass


# -------------------- GAME CONTROLLER --------------------

# def continue_story(player, scene_number):
#     # Checks the scene number and calls the correct scene function.
#     pass


# def main_menu():
#     # Start Game
#     # Continue Story
#     # Show Status
#     # Use Energy Drink
#     # Save Game
#     # Load Game
#     # Quit
#     pass

#Lucas: i need this for the way of displaying dialoge im testing, refer to print_scene further below
import textwrap

# Escape From Mason
# Scenes 1 through 3 - Talha


class Player:
    def __init__(self, name, planet):
        self.name = name
        self.planet = planet
        self.health = 100
        self.energy = 100
        self.inventory = []


def get_choice(message, valid_choices):
    while True:
        try:
            choice = int(input(message).strip())
            if choice in valid_choices:
                return choice
            else:
                print("That is not one of the choices. Try again.")
        except ValueError:
            print("Please enter a number.")


def get_text(message):
    text = input(message).strip()
    while text == "":
        print("Please enter something.")
        text = input(message).strip()
    return text


def add_item(player, item):
    if item not in player.inventory:
        player.inventory.append(item)
        print("\n", item, "was added to your inventory!")


def show_status(player):
    print("\n" + "-" * 45)
    print("PLAYER STATS")
    print("Name:", player.name)
    print("Home Planet:", player.planet)
    print("Health:", player.health)
    print("Energy:", player.energy)
    if len(player.inventory) == 0:
        print("Inventory: None")
    else:
        print("Inventory:")
        for item in player.inventory:
            print("-", item)
    print("-" * 45)

# Lucas: I'm implementing a cleaner way to print out scene dialoge using pythons textwrap,
# you can use it if you like, it goes through a list of dialoge and prints it line by line by utilizing input
def print_scene(lines):
            for i, line in enumerate(lines):
                print("\n" + textwrap.fill(line, width=80))
                if i < len(lines) - 1:
                    input()

def new_game():
    print("\n" + "=" * 60)
    print("              ESCAPE FROM MASON")
    print("=" * 60)
    print("SCENE 1 - THE ACCIDENTAL EJECTION")
    print("Crash Landing Time: Approximately 5:30-6:00 PM")
    print("=" * 60)

    print("\nYou are travelling through space aboard your spaceship,")
    print("heading back toward your home planet.")
    print("\nEverything is going smoothly until an unexpected")
    print("malfunction occurs.")
    print("\nBefore you can react, the emergency ejection system")
    print("activates, launching you out of the spaceship and sending")
    print("you hurtling toward an unfamiliar planet.")
    print("\nDuring the ejection, a small piece of advanced technology")
    print("from your ship is also thrown out. As it falls toward the")
    print("planet, it breaks apart into three separate components,")
    print("scattering across the area.")
    print("You also lose your key, which is a homing beacon.")
    print("\nA few moments later, you crash-land directly in front")
    print("of a building.")
    print("\nYou slowly get back up, dust yourself off, and look around.")
    print("\nWelcome to Earth. Welcome to George Mason University.")
    print("\nUnfortunately, things just got a little more complicated.")
    print("\nAccording to your spaceship's emergency protocol, the")
    print("remaining crew will wait until sunrise for you to activate")
    print("your homing beacon.")
    print("\nIf you fail to do so by sunrise, they will assume you")
    print("didn't survive and continue their journey without you.")
    print("\nYou have one night to figure out what happened, find a way")
    print("to contact your ship, and get home.")

    player_name = get_text("\nEnter your character's name: ")
    home_planet = get_text("Enter your home planet's name: ")
    player = Player(player_name, home_planet)

    print("\nWelcome,", player.name + "!")
    print("Your home planet is", player.planet + ".")
    print("Your mission is to recover your homing beacon before sunrise.")
    print("Choose Continue Story from the main menu to begin Scene 2.")
    show_status(player)
    return player


def johnson_center(player):
    print("\n" + "=" * 60)
    print("SCENE 2 - JOHNSON CENTER: MEETING REBECCA LANE")
    print("=" * 60)

    print("\nA member of the GMU Cybersecurity Department notices you")
    print("looking around outside the Johnson Center and approaches.")
    print("\nRebecca: 'Hey, are you okay? You look pretty lost.")
    print("Are you trying to find somewhere?'")
    print("\nYou explain that you are not from Earth and that you were")
    print("accidentally ejected from your spaceship.")
    print("As you describe what happened, you reach for your return key,")
    print("only to realize that it is missing.")
    print("\nYou explain that the key is actually a homing beacon.")
    print("Without it, your spaceship cannot locate you, and you won't")
    print("be able to get home.")
    print("\nRebecca: 'Wait, a spaceship? Okay, that's a new one.")
    print("What does this key look like? And what is your name?'")
    print("\nYou: 'I am", player.name + ",' and you describe the device")
    print("as best you can.")
    print("\nRebecca: 'Hold on... I think I might have seen something")
    print("like that. Professor Saad was near the Johnson Center")
    print("earlier, examining a strange-looking device. He seemed")
    print("pretty interested in it and took it with him toward")
    print("Horizon Hall. Maybe that is your key.'")
    print("\nYou ask Rebecca how to get to Horizon Hall.")
    print("\nRebecca: 'That's where things get complicated. The")
    print("Cybersecurity Department is hosting a campus-wide Capture")
    print("the Flag event. Staff members are stationed at different")
    print("buildings, running challenges and checkpoints. Students are")
    print("moving all over campus trying to solve them. Most of the")
    print("entrances to Horizon Hall are restricted for the event, so")
    print("you'll have to take the longer route around campus.'")
    print("\nRebecca pulls out a campus map and marks a few locations.")
    print("\nRebecca: 'Here, take this. Start at Innovation Hall and")
    print("look for Tanvir. He's running one of the CTF checkpoints")
    print("there. He might be able to help you out. From there, you")
    print("can work your way across campus toward Horizon Hall.'")
    print("\nYou take the map and thank Rebecca.")
    print("You finally have a lead on your missing key and a place")
    print("to start.")

    add_item(player, "Campus Map")
    show_status(player)
    return 3


def innovation_hall(player):
    print("\n" + "=" * 60)
    print("SCENE 3 - INNOVATION HALL: MEETING TANVIR ARAFIN")
    print("=" * 60)

    print("\nFollowing Rebecca's map, you make your way to Innovation Hall.")
    print("\nInside, you find Tanvir, a member of the GMU Cybersecurity")
    print("Department, overseeing one of the campus-wide CTF checkpoints.")
    print("\nTanvir: 'Hey! Are you here for the CTF? We've got a few")
    print("challenges running today. You look like you could use")
    print("a challenge.'")
    print("\nYou explain that you are trying to reach Professor Saad at")
    print("Horizon Hall. You tell Tanvir that Saad has something")
    print("important that belongs to you: your return key.")
    print("You also mention the strange technology that broke apart")
    print("during your ejection.")
    print("\nTanvir: 'That's quite strange. We've actually had some")
    print("unusual activity around campus today. And Professor Saad?")
    print("He's over at Horizon Hall. Unfortunately, getting there")
    print("won't be easy with the CTF restrictions. But before I")
    print("can help you, I've got a problem of my own.'")
    print("\nTanvir points toward a malfunctioning security device that")
    print("is blocking part of the checkpoint.")
    print("\nTanvir: 'I need to get it working again, but its security")
    print("program keeps throwing errors. Think you can figure it out?'")

    correct_answer = False
    while correct_answer == False:
        print("\nThe security program contains this code:")
        print('password = "mason123"')
        print('if password = "mason123":')
        print('    print("Access Granted")')
        print('else:')
        print('    print("Access Denied")')
        print("\nTanvir: 'This program is not working. Can you figure out")
        print("what is wrong?'")
        print("\n1. The condition needs == instead of =")
        print("2. The password must contain only numbers")
        print("3. The else statement should be removed")

        answer = get_choice("Choose an answer: ", [1, 2, 3])
        if answer == 1:
            print("\nYou inspect the code and identify the issue.")
            print("The condition uses a single equals sign instead of a")
            print("double equals sign. You explain that = assigns a value,")
            print("while == compares two values.")
            print("\nTanvir: 'Exactly! Nice catch. Looks like you know your")
            print("way around Python.'")
            correct_answer = True
        else:
            player.energy = player.energy - 10
            if player.energy < 0:
                player.energy = 0
            print("\nThat answer is incorrect.")
            print("You lose 10 energy.")
            print("Remaining Energy:", player.energy)
            print("Tanvir lets you inspect the program and try again.")

    print("\nAfter completing the challenge, Tanvir points you toward a")
    print("small piece of unfamiliar technology among the equipment")
    print("recovered near Innovation Hall.")
    print("You recognize it as one of the components scattered from")
    print("your spaceship. It's the Superposition Core!")
    print("\nYou collect the component and add it to your inventory.")
    add_item(player, "Superposition Core")
    print("\nTanvir: 'You should talk to Peggy over at Enterprise Hall.")
    print("She knows quite a bit about what's happening around campus.")
    print("She might be able to help you with the next part of your")
    print("journey.'")
    print("\nYou thank Tanvir and continue toward Enterprise Hall.")

    show_status(player)
    print("\nYou have completed the first three scenes.")
    print("Scene 4 - Enterprise Hall can be added next.")
    return 4

# Escape from Mason 
# scenes 4-6; Lucas

def enterprise_hall(player):
    print("\n" + "=" * 60)
    print("SCENE 4 - ENTERPRISE HALL: MEETING PEGGY BROUSE")
    print("=" * 60)
    input("PRESS ANY KEY TO CONTINUE...")

                
    #all scene dialogue
    enterpriseEnterD = [
        "Following Tanvir's directions, you make your way to Enterprise Hall.",
        "Near the entrance, you find Peggy, a member of the GMU Cybersecurity Department, checking credentials for people moving through the CTF checkpoint.",
        '\tPeggy: "Hi! Student ID, please."',
        "You explain that you don't have a student ID.",
        '\tPeggy: "You don\'t have an ID? Are you even supposed to be here?"',
        "You explain that you're an alien who crash-landed on campus, that Professor Saad has your return key, and that you're trying to get to Horizon Hall before sunrise.",
        "Peggy looks at you with a rather confused expression.",
        '\tPeggy: "Well, that\'s certainly not an explanation I hear every day. Look, I can\'t just let people through without checking their credentials. But maybe we can work something out."',
        "Peggy explains that she's misplaced an important item needed to manage one of the CTF checkpoints. She's been looking for it but hasn't had much luck.",
        '\tPeggy: "If you can help me find it, I can issue you a temporary event pass. That should make getting around campus a little easier."',
    ]

    peggyAgreeD = [
        'You agree to help her. After searching the nearby area, you manage to recover the missing item and return it to Peggy.',
        'Peggy: "There it is! Thank you. I appreciate the help. Here, take this temporary pass. It\'ll help you get through some of the restricted checkpoints."',
    ]

    peggyDeclineD = [
        'You decline to help her. Peggy looks disappointed but understands your decision.',
    ]

    enterprisExitD = [
        'As you turn to leave, you notice a small device sitting among the equipment near Peggy\'s station. Its design is unmistakably familiar.',
        'It\'s another piece of your spaceship\'s technology: the Entanglement Matrix.',
        'You collect it and add it to your inventory.',
        '\tPeggy: "You should head over to David King Hall next. Mohamed is managing another CTF checkpoint there. He might have something useful for you."',
        'You thank Peggy and continue toward David King Hall.',
    ]

    # scene gameplay
    print_scene(enterpriseEnterD)

    peggyDecision = get_choice("\nDo you agree to help Peggy? (1. Yes, 2. No): ", [1, 2])
    if peggyDecision == 1:
        print_scene(peggyAgreeD)
        add_item(player, "Temporary CTF Pass")

    if peggyDecision == 2:
        print_scene(peggyDeclineD)
        
    print_scene(enterprisExitD)
    add_item(player, "Entanglement Matrix")
    return 5

def david_king_hall(player):
    print("\n" + "=" * 60)
    print("SCENE 5 - DAVID KING HALL: MEETING MOHAMED GEBRIL")
    print("=" * 60)
    input("PRESS ANY KEY TO CONTINUE...")

    #scene 5 dialogue
    davidKingEnterD = [
        'You follow Peggy\'s directions and make your way to David King Hall.',
        'Inside, you find Mohamed, a member of the GMU Cybersecurity Department, managing another CTF checkpoint.',
        '\tMohamed: "Hey! You\'re the next participant, right? Ready for a challenge?"',
        'You explain that you\'re not participating in the CTF. You tell him about your spaceship, the missing homing beacon, and your search for Professor Saad.',
        '\tMohamed: "A spaceship? An alien? And Professor Saad has your key? Sure. You know what, let\'s see what you can do. Maybe this is just an unusually advanced CTF challenge."'
    ]

    davidKingBattlestartD = [
        'Mohamed brings up a cybersecurity battle simulation on his computer.',
        'Mohamed: "Let\'s make this interesting. I\'ll take the Blue Team, and you can try your hand at Red Team operations. Use whatever techniques you\'ve got. Let\'s see if you can get past my defenses!"',
        'The battle begins.'
    ]

    print_scene(davidKingEnterD)

    if "Temporary CTF Pass" in player.inventory:
        print("\nMohamed: \"Oh, you've got a CTF Pass too? Interesting, that confirms it: you are here for the CTF.")

    print_scene(davidKingBattlestartD)

    return 6

    # TODO david King Combat encounter

def fenwick(player):
    print("\n" + "=" * 60)
    print("SCENE 6 - FENWICK LIBRARY: THE DEBUGGER")
    print("=" * 60)
    input("PRESS ANY KEY TO CONTINUE...")

    # scene 6 dialogue
    fenwickEnterD = [
    'You make your way to Fenwick Library, hoping to find something that can help you prepare for your encounter with Professor Saad.',
    'As you explore the library, you come across a desk with a strange note left beside a computer.',
    'The note reads:',
    '\"Professor Saad\'s security system has one weakness. It relies heavily on an Infinite Loop. Find a way to interrupt the loop, and you may have a chance against him."',
    'Beside the note, you notice a small locked storage box. The computer on the desk displays a Python challenge.',
    ]
    fenwickCorrectD = [
        'You carefully trace the function and select your answer.',
        'The computer accepts your response, and the storage box unlocks.',
        'Inside, you find two items: an Energy Drink and a strange-looking device labeled Debugger.',
        'You pick up both items.',
        'The note\'s warning now makes sense. The Debugger appears to be designed specifically to interrupt and neutralize infinite loops. It could be extremely useful against Saad.',
        'You take a moment to prepare yourself before heading toward Horizon Hall.',
    ]

    # Scene 6 Gameplay
    print_scene(fenwickEnterD)

    correct_answer = False
    while correct_answer == False:
        print("\n\nWhat is the output of the following code?\n lst = [1, 2, 3]\n new_lst = lst.append(1)\n print(new_lst)\n print(lst)\n")
        computerChallenge = get_choice("1) None /n [1, 2, 3, 1]\n2) None /n  [1, 2, 3]\n3) [1, 2, 3, 1] /n [1, 2, 3]\n4) Error\n", [1, 2, 3, 4])
        if computerChallenge == 1:
            correct_answer = True
            print_scene(fenwickCorrectD)
            add_item(player, "Energy Drink")
            add_item(player, "Debugger")
        else: 
            player.energy = player.energy - 10
            if player.energy < 0:
                player.energy = 0
            print("\nThat answer is incorrect.")
            print("You lose 10 energy.")
            print("Remaining Energy:", player.energy)
            input("The Computer beeps in disapointment: \"PRESS ENTER TO TRY AGAIN\"")
    return 7




def continue_story(player, scene_number):
    if player is None:
        print("\nStart a new game first.\n")
        return scene_number
    elif scene_number == 2:
        return johnson_center(player)
    elif scene_number == 3:
        return innovation_hall(player)
    elif scene_number == 4:
        return enterprise_hall(player)
    elif scene_number == 5:
        return david_king_hall(player)
    elif scene_number == 6:
        return fenwick(player)
    else:
        return scene_number


def main_menu():
    player = None
    scene_number = 0
    while True:
        print("\n" + "=" * 45)
        print("ESCAPE FROM MASON MAIN MENU")
        print("=" * 45)
        print("1. Start New Game")
        print("2. Continue Story")
        print("3. Show Player Information")
        print("4. Quit")

        menu_choice = get_choice("Choose an option: ", [1, 2, 3, 4])
        if menu_choice == 1:
            player = new_game()
            scene_number = 2
        elif menu_choice == 2:
            scene_number = continue_story(player, scene_number)
        elif menu_choice == 3:
            if player is None:
                print("\nStart a new game first.\n")
            else:
                show_status(player)
        else:
            print("\nThanks for playing Escape From Mason!")
            break


main_menu()
