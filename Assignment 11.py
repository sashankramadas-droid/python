"""
🏴‍☠️ Python Project: Journey to the Treasure
🎯 Objective

Create a text-based adventure game where the player must make the correct choices to find a hidden treasure. Use the Python concepts learned so far to build an interactive game.

📚 Concepts to Use
print()
input()
if, elif, else
while loop
Functions (def)
import time
time.sleep()
Function calls
📝 Project Requirements
1. Introduction

Create a function named intro() that:

Welcomes the player.
Explains that they are in a dark forest.
Tells them their mission is to find the hidden treasure.
Gives them two choices: Left or Right.
Displays each message with a 1-second delay.
2. Choose a Path

Create a function named choose_path() that:

Asks the player: "Which path will you choose? (Left or Right)"
Accepts input in any letter case.
If the player chooses Left, call left_path().
If the player chooses Right, call right_path().
If the player enters an invalid choice, keep asking until a valid answer is entered.
3. Left Path

Create a function named left_path().

Scenario:

The player reaches a river.

Ask:

Will you swim or find a bridge?

Rules:

If the player chooses swim, display a Game Over message.
If the player chooses bridge, display a success message and call the treasure() function.
Continue asking until the player enters a valid choice.
4. Right Path

Create a function named right_path().

Scenario:

The player encounters a pack of wolves.

Ask:

Will you fight or run?

Rules:

If the player chooses fight, display a Game Over message.
If the player chooses run, display a success message and call the treasure() function.
Continue asking until the player enters a valid choice.
5. Treasure

Create a function named treasure() that:

Displays a congratulatory message such as:
"Congratulations! You found the hidden treasure and won the game!"
6. Main Function

Create a main() function that:

Calls intro().
Calls choose_path().

Finally, start the program using:

if __name__ == "__main__":
    main()
⭐ Bonus Challenges (Complete Any Two)
✅Ask the player for their name and use it throughout the game.
✅Create your own ending (e.g., rescue a lost explorer, escape a haunted castle, find a magical dragon, or discover a secret kingdom).
💡 Hints
Use functions to organize your code.
Use a while loop to keep asking for valid input.
Use .lower() to make input case-insensitive.
Use break to exit loops after a valid choice.
Use time.sleep(1) to create a smoother game experience.
✅ Success Criteria

Your program should:

Display an introduction.
Ask the player to choose a path.
Handle invalid inputs correctly.
Use functions, loops, and conditional statements.
Display Game Over for incorrect choices.
Display a winning message when the treasure is found.
Run successfully without any errors.



"""