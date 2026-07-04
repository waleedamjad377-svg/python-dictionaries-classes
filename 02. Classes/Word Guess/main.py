import random
import word_bank
import word_game
rand = random.choice(word_bank.words)
word = word_game.WordGame(rand, 7)

print("=========================\n" +
    "🎮 WORD GUESS GAME\n" +
    "=========================")

print(word.get_revealed_word())
while not word.is_over():
    letter = input("\n Enter a letter (A-Z): ")    
    if word.is_valid_guess(letter):
        word.record_guess(letter)
        print(word.get_revealed_word())
    lives_left = word.max_mistakes - word.mistakes 
    print(" Lives left: " + str(lives_left) + "/" + 
          str(word.max_mistakes) + "\n")
    
    
if "_" not in word.get_revealed_word():
    print(" Amazing! You guessed the word!")
    print(" The word was: " + rand.upper())
else:
    print(" Game over!")
    print("The secret word was: " + rand.upper())


