import random

while True:
    choice = input("Do you want to play Snake, Water, Gun Game? (yes/no): ").lower()

    if choice == "yes":
        choices = ["snake", "water", "gun"]

        user_choice = input("Enter your choice (snake/water/gun): ").lower()

        if user_choice not in choices:
            print("Invalid choice! Please enter snake, water, or gun.\n")
            continue

        comp_choice = random.choice(choices)

        print(f"Computer chose: {comp_choice}")

        if user_choice == comp_choice:
            print("It's a Tie!")

        elif user_choice == "snake" and comp_choice == "water":
            print("Snake drinks water. You Win!")

        elif user_choice == "water" and comp_choice == "gun":
            print("Water damages the gun. You Win!")

        elif user_choice == "gun" and comp_choice == "snake":
            print("Gun shoots the snake. You Win!")

        else:
            print("Computer Wins!")

    elif choice == "no":
        print("Thanks for playing!")
        break

    else:
        print("Invalid choice. Please enter yes or no.\n")