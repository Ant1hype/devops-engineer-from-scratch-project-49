from brain_games.games import prime
from brain_games.games.game_engine import play_games


def main():
    DESCRIPTION = (
        'Answer "yes" if given number is prime. '
        'Otherwise answer "no".'
    )
    play_games(DESCRIPTION, prime)


if __name__ == '__main__':
    main()
