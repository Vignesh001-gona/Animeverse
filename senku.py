import random

# Define the deck of cards
ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
deck = ranks * 4  # Four suits, but suits are not needed for this game

# Shuffle the deck
random.shuffle(deck)

def get_card_value(card):
    """Returns the value of the card for comparison."""
    if card in ['J', 'Q', 'K']:
        return 11
    elif card == 'A':
        return 12
    else:
        return int(card)

def play_game():
    """Function to play the Higher or Lower card game."""
    score = 0
    current_card = deck.pop()
    print(f"Starting card: {current_card}")

    while deck:
        print(f"\nCurrent card: {current_card}")
        next_card = deck.pop()
        print(f"Next card: {next_card}")

        guess = input("Will the next card be higher or lower? (h/l): ").lower()
        if guess not in ['h', 'l']:
            print("Invalid input. Please enter 'h' for higher or 'l' for lower.")
            continue

        if (get_card_value(next_card) > get_card_value(current_card) and guess == 'h') or \
           (get_card_value(next_card) < get_card_value(current_card) and guess == 'l'):
            score += 1
            print("Correct!")
        else:
            print("Incorrect!")
            break

        current_card = next_card

    print(f"\nGame Over! Your score: {score}")

if __name__ == "__main__":
    play_game()
