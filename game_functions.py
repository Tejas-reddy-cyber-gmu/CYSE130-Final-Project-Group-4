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


# main_menu()