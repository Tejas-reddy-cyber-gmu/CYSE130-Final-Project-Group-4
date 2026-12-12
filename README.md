# CYSE130-Final-Project-Group-4

## About the Game
Escape from Mason is a text adventure game made using Python. Your character is an allien that has crash landed on George Mason University campus. You need to find your missing homing beacon to call your ship to come and get you. Along the way you will encounter various characters, collect items, solve puzzles and fight in battle simulation. 

## Requirments and Setup
You need Python 3 to run the game. No extra packages are needed.
Download the file and unzip it. Open a terminal in the project folder and type:
python3 game_functions.py

Press enter to start the game.

## How to Play
Type your number choice and hit enter. Some story elements pause until you're done reding. Press enter to continue.

The main menu has four options:

1- Start New Game: enter your name and home planet to begin.
2- Continue Story: go to the next part of the story.
3- Show Player Information: check your health, energy and inventory.
4- Quit: close the game.

Your initial status is 100 health and 100 energy and your inventory is empty. Make sure to check up on health and energy throughout the game as you collect items.

Starting a new game will erase your pervious game and quit games do not save. 

## Combat
During battles enter the number of the attack you want to use.

1- Port Scan: does 10 damage and uses no energy.
2- Brute Force: does 25 damage and costs 15 energy.
3- SQL Injection: does 20 damage and costs 20 energy. It can break through firewalls.

To use Brute Force or SQL Injection you need enough energy. If you have no energy left you still can use Port Scan.

## Items
You will collect items throughout the game. To check your inventory choose show player information from main menu.

- Campus Map: helps you find your way around campus.
- Temporary CTF Pass: lets you enter a restricted area without losing health.
- Shield: block DDoS attacks and reduces damage from malware injection and after 3 successful defenses you will gain 15 energy.
- Debugger: stops an infinite loop but you can only use it once.
- Energy Drink: adds 20 energy but it is one time use.

## Endings
This game can end in twi different ways depending on the choices you make and how do you use the items you have.

The game is lost iff you are defeated in the final battle. Some enemies can also defeat you if you did not react to them in time.

To play the game again, start a new game from the main menu.ء
