class WordGame:
    """A letter-guessing game where a player tries to guess a secret word.

    Guesses are case-insensitive and stored in uppercase. The game ends when
    the player either reveals every letter in the secret word or reaches the
    maximum number of allowed mistakes.
    """

    def __init__(self, secret_word, max_mistakes):
        self.secret_word = secret_word.upper()
        self.max_mistakes = max_mistakes

        self.guessed_letters = []
        self.mistakes = 0
        self.alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    def is_valid_guess(self, guess):
        """Returns whether the guess is valid and an error message if not."""

        if len(guess) != 1 or guess.upper() not in self.alphabet:
            return False, "Please enter a single alphabet (A-Z)."

        if guess.upper() in self.guessed_letters:
            return False, "You have already guessed that letter."

        return True, ""

    def record_guess(self, letter):
        """Updates game state with the guessed letter. Assumes letter is valid.

        Returns True if the letter appears in the secret word.
        """
        self.guessed_letters.append(letter.upper())

        if letter.upper() not in self.secret_word:
            self.mistakes += 1
            return False

        return True

    def get_revealed_word(self):
        """Returns the current revealed letters in the secret word.

        Represents unrevealed letters as an underscore (_).
        """
        state = []
        for letter in self.secret_word:
            if letter in self.guessed_letters:
                state.append(letter)
            else:
                state.append("_")

        return " ".join(state)

    def is_over(self):
        """Returns True if player hit the mistake limit or guessed the word."""
        if self.mistakes >= self.max_mistakes:
            return True

        # If they guessed every letter in the word, they won!
        for letter in self.secret_word:
            if letter not in self.guessed_letters:
                return False

        return True
