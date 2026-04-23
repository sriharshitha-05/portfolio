import random

BOARD_SIZE = 100

# Define snakes and ladders as: start_position: end_position
SNAKES = {
    16: 6,
    48: 30,
    62: 19,
    64: 60,
    79: 19,
    93: 68,
    95: 24,
    97: 76,
    98: 78,
}

LADDERS = {
    1: 38,
    4: 14,
    9: 31,
    21: 42,
    28: 84,
    36: 44,
    51: 67,
    71: 91,
    80: 100,
}


def roll_die():
    return random.randint(1, 6)


def apply_snakes_and_ladders(position):
    if position in SNAKES:
        return SNAKES[position], 'snake'
    if position in LADDERS:
        return LADDERS[position], 'ladder'
    return position, None


def print_position(player_name, position):
    print(f"{player_name} is on square {position}.")


def play_game():
    print("Welcome to Snake and Ladder!")
    player1 = input("Enter name for Player 1: ").strip() or "Player 1"
    player2 = input("Enter name for Player 2: ").strip() or "Player 2"

    positions = {player1: 0, player2: 0}
    players = [player1, player2]
    current_index = 0

    while True:
        current_player = players[current_index]
        input(f"{current_player}, press Enter to roll the die...")

        roll = roll_die()
        print(f"{current_player} rolled a {roll}.")

        new_position = positions[current_player] + roll
        if new_position > BOARD_SIZE:
            print(f"You need exactly {BOARD_SIZE - positions[current_player]} to win. Stay on {positions[current_player]}.")
        else:
            positions[current_player] = new_position
            if new_position == BOARD_SIZE:
                print_position(current_player, BOARD_SIZE)
                print(f"\nCongratulations, {current_player}! You reached square {BOARD_SIZE} and won the game!")
                break

            moved_position, effect = apply_snakes_and_ladders(new_position)
            if effect == 'snake':
                print(f"Oh no! {current_player} landed on a snake and slides down to {moved_position}.")
                positions[current_player] = moved_position
            elif effect == 'ladder':
                print(f"Great! {current_player} climbed a ladder to {moved_position}.")
                positions[current_player] = moved_position

            print_position(current_player, positions[current_player])

        current_index = (current_index + 1) % len(players)
        print('-' * 40)


if __name__ == '__main__':
    play_game()
