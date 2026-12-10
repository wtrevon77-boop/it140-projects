"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Main Lobby": {"east": "Armory Vault"},
    "Armory Vault": {
        "west": "Main Lobby",
        "south": "Training Room",
        "east": "Reactor Core",
    },
    "Training Room": {"north": "Armory Vault", "west": "Med Bay"},
    "Med Bay": {"east": "Training Room"},
    "Reactor Core": {
        "west": "Armory Vault",
        "north": "Tech Lab",
        "south": "Intel Room",
    },
    "Tech Lab": {"south": "Reactor Core"},
    "Intel Room": {"north": "Reactor Core", "south": "Command Deck"},
    "Command Deck": {"north": "Intel Room"},
}


# TODO: Set the player's starting room for the simplified prototype.
current_room = "Main Lobby"
# TODO: Create the gameplay loop required by the milestone.
while current_room != "exit":
# Within the loop, complete the required behavior in small steps:
#   1. Display the current room.
      print(f"You are in the {current_room}")
#   2. Prompt for a movement command or "exit".
 command = input("Enter your move (e.g., 'go east' or 'exit'): ").strip().lower()
#   3. Branch for a valid move, exit, or invalid input.
if command == "exit":
        current_room = "exit"
        print("Exiting game. Thanks for playing!")
    elif command.startswith("go "):
        parts = command.split()
        if len(parts) == 2 and parts[1] in rooms[current_room]:
            
#   4. Update the room only after a valid movement command.
  direction = parts[1]
            current_room = rooms[current_room][direction]
        else:
            print("You can't go that way!")

    else:
        print("Invalid input! Please enter 'go [direction]' or 'exit'.")
#   5. Continue until the required exit condition is reached.
while current_room != "exit":

# TODO: Run and debug all milestone cases in prototype/README.md.
