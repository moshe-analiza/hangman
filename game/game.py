from data import words
import random


def get_random_word():
    return words[random.randint(0, len(words) - 1)]


def get_guess_num():
    try:
        num_guess = int(input("Enter num to guess: "))
    except:
        print("Enter valid num!")
        return get_guess_num()
    return num_guess


def get_show_word(word: str) -> list[str]:
    return list(("_" * len(word)))


def get_user_guess():
    return input("Enter your choice: ")


def init_game():
    num_guess = get_guess_num()
    rnd_word = get_random_word()
    display_word = get_show_word(rnd_word)
    guess_letters = []
    wrong_guesses = []
    while (num_guess > 0 and "_" in display_word):
        print(
            f"""the word to guess: {list(reversed(display_word))}\n
            you guessed: {guess_letters}\n
            wrong gusses: {wrong_guesses}\n
            you left: {num_guess} Attempts
              """)
        while (True):
            tmp_guess = get_user_guess()
            if (len(tmp_guess) == 1 and tmp_guess.isalpha()):
                break
            print("wrong guess, enter only single letter!")
        if (tmp_guess in rnd_word and tmp_guess not in guess_letters):
            print("Good guess!")
            for i in range(0, len(rnd_word)):
                if rnd_word[i] == tmp_guess:
                    display_word[i] = tmp_guess
            guess_letters.append(tmp_guess)
        else:
            if tmp_guess not in wrong_guesses:
                wrong_guesses.append(tmp_guess)
            else:
                num_guess += 1

        num_guess -= 1

    if "_" in display_word:
        print("You loose")
    else:
        print("You win the game!")
        print(f"The word is: {rnd_word[::-1]}")
