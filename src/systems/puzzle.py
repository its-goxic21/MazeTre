
import random


class Puzzle:

    def __init__(self, renderer):
        self.renderer = renderer

        self.active = False
        self.completed = False
        self.failed = False

        self.cards = []
        self.selected = []
        self.matched = set()

        self.attempts = 3
        self.max_attempts = 3

        self.mismatch_timer = 0
        self.mismatch_delay = 0.65

        self.card_width = 100
        self.card_height = 76
        self.card_gap = 14

        self.colors = [
            (220, 80, 80),
            (80, 160, 230),
            (80, 190, 120),
            (220, 180, 70)
        ]

    # ======================================
    # COLOR NORMALIZATION
    # ======================================

    def normalize_color(self, color):
        return (
            color[0] / 255.0,
            color[1] / 255.0,
            color[2] / 255.0,
            color[3] / 255.0 if len(color) > 3 else 1.0
        )

    # ======================================
    # START PUZZLE
    # ======================================

    def start(self):
        symbols = [0, 1, 2, 3] * 2
        random.shuffle(symbols)

        self.cards = symbols
        self.selected = []
        self.matched = set()

        self.attempts = self.max_attempts
        self.mismatch_timer = 0

        self.active = True
        self.completed = False
        self.failed = False

        print("[PUZZLE] Picture Matching started!")

    # ======================================
    # SELECT CARD
    # ======================================

    def select_card(self, index):

        if not self.active:
            return None

        if self.mismatch_timer > 0:
            return None

        if index < 0 or index >= len(self.cards):
            return None

        if index in self.matched:
            return None

        if index in self.selected:
            return None

        self.selected.append(index)

        if len(self.selected) < 2:
            return None

        first, second = self.selected

        # MATCH
        if self.cards[first] == self.cards[second]:

            self.matched.add(first)
            self.matched.add(second)

            self.selected = []

            print("[PUZZLE] Match found!")

            if len(self.matched) == len(self.cards):
                self.active = False
                self.completed = True

                print("[PUZZLE] Puzzle completed!")

                return "success"

            return "match"

        # WRONG MATCH
        self.attempts -= 1
        self.mismatch_timer = self.mismatch_delay

        print("[PUZZLE] Wrong match!")
        print("[PUZZLE] Remaining attempts:", self.attempts)

        return "wrong"

    # ======================================
    # UPDATE
    # ======================================

    def update(self, delta_time):

        if self.mismatch_timer <= 0:
            return None

        self.mismatch_timer -= delta_time

        if self.mismatch_timer <= 0:

            self.mismatch_timer = 0
            self.selected = []

            if self.attempts <= 0:

                self.active = False
                self.failed = True

                print("[PUZZLE] All attempts exhausted!")

                return "failed"

        return None

    # ======================================
    # CLOSE PUZZLE
    # ======================================

    def close(self):

        self.active = False
        self.completed = False
        self.failed = False

        self.selected = []
        self.matched = set()

        self.mismatch_timer = 0

    # ======================================
    # DRAW
    # ======================================

    def draw(self):

        if not self.active:
            return

        width = self.renderer.width
        height = self.renderer.height

        panel_width = 540
        panel_height = 300

        panel_x = (width - panel_width) // 2
        panel_y = (height - panel_height) // 2

        # DARK OVERLAY
        self.renderer.draw_rectangle(
            0, 0, width, height,
            self.normalize_color((0, 0, 0, 190))
        )

        # PANEL
        self.renderer.draw_rectangle(
            panel_x,
            panel_y,
            panel_width,
            panel_height,
            self.normalize_color((35, 35, 45))
        )

        # PANEL HEADER
        self.renderer.draw_rectangle(
            panel_x,
            panel_y,
            panel_width,
            5,
            self.normalize_color((150, 120, 75))
        )

        # CARD GRID
        grid_width = (
            self.card_width * 4 +
            self.card_gap * 3
        )

        start_x = panel_x + (panel_width - grid_width) // 2
        start_y = panel_y + 65

        for index, symbol in enumerate(self.cards):

            row = index // 4
            col = index % 4

            x = start_x + col * (
                self.card_width + self.card_gap
            )

            y = start_y + row * (
                self.card_height + self.card_gap
            )

            visible = (
                index in self.selected or
                index in self.matched
            )

            if visible:
                color = self.colors[symbol]
            else:
                color = (65, 70, 85)

            self.renderer.draw_rectangle(
                x,
                y,
                self.card_width,
                self.card_height,
                self.normalize_color(color)
            )

            # SYMBOL
            if visible:

                self.renderer.draw_rectangle(
                    x + 35,
                    y + 25,
                    30,
                    26,
                    self.normalize_color((235, 235, 235))
                )

            else:

                self.renderer.draw_rectangle(
                    x + 43,
                    y + 27,
                    14,
                    22,
                    self.normalize_color((130, 135, 150))
                )

        # ATTEMPT INDICATOR
        bar_x = panel_x + 30
        bar_y = panel_y + panel_height - 28

        for i in range(self.max_attempts):

            if i < self.attempts:
                color = (210, 75, 75)
            else:
                color = (75, 75, 85)

            self.renderer.draw_rectangle(
                bar_x + i * 28,
                bar_y,
                20,
                10,
                self.normalize_color(color)
            )
