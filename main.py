import random

def main():
    rock = '''
        _______
    ---'   ____)
          (_____)
          (_____)
          (____)
    ---.__(___)
    '''

    paper = '''
        _______
    ---'   ____)____
              ______)
              _______)
             _______)
    ---.__________)
    '''

    scissors = '''
        _______
    ---'   ____)____
              ______)
           __________)
          (____)
    ---.__(___)
    '''

    options = [rock, paper, scissors]

    print("\nType 0 for Rock, 1 for Paper or 2 for Scissors")
    print("---------------")

    while True:
        player_choice = int(input("Rock, Paper, or Scissors? "))

        if player_choice in [0, 1, 2]:
            print(f"\nPlayer chose: {options[player_choice]}")
            print("---------------")
            break
        else:
            print("You can only choose from 0, 1 or 2")
            print("---------------")
    
    computer_choice = random.randint(0, 2)
    print(f"Computer chose: {options[computer_choice]}")
    
    if player_choice == computer_choice:
        print("Draw!")
    elif player_choice == 0 and computer_choice == 1: # rock vs paper
        print("Player Loses!")
    elif player_choice == 1 and computer_choice == 2: # paper vs scissors
        print("Player Loses!")
    elif player_choice == 2 and computer_choice == 0: # scissors vs rock
        print("Player Loses!")
    else:
        print("Player Wins!")


if __name__ == "__main__":
    main()