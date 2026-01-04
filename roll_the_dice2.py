import random
roll_count = 0
while True:
    choice = input("Roll the dice? (y/n): ").lower()
    if choice == 'y':
        try:
            num_dice = int(input("How many dice do you want to roll? "))
            if num_dice <= 0:
                print("Please enter a positive integer.")
                continue
            rolls = []
            for _ in range(num_dice):
                rolls.append(random.randint(1,6))
            roll_count += 1
            print("Dice rolls:", rolls)
            print("Total rolls so far:", roll_count)
        except ValueError:
            print("Please enter a valid number.")
    elif choice == 'n':
        print(f"Thanks for playing! You rolled the dice {roll_count} times.")
        break
    else:
        print("Invalid choice!")