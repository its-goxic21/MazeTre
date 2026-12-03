
from core.game import Game

from settings import (
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    GAME_TITLE,
    FPS
)


def main():

    game = Game(
        WINDOW_WIDTH,
        WINDOW_HEIGHT,
        GAME_TITLE,
        FPS
    )

    game.run()


if __name__ == "__main__":
    main()
