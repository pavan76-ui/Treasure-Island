print("Welcome to treasure island \nYour mission is to find the treasure.")
direction = input("You are at a cross road. Where do you want to go? Type 'Left' or 'Right'\n").lower()
if(direction == "left"):
    action = input("You come to a lake.There is an island in the middle of the lake. Type 'wait' to wait for a boat. Type 'swim' to swim across.\n").l
    if(action == "wait"):
        door = input("You arrive at the island unharmed. There is a house with 3 doors. One red, one yellow and one blue.Which colour you choose.").lo
        if(door == "red"):
            print("It's a room full of fire. Game over")
        elif(door == "blue"):
            print("You enter a room of beasts. Game over")
        elif(door == "yellow"):
            print("You found the treasure! You win!")
        else:
            print("You chose a door that doesn't exist. Game over")
    else:
        print("You get attacked by an angry trout. Game over")
else:
    print("You fell into a hole. Game over")





