#!/usr/bin/env python3

import curses
import random


class SnakeGame:
    def __init__(self):
        self.score = 0
        self.snake = [(10, 10), (10, 9), (10, 8)]  # Head at front
        self.direction = (0, 1)  # Moving right initially
        self.food = None
        self.game_over = False

    def generate_food(self, height, width):
        """Generate food at random position, avoiding snake body"""
        while True:
            food = (random.randint(1, height - 2), random.randint(1, width - 2))
            if food not in self.snake:
                self.food = food
                break

    def move_snake(self):
        """Move snake in current direction"""
        head = self.snake[0]
        new_head = (head[0] + self.direction[0], head[1] + self.direction[1])

        # Check if snake ate food
        if new_head == self.food:
            self.snake.insert(0, new_head)
            self.score += 10
            self.food = None
        else:
            # Move snake by adding new head and removing tail
            self.snake.insert(0, new_head)
            self.snake.pop()

    def check_collision(self, height, width):
        """Check if snake collided with walls or itself"""
        head = self.snake[0]

        # Check wall collision
        if (
            head[0] <= 0
            or head[0] >= height - 1
            or head[1] <= 0
            or head[1] >= width - 1
        ):
            return True

        # Check self collision
        if head in self.snake[1:]:
            return True

        return False

    def change_direction(self, new_direction):
        """Change snake direction, preventing reverse movement"""
        # Prevent moving in opposite direction
        if (new_direction[0] * -1, new_direction[1] * -1) != self.direction:
            self.direction = new_direction


def main(stdscr):
    # Initialize curses
    curses.curs_set(0)  # Hide cursor
    stdscr.nodelay(1)  # Don't wait for input
    stdscr.timeout(100)  # Refresh every 100ms

    # Get screen dimensions
    height, width = stdscr.getmaxyx()

    # Initialize game
    game = SnakeGame()
    game.generate_food(height, width)

    # Game loopx
    while not game.game_over:
        # Clear screen
        stdscr.clear()

        # Draw borders
        stdscr.border()

        # Draw snake
        for i, (y, x) in enumerate(game.snake):
            if i == 0:  # Head
                stdscr.addch(y, x, "@")
            else:  # Body
                stdscr.addch(y, x, "#")

        # Draw food
        if game.food:
            stdscr.addch(game.food[0], game.food[1], "*")

        # Draw score
        score_text = f"Score: {game.score}"
        stdscr.addstr(0, 2, score_text)

        # Draw instructions
        stdscr.addstr(height - 1, 2, "Use arrow keys to move, 'q' to quit")

        # Get user input
        key = stdscr.getch()

        # Handle input
        if key == ord("q"):
            break
        elif key == curses.KEY_UP:
            game.change_direction((-1, 0))
        elif key == curses.KEY_DOWN:
            game.change_direction((1, 0))
        elif key == curses.KEY_LEFT:
            game.change_direction((0, -1))
        elif key == curses.KEY_RIGHT:
            game.change_direction((0, 1))

        # Move snake
        game.move_snake()

        # Check for collisions
        if game.check_collision(height, width):
            game.game_over = True

        # Generate new food if eaten
        if not game.food:
            game.generate_food(height, width)

        # Refresh screen
        stdscr.refresh()

    # Game over screen
    stdscr.clear()
    game_over_text = "GAME OVER!"
    final_score_text = f"Final Score: {game.score}"
    restart_text = "Press any key to exit"

    # Center the text
    stdscr.addstr(height // 2 - 1, (width - len(game_over_text)) // 2, game_over_text)
    stdscr.addstr(height // 2, (width - len(final_score_text)) // 2, final_score_text)
    stdscr.addstr(height // 2 + 1, (width - len(restart_text)) // 2, restart_text)

    stdscr.refresh()
    stdscr.nodelay(0)  # Wait for input
    stdscr.getch()


if __name__ == "__main__":
    try:
        curses.wrapper(main)
    except KeyboardInterrupt:
        print("\nGame interrupted by user")
    except Exception as e:
        print(f"An error occurred: {e}")
