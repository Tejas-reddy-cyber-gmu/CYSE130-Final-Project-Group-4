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
import random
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
    print("Choose Continue Story to begin scene 4 - Enterprise Hall")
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

    davidKingBattleWinD = [
        'After several rounds, you finally break through his defenses and win the simulation.',
        '\tMohamed: "Not bad! You\'ve got some great skills. Professor Saad won\'t make it easy, though. You\'ll need every advantage you can get."',
        '\tMohamed hands you a small defensive device.',
        '\tMohamed: "Here, take this. It\'s a portable shield prototype we\'ve been testing for the CTF. It might come in handy if things get rough with Saad. It blocks a certain amount of damage for each of Saad\'s attacks and if you use the shield 3 times effectively you gain 15 energy!“',
        'You add the Shield to your inventory.',
        '\tMohamed: "Since this was just a practice battle, I\'ll make sure you are full health before you head out. You\'ll need it for what\'s ahead."',
        '\tMohamed: "If you\'re looking for Professor Saad, your next stop should be Fenwick Library. There might be something there that can help you prepare for what\'s ahead."',
        'You thank Mohamed and head toward Fenwick Library.'
    ]

    print_scene(davidKingEnterD)

    if "Temporary CTF Pass" in player.inventory:
        print("\nMohamed: \"Oh, you've got a CTF Pass too? Interesting, that confirms it: you are here for the CTF.")

    print_scene(davidKingBattlestartD)

    while True:
        battle_won = davidkingbattle(player)

        if battle_won:
            break

        print("\nYou have been defeated by Mohamed.")
        print("But Mohamed belives in your potential, and lets you try again")
        player.health = 100

    print_scene(davidKingBattleWinD)
    add_item(player, "Shield")
    player.health = 100
    return 6

def choose_mohamed_move():
    return random.choice(["Firewall", "Access Denied", "Counterattack"])

def choose_player_attack(player):
    print("\nWhat would you like to do?")
    print("1. Port Scan (10 damage, 0 energy)")
    print("2. Brute Force (25 damage, 15 energy)")
    print("3. SQL Injection (20 damage, 20 energy)")

    available_choices = [1,2,3]
    choice = get_choice("Choose your action: ", available_choices)

    if choice == 1:
        return "Port Scan"

    elif choice == 2:
        return "Brute Force"

    elif choice == 3:
        return "SQL Injection"

def resolve_mohamed_round(player, mohamed_health, player_attack, mohamed_move):
    print("\nYou chose:", player_attack)
    print("Mohamed chose:", mohamed_move)

    if player_attack == "Port Scan":
        damage = 10
        energy_cost = 0

    elif player_attack == "Brute Force" and player.energy >= 15:
        damage = 25
        energy_cost = 15

    elif player_attack == "SQL Injection" and player.energy>= 20:
        damage = 20
        energy_cost = 20

    else:
        print("\nYou don't have enough energy for that attack!")
        damage = 0
        energy_cost = 0

    # Apply Mohamed's move effects
    if mohamed_move == "Firewall":
        if player_attack != "SQL Injection":
            print("\nMohamed's Firewall blocked your attack!")
            damage = 0
            energy_cost += 10
            print("Mohammed's Firewall drains 10 energy.")

    elif mohamed_move == "Access Denied":
        print("\nMohamed's Access Denied blocked your action!")
        damage = 0

    elif mohamed_move == "Counterattack":
        counter_damage = 15
        print("\nMohamed's Counterattack hits you for", counter_damage, "damage!")
        player.health -= counter_damage

    # Update Mohamed's health and player's energy
    mohamed_health -= damage
    player.energy -= energy_cost

    if player.energy < 0:
        player.energy = 0

    print("\nYou dealt", damage, "damage to Mohamed.")
    print("Mohamed's remaining health:", mohamed_health)
    print("Your remaining energy:", player.energy)
    print("Your remaining health:", player.health)

    if mohamed_health <= 0 :
        return mohamed_health, "Victory"

    return mohamed_health, None

def davidkingbattle(player):
    mohamed_health = 60

    while mohamed_health > 0:
        player_attack = choose_player_attack(player)
        mohamed_move = choose_mohamed_move()

        mohamed_health, result = resolve_mohamed_round(player, mohamed_health, player_attack, mohamed_move)

        if player.health <= 0:
            print("\nYou have been defeated by Mohamed.")
            return False
        
        if result == "Victory":
            return True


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
        computerChallenge = get_choice("1) None \n [1, 2, 3, 1]\n2) None \n  [1, 2, 3]\n3) [1, 2, 3, 1] \n [1, 2, 3]\n4) Error\n", [1, 2, 3, 4])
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


# ============================================================
# SCENE 7 - HORIZON HALL & PROFESSOR SAAD
# ============================================================

def horizon_hall(player):
    print("\n" + "=" * 60)
    print("SCENE 7 - Horizon Hall & Professor Saad!")
    print("=" * 60)

    print("\nYou leave Fenwick Library and make your way toward Horizon Hall.")
    print("You are now one step closer to recovering your return key.")

    print("\nAs you walk along the path, something catches your attention "
          "in the bushes nearby.")
    print("You move closer and notice a strange metallic object "
          "partially hidden among the leaves.")

    print("\nYou pull it out and recognize it immediately.")
    print("It's another piece of your spacecraft's technology: "
          "the Collapse Regulator.")

    print("\nYou now have all three components that were scattered "
          "during the crash landing.")
    print("You carefully store the component and continue toward "
          "Horizon Hall.")

    add_item(player, "Collapse Regulator")

    print("\nWhen you reach the building, you notice that the entrance "
          "is being monitored as part of the CTF event.")

    if "Temporary CTF Pass" in player.inventory:
        print("\nYou show your Temporary CTF Pass to the staff member.")
        print("After checking it, they let you through the restricted entrance.")
    else:
        print("\nYou explain that you need to get inside, but the staff "
              "member refuses to let you through the restricted entrance.")
        print("You find an alternative entrance, but the detour takes a toll "
              "on you.")

        player.health = player.health - 15
        if player.health < 0:
            player.health = 0

        print("\nYou lose 15 health.")
        print("Current Health:", player.health)

        if player.health <= 0:
            defeated_ending(player, "Health Depleted")
            return 8

    print("\nEventually, you make your way inside Horizon Hall.")
    print("Professor Saad is somewhere in the building. You need to find "
          "him and recover your return key.")

    print("\nYou make your way through Horizon Hall, looking for Professor Saad.")
    print("Eventually, you spot him examining a strange device at a "
          "nearby workstation.")

    print("\nIt's your homing beacon!")

    print("\nYou approach him and explain that the device belongs to you.")
    print("You tell him about your spacecraft, your crash landing, "
          "and how you ended up on campus.")

    print("\nSaad: 'So, let me get this straight. You're telling me you're "
          "an alien, you crash-landed outside the Johnson Center, and this "
          "little device is supposed to help you get home?'")

    print("\nYou: 'Yes! That's exactly what I've been trying to explain.'")

    print("\nSaad: 'Interesting. I've heard some creative excuses from "
          "students, but this one is new.'")

    print("\nYou try to convince him that you're telling the truth, "
          "but Saad isn't ready to hand over the device.")

    print("\nSaad: 'Look, I can't just give you something I found lying "
          "around because you claim it's from another planet. If you "
          "really are an alien, you should be able to prove it.'")

    print("\nSaad gestures toward a nearby testing room.")

    print("\nSaad: 'I've been working on a cybersecurity simulation. "
          "How about a little challenge? If you can get past my security "
          "system, I'll return your device.'")

    print("\nYou don't have much of a choice. You need that beacon.")

    print("\nYou follow Saad into the testing room.")
    print("He activates the simulation, and a three-dimensional digital "
          "environment forms around you.")

    print("Glowing structures, interconnected pathways, and streams of "
          "information fill the space around you, creating a virtual "
          "representation of a computer system.")

    print("\nSaad: 'Welcome to my little testing environment. Everything "
          "you see represents part of the system's security architecture. "
          "I'll be defending it, and you'll be trying to get through.'")

    print("\nSaad takes his position in the simulation.")

    print("\nSaad: 'Your health represents the integrity of your system, "
          "while your energy represents the resources you have available "
          "to perform attacks. Every move has a different effect, "
          "so choose carefully.'")

    print("\nA display appears beside you, showing your current health "
          "and energy.")

    print("\nSaad: 'I'll be using different security mechanisms to defend "
          "the system. You'll have to find ways around them using your "
          "own tools and abilities.'")

    print("\nThe environment shifts slightly as several defensive "
          "structures activate around Saad.")

    print("\nSaad: 'One more thing. Don't assume you'll know what I'm doing "
          "just by looking at me. I'll give you a hint before each move, "
          "but figuring out what it means is part of the challenge.'")

    print("\nYou take a moment to examine your available tools.")
    print("You'll need to use them strategically if you want to get "
          "through Saad's defenses.")

    print("\nSaad: 'Let's see what you've got. And don't worry, I promise "
          "this won't count toward your final grade.'")

    print("\nSaad: 'Ready? Let's begin.'")

    show_status(player)

    final_battle(player)
    return 8


# ============================================================
# PROFESSOR SAAD - MOVE SELECTION AND CLUES
# ============================================================

def choose_saad_move(available_moves):
    # Randomly selects one of Professor Saad's moves.
    return random.choice(available_moves)


def get_saad_clue(saad_move):
    # Prints the clue connected to Saad's selected move.

    if saad_move == "Firewall":
        print("\nSaad: 'I've made sure there's a barrier between you and my system.'")

    elif saad_move == "DDoS Attack":
        print("\nSaad: 'I hope you're ready for a lot of traffic coming your way.'")

    elif saad_move == "Malware Injection":
        print("\nSaad: 'Let's see how well your system handles an unwanted guest.'")

    elif saad_move == "Access Denied":
        print("\nSaad: 'You might want to reconsider what you're trying to access.'")

    elif saad_move == "Infinite Loop":
        print("\nSaad: 'You might find yourself repeating the same actions "
              "before this is over.'")

    elif saad_move == "Counterattack":
        print("\nSaad: 'You attack my system, but don't forget that I can hit back.'")

    # Pop Quiz intentionally has no clue.


# ============================================================
# PROFESSOR SAAD - DEFENSIVE MOVE HANDLERS
# ============================================================

def handle_firewall(player_action):
    # Blocks attacks except SQL Injection.

    if player_action == "SQL Injection":
        print("\nYour SQL Injection bypasses Saad's Firewall!")
        return False

    elif player_action in ["Port Scan", "Brute Force"]:
        print("\nSaad's Firewall blocks your attack!")
        return True

    return False


def handle_access_denied(player_action):
    # Blocks the player's move or item for one turn.
    # Cannot block Debugger or Shield.

    if player_action == "Debugger" or player_action == "Shield":
        print("\nYour", player_action, "cannot be blocked by Access Denied!")
        return False

    print("\nSaad activates Access Denied!")
    print("Your", player_action, "has been blocked!")
    return True


def handle_ddos_attack(player):
    # Removes 15 energy unless Shield is used.

    player.energy = player.energy - 15

    if player.energy < 0:
        player.energy = 0

    print("\nSaad launches a DDoS Attack!")
    print("You lose 15 energy.")
    print("Current Energy:", player.energy)


def handle_malware_injection(player, shield_used):
    # Deals 20 damage, reduced to 10 if Shield is used.

    if shield_used:
        damage = 10
        print("\nYour Shield reduces the Malware Injection damage!")
    else:
        damage = 20

    player.health = player.health - damage
    if player.health < 0:
        player.health = 0

    print("\nSaad launches Malware Injection!")
    print("You lose", damage, "health.")
    print("Current Health:", player.health)


def handle_counterattack(player, player_action):
    # Only triggers when the player attacks.
    # The player's attack still resolves.

    if player_action in ["Port Scan", "Brute Force", "SQL Injection"]:
        player.health = player.health - 15
        if player.health < 0:
            player.health = 0

        print("\nSaad launches a Counterattack!")
        print("You lose 15 health.")
        print("Your attack still goes through.")
        print("Current Health:", player.health)


def handle_infinite_loop(player, selected_action):
    # Player must use Debugger during the same turn.
    # Returns False if the player successfully escapes.
    # Returns True if the player becomes trapped.

    if selected_action == "Debugger":
        print("\nYou quickly activate the Debugger!")
        print("The Infinite Loop is interrupted!")

        player.inventory.remove("Debugger")

        return False

    print("\nSaad's Infinite Loop takes effect!")
    print("You are trapped repeating the same actions.")
    print("GAME OVER!")

    return True


def saad_pop_quiz(player):
    # Correct answer allows the selected action to continue.
    # Incorrect answer cancels the action and removes 10 energy.

    print("\nSaad: 'Let's see how well you understand Python.'")
    print("\nWhat is the output of the following code?")

    print("\ndef reset(data):")
    print("    print(data, end=' ')")
    print("    data = [0, 0, 0]")
    print("\ndata = [1, 2, 3, 4, 5]")
    print("reset(data)")
    print("print(data)")

    print("\nA) [0, 0, 0] [0, 0, 0]")
    print("B) [1, 2, 3, 4, 5] [0, 0, 0]")
    print("C) [1, 2, 3, 4, 5] [1, 2, 3, 4, 5]")
    print("D) [0, 0, 0] [1, 2, 3, 4, 5]")

    while True:
        answer = input("\nYour answer (A-D): ").strip().upper()
        if answer in ["A", "B", "C", "D"]:
            break
        print("Please enter A, B, C, or D.")

    if answer == "C":
        print("\nCorrect! Your action goes through.")
        return True

    player.energy = player.energy - 10

    if player.energy < 0:
        player.energy = 0

    print("\nIncorrect! The correct answer was C.")
    print("Your action is canceled.")
    print("You lose 10 energy.")
    print("Current Energy:", player.energy)

    return False


# ============================================================
# PLAYER ITEM HANDLERS
# ============================================================

def handle_shield(player, saad_move, shield_uses):
    # Shield is reusable.
    # Effective uses are successful DDoS blocks and Malware reductions.

    if saad_move == "DDoS Attack":
        print("\nYour Shield blocks the DDoS Attack!")
        shield_uses = shield_uses + 1

    elif saad_move == "Malware Injection":
        print("\nYour Shield reduces Malware Injection damage!")
        player.health = player.health - 10
        if player.health < 0:
            player.health = 0
        shield_uses = shield_uses + 1

        print("You lose 10 health.")
        print("Current Health:", player.health)

    else:
        print("\nYou activate your Shield, but it doesn't block this attack.")

    if shield_uses == 3:
        player.energy = player.energy + 15

        if player.energy > 100:
            player.energy = 100

        print("\nYour Shield has successfully defended you 3 times!")
        print("You gain 15 energy.")
        print("Current Energy:", player.energy)

        shield_uses = 0

    return shield_uses


def handle_energy_drink(player):
    # Restores 20 energy, up to a maximum of 100.
    # The Energy Drink is consumed after one use.

    player.energy = player.energy + 20

    if player.energy > 100:
        player.energy = 100

    player.inventory.remove("Energy Drink")

    print("\nYou use an Energy Drink!")
    print("You restore 20 energy.")
    print("Current Energy:", player.energy)


# ============================================================
# QUANTUM SINGULARITY ENGINE
# ============================================================

def has_all_engine_components(player):
    # Checks whether the player has all three components.

    if ("Superposition Core" in player.inventory
        and "Entanglement Matrix" in player.inventory
        and "Collapse Regulator" in player.inventory):

        return True

    return False


def quantum_engine_ready(player):
    # Engine requires health below 15 and at least 30 energy.

    if (player.health > 0
        and player.health < 15
        and player.energy >= 30
        and "Quantum Singularity Engine" in player.inventory):

        return True

    return False


def combine_quantum_engine(player):
    # Combines the three components into the Quantum Singularity Engine.

    if has_all_engine_components(player):
        player.inventory.remove("Superposition Core")
        player.inventory.remove("Entanglement Matrix")
        player.inventory.remove("Collapse Regulator")

        add_item(player, "Quantum Singularity Engine")

        print("\nThe simulation briefly destabilizes. Saad's defenses are "
              "momentarily disrupted, leaving an opening in the system.")

        print("\nYou look at the three components you collected during "
              "your journey: the Superposition Core, Entanglement Matrix, "
              "and Collapse Regulator. You finally have everything needed.")

        print("\nYou bring the three physical components together. Their "
              "structures begin aligning, connecting, and synchronizing. "
              "The Superposition Core forms the center, while the "
              "Entanglement Matrix and Collapse Regulator connect around it. "
              "The separate pieces merge into a single device: the "
              "Quantum Singularity Engine.")

        print("\nThe Engine comes together, but it remains dormant. It is "
              "now available for you to use, but you still need enough "
              "resources to activate it.")

        print("\nTo understand what you're holding, you would have to "
              "understand a civilization that has moved far beyond "
              "humanity's current understanding of physics. Your people "
              "have mastered the relationship between classical and "
              "quantum mechanics. Concepts such as superposition, "
              "entanglement, and wave-function collapse are not unexplained "
              "mysteries to them. They understand the underlying principles "
              "and have learned to engineer technology around them.")

        print("\nHumanity still studies these phenomena individually, "
              "trying to understand how they fit into a complete picture "
              "of reality. Your civilization has already moved beyond "
              "that stage. They understand the fundamental processes "
              "that govern the reality they inhabit and have learned "
              "to interact with them.")

        print("\nThe Engine is a product of that understanding.")

        print("\nIt doesn't simply process information faster or launch "
              "a stronger cyberattack. It can interact directly with "
              "Saad's simulated system in ways that conventional "
              "computing cannot account for.")

        print("\nYou continue fighting Saad, using your available attacks "
              "and items. The Engine remains dormant, waiting until you "
              "have the resources needed to activate it.")


def activate_quantum_engine(player):
    # Activates the Quantum Singularity Engine.

    print("\nYour system reaches a critical state.")
    print("Your health has dropped below 15, but you still have "
          "at least 30 energy remaining.")

    print("\nYou finally meet the conditions needed to use the "
          "Quantum Singularity Engine.")

    print("\nYou select the Engine.")

    print("\nIt activates.")

    print("\nThe Engine begins interacting with the environment at a "
          "level Saad's system cannot understand. It identifies the "
          "relationships between the system's components, its security "
          "mechanisms, and the processes holding everything together.")

    print("\nIt then interacts with the system at a much deeper level, "
          "overriding the mechanisms that Saad relies on to maintain control.")

    print("\nThe effects are immediate.")

    print("\nThe firewalls collapse. Access restrictions become meaningless. "
          "Defensive structures begin shutting down as the Engine takes "
          "control of the simulation.")

    print("\nWithin moments, Saad's entire security system is rendered useless.")


# ============================================================
# PLAYER ACTION MENU AND ENERGY CHECK
# ============================================================

def choose_player_action(player, saad_move):
    print("\nWhat would you like to do?")
    print("1. Port Scan (10 damage, 0 energy)")
    print("2. Brute Force (25 damage, 15 energy)")
    print("3. SQL Injection (20 damage, 20 energy)")

    print("\nItems:")

    available_choices = [1, 2, 3]

    if "Shield" in player.inventory:
        print("4. Shield")
        available_choices.append(4)

    if "Debugger" in player.inventory and saad_move == "Infinite Loop":
        print("5. Debugger")
        available_choices.append(5)

    if "Energy Drink" in player.inventory:
        print("6. Energy Drink")
        available_choices.append(6)

    if quantum_engine_ready(player):
        print("7. Quantum Singularity Engine")
        available_choices.append(7)

    choice = get_choice("Choose your action: ", available_choices)

    if choice == 1:
        return "Port Scan"

    elif choice == 2:
        return "Brute Force"

    elif choice == 3:
        return "SQL Injection"

    elif choice == 4:
        return "Shield"

    elif choice == 5:
        return "Debugger"

    elif choice == 6:
        return "Energy Drink"

    elif choice == 7:
        return "Quantum Singularity Engine"


def check_player_energy(player, player_action):
    # Checks energy before an attack is allowed to resolve.

    if player_action == "Brute Force":
        if player.energy < 15:
            print("\nNot enough energy for Brute Force!")
            return False

    elif player_action == "SQL Injection":
        if player.energy < 20:
            print("\nNot enough energy for SQL Injection!")
            return False

    return True


# ============================================================
# FINAL BATTLE - ROUND RESOLUTION
# ============================================================

def resolve_final_round(player, saad_health, player_action, saad_move,
                        available_moves, shield_uses):
    # Resolves one round of the final battle.
    # Returns Saad's health, Shield uses, and a result.

    # Infinite Loop is handled first because Debugger must be used
    # during the same turn or the player loses.
    if saad_move == "Infinite Loop":
        if handle_infinite_loop(player, player_action):
            return saad_health, shield_uses, "Infinite Loop"

        available_moves.remove("Infinite Loop")
        combine_quantum_engine(player)

        return saad_health, shield_uses, None

    # Access Denied can block items and special actions, except
    # Debugger and Shield.
    if saad_move == "Access Denied":
        if handle_access_denied(player_action):
            return saad_health, shield_uses, None

    # Firewall only blocks offensive attacks.
    if saad_move == "Firewall":
        if handle_firewall(player_action):
            return saad_health, shield_uses, None

    # Pop Quiz can cancel the player's selected action before any item
    # or attack takes effect.
    if saad_move == "Pop Quiz":
        if not saad_pop_quiz(player):
            return saad_health, shield_uses, None

    # Shield handles DDoS and Malware directly. Do not apply those
    # attacks a second time after the Shield handles them.
    if player_action == "Shield":
        shield_uses = handle_shield(player, saad_move, shield_uses)

    elif saad_move == "DDoS Attack":
        handle_ddos_attack(player)

    elif saad_move == "Malware Injection":
        handle_malware_injection(player, False)

    # Counterattack damages the player, but the player's attack
    # still resolves later in this function.
    if saad_move == "Counterattack":
        handle_counterattack(player, player_action)

    # The Engine is not a normal attack. Check its requirements again
    # after Saad's move has resolved.
    if player_action == "Quantum Singularity Engine":
        if quantum_engine_ready(player):
            activate_quantum_engine(player)
            return saad_health, shield_uses, "Victory"

        print("\nThe Engine cannot activate because you no longer "
              "meet its health and energy requirements.")
        return saad_health, shield_uses, None

    # Re-check energy after Saad's move (such as DDoS Attack) before
    # executing an attack that costs energy.
    if (player_action in ["Brute Force", "SQL Injection"]
            and not check_player_energy(player, player_action)):
        print("Your", player_action, "attack could not be executed.")

    # Resolve the player's selected attack or item.
    elif player_action == "Port Scan":
        saad_health = saad_health - 10

        print("\nYou launch a Port Scan!")
        print("Saad loses 10 health.")

    elif player_action == "Brute Force":
        player.energy = player.energy - 15
        saad_health = saad_health - 25

        print("\nYou launch a Brute Force attack!")
        print("Saad loses 25 health.")
        print("You use 15 energy.")

    elif player_action == "SQL Injection":
        player.energy = player.energy - 20
        saad_health = saad_health - 20

        print("\nYou launch an SQL Injection attack!")
        print("Saad loses 20 health.")
        print("You use 20 energy.")

    elif player_action == "Energy Drink":
        handle_energy_drink(player)

    saad_health = max(0, saad_health)
    print("\nProfessor Saad's Health:", saad_health)
    print("Your Health:", player.health)
    print("Your Energy:", player.energy)

    return saad_health, shield_uses, None


# ============================================================
# FINAL BATTLE - MAIN LOOP
# ============================================================

def final_battle(player):
    # Runs the final battle against Professor Saad.

    saad_health = 120

    available_moves = [
        "Firewall",
        "DDoS Attack",
        "Malware Injection",
        "Access Denied",
        "Infinite Loop",
        "Pop Quiz",
        "Counterattack"
    ]

    shield_uses = 0

    print("\nThe simulation begins!")
    print("Professor Saad's Health:", saad_health)

    while saad_health > 0:

        # Saad selects a move and gives the player a clue.
        saad_move = choose_saad_move(available_moves)
        get_saad_clue(saad_move)

        # The player selects an action. If they do not have enough
        # energy for an attack, they must choose another action.
        while True:
            player_action = choose_player_action(player, saad_move)

            if check_player_energy(player, player_action):
                break

        # Resolve the round after the player has selected a valid action.
        saad_health, shield_uses, result = resolve_final_round(
            player, saad_health, player_action, saad_move,
            available_moves, shield_uses
        )

        if result == "Infinite Loop":
            defeated_ending(player, result)
            return

        elif result == "Victory":
            victory_ending(player, used_quantum_engine=True)
            return

        # Check player defeat before Saad defeat.
        if player.health <= 0:
            defeated_ending(player, "Health Depleted")
            return

        if saad_health <= 0:
            victory_ending(player, used_quantum_engine=False)
            return


# ============================================================
# ENDINGS
# ============================================================

def victory_ending(player, used_quantum_engine=False):
    # Handles the successful ending of the game for both normal combat
    # victory and Quantum Singularity Engine activation.

    print("\nThe simulation disappears, leaving you and Saad "
          "back in the testing room.")

    if used_quantum_engine:
        print("\nSaad: 'What... what was that?'")

        print("\nSaad approaches the device, examining it closely. He turns "
              "it over, trying to understand its construction.")

        print("\nSaad: 'I've never seen anything like this. I don't even "
              "recognize the principles behind its operation.'")

        print("\nHe looks at you, then back at the Engine.")

        print("\nSaad: 'This isn't just advanced technology. This is something "
              "we haven't even begun to understand.'")

        print("\nFor the first time, Saad begins to realize that your story "
              "might actually be true.")

        print("\nSaad carefully places the Engine back on the workstation. "
              "He looks at you again, this time with a completely "
              "different expression.")

        print("\nSaad: 'Wait a minute. If this technology is real, then where "
              "exactly did you say you came from?'")

        print("\nYou: 'I already told you. I'm from " + player.planet +
              ". I crashed outside the Johnson Center, and I've been trying "
              "to get this device back ever since.'")

        print("\nSaad: 'And you expect me to believe that all three of those "
              "components came from your spacecraft?'")

        print("\nYou: 'Yes! That's why I've been looking for them!'")

        print("\nSaad pauses for a moment, looking between you and the Engine.")

        print("\nSaad: 'Well, I suppose I owe you an apology. I wasn't expecting "
              "to encounter extraterrestrial technology while running "
              "a cybersecurity challenge.'")
    else:
        print("\nSaad steps back from his workstation, looking genuinely "
              "impressed.")

        print("\nSaad: 'Well, you actually made it through my security system.'")

        print("\nSaad: 'Not many people could have kept up with all of those "
              "defenses.'")

        print("\nHe glances at you thoughtfully, recalling what you told him "
              "about crashing near the Johnson Center and coming from "
              + player.planet + ".")

        print("\nSaad: 'I'm still not sure I understand everything about where "
              "you came from, but you proved yourself in the simulation—and "
              "clearly this device means a lot to you.'")

        print("\nSaad: 'I promised I'd return it if you beat my challenge.'")

    print("\nHe walks back to his workstation and picks up your homing beacon.")

    print("\nSaad: 'Here. I believe this belongs to you.'")

    print("\nYou take the device from him. Finally, you have your return key!")

    print("\nYou rush out of Horizon Hall and make your way back to the "
          "open area outside the building.")

    print("\nYou activate your homing beacon, and a signal is sent to "
          "your spacecraft with your exact location.")

    print("\nFor a moment, nothing happens.")

    print("\nThen, a familiar signal appears on your device. Your crew "
          "has received your transmission!")

    print("\nA few minutes later, your spacecraft arrives above campus. "
          "A beam of light surrounds you as the ship begins pulling you aboard.")

    print("\nYou look down at the campus one last time. What was supposed "
          "to be a simple trip to Earth turned into quite an adventure.")

    print("\nAs the spacecraft takes off, you finally relax. You're going home.")

    print("\n" + "=" * 60)
    print("MISSION COMPLETE!")
    print("=" * 60)


def defeated_ending(player, loss_reason):
    # Handles defeat when health runs out or the player is trapped.

    print("\n" + "=" * 60)
    print("GAME OVER")
    print("=" * 60)
    print("Reason for defeat:", loss_reason)

    tips = []
    has_shield = "Shield" in player.inventory
    has_debugger = "Debugger" in player.inventory
    has_engine = "Quantum Singularity Engine" in player.inventory
    engine_components = (
        "Superposition Core",
        "Entanglement Matrix",
        "Collapse Regulator",
    )
    missing_components = [] if has_engine else [
        item for item in engine_components if item not in player.inventory
    ]

    if loss_reason == "Infinite Loop":
        if has_debugger:
            tips.append(
                "When Saad uses Infinite Loop, you must select the Debugger "
                "during that same turn to escape."
            )
        else:
            tips.append(
                "You are missing the Debugger, which is essential for "
                "surviving Saad's Infinite Loop."
            )
    elif loss_reason == "Health Depleted" or player.health <= 0:
        if has_shield:
            tips.append(
                "Preserve your health and use the Shield strategically "
                "against Saad's attacks."
            )
        else:
            tips.append(
                "Preserve your health during the battle and avoid "
                "unnecessary damage."
            )

    if player.energy < 15 or loss_reason in ("Energy Depleted", "Low Energy"):
        tips.append(
            "Port Scan costs no energy, while Brute Force (15) and SQL "
            "Injection (20) consume energy. Manage your energy carefully."
        )

    if not has_shield:
        tips.append(
            "You are missing the Shield, which blocks DDoS attacks and "
            "reduces Malware Injection damage."
        )

    if not has_debugger and not has_engine and loss_reason != "Infinite Loop":
        tips.append(
            "You are missing the Debugger, which is essential for "
            "surviving Saad's Infinite Loop."
        )

    if missing_components:
        tips.append(
            "Missing Quantum Engine component(s): "
            + ", ".join(missing_components)
            + ". Collecting all three and using the Debugger against Infinite "
            "Loop allows you to assemble the Quantum Singularity Engine."
        )

    print("\nHelpful Tips:")
    for tip in tips[:3]:
        print("-", tip)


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
    elif scene_number == 7:
        return horizon_hall(player)
    elif scene_number == 8:
        print("\nThe story has already ended. Start a new game to play again.\n")
        return scene_number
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
