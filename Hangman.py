import random

# Hangman stages
stages = [
    '''
      +---+
      |   |
          |
          |
          |
          |
    =========
    ''',
    '''
      +---+
      |   |
      O   |
          |
          |
          |
    =========
    ''',
    '''
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========
    ''',
    '''
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========
    ''',
    '''
      +---+
      |   |
      O   |
     /|\  |
          |
          |
    =========
    ''',
    '''
      +---+
      |   |
      O   |
     /|\  |
     /    |
          |
    =========
    ''',
    '''
      +---+
      |   |
      O   |
     /|\  |
     / \  |
          |
    =========
    '''
]

# Word list
word_list = ["keyhole", "python", "hangman", "computer", "programming"]
chosen_word = random.choice(word_list)
word_length = len(chosen_word)
display = ["_"] * word_length
lives = 6

print("Welcome to Hangman!")
print("Word to guess:", " ".join(display))

while lives > 0 and "_" in display:
    guess = input("Guess a letter: ").lower()
    if guess in display:
        print(f"You already guessed {guess}.")
        continue

    if guess in chosen_word:
        for position in range(word_length):
            if chosen_word[position] == guess:
                display[position] = guess
        print(" ".join(display))
    else:
        lives -= 1
        print(f"You guessed {guess}, that's not in the word. You lose a life.")
        print(stages[6 - lives])
        print(f"****************************{lives}/6 LIVES LEFT****************************")
        print("Word to guess:", " ".join(display))

if "_" not in display:
    print("Congratulations! You win!")
else:
    print(f"***********************IT WAS {chosen_word.upper()}! YOU LOSE**********************")