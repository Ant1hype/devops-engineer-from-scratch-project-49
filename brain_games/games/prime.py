from random import randint

from brain_games.games.constants import END_RANDOM_RANGE, START_RANDOM_RANGE


def generate_question():
    number = randint(START_RANDOM_RANGE, END_RANDOM_RANGE)
    correct_answer = 'yes' if is_prime(number) else 'no'
    return number, correct_answer


def is_prime(number):
    if number < 2:
        return False

    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1

    return True
