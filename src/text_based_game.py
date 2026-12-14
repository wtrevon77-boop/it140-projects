"""Project Two starter for the student's text-based adventure game."""

# TODO: Add the full-name comment required by Project Two directions.
# Author:Trevon Wright

def show_instructions():
    """Display the game objective and available commands."""
     print("Aegis Tower: Hero Text Adventure Game")
    print("Collect 6 items to defeat Doctor Malice, or be overwhelmed on the Command Deck.")
    print("Move commands: go south, go north, go east, go west")
    print("Add to Inventory: get 'item name'\n")
    pass


def show_status(current_room, inventory, rooms):
    """Display the player's current game status."""
 print(f"You are in the {current_room}")
    print(f"Inventory: {inventory}")
   if "item" in rooms[current_room] and rooms[current_room]["item"] != "Doctor Malice":
        print(f"You see a {rooms[current_room]['item']}")

    print("----------------------")

    pass


def main():
    """Run the main gameplay loop."""
    # TODO: Create the full room/item dictionary from your Project One map.

    rooms = {
        "Main Lobby": {"east": "Armory Vault"},
        "Armory Vault": {
            "west": "Main Lobby",
            "south": "Training Room",
            "east": "Reactor Core",
            "item": "Web-Shooters",
        },
        "Training Room": {
            "north": "Armory Vault",
            "west": "Med Bay",
            "item": "Vibranium Shield",
        },
        "Med Bay": {
            "east": "Training Room",
            "item": "Nano-Suit",
        },
        "Reactor Core": {
            "west": "Armory Vault",
            "north": "Tech Lab",
            "south": "Intel Room",
            "item": "EMP Grenade",
        },
        "Tech Lab": {
            "south": "Reactor Core",
            "item": "Arc Gauntlet",
        },
        "Intel Room": {
            "north": "Reactor Core",
            "south": "Command Deck",
            "item": "Tactical Visor",
        },
        "Command Deck": {
            "north": "Intel Room",
            "item": "Doctor Malice",  # Villain
        },
    }

    # TODO: Set the player's starting room.
current_room = "Main Lobby"
    # TODO: Create the player's inventory.
inventory = []

    # TODO: Call the instruction function at the appropriate time.
show_instructions()
    # TODO: Create the gameplay loop.

    while True:
   
        show_status(current_room, inventory, rooms)


        command = input("Enter your move: ").strip()
        command_lower = command.lower()


        if command_lower.startswith("go "):
            parts = command_lower.split()
            if len(parts) == 2 and parts[1] in rooms[current_room]:
                direction = parts[1]
                current_room = rooms[current_room][direction]
                print(f"\nYou move {direction} into the {current_room}.\n")

    
                if current_room == "Command Deck":
               
                    if len(inventory) == 6:
                        print("Congratulations! You have collected all items and defeated Doctor Malice!")
                        print("Thanks for playing the game. Hope you enjoyed it.")
                 
                    else:
                        print("Doctor Malice's energy shields overwhelm you... GAME OVER!")
                        print("Thanks for playing the game. Hope you enjoyed it.")
                   
                    break
            else:
                print("\nYou can't go that way!\n")
.
        elif command_lower.startswith("get "):
            requested_item = command[4:].strip()
            room_item = rooms[current_room].get("item")

            if (
                room_item
                and room_item != "Doctor Malice"
                and requested_item.lower() == room_item.lower()
                and room_item not in inventory
            ):
      
                inventory.append(room_item)
                del rooms[current_room]["item"]
                print(f"\nYou collected the {room_item} and added it to your gear!\n")
            else:
                print("\nYou cannot get that item here.\n")

     
        else:
            print("\nInvalid command! Please enter 'go [direction]' or 'get [item name]'.\n")
    pass


if __name__ == "__main__":
    main()
