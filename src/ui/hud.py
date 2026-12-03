
class HUD:

    def __init__(self, renderer, textures):

        self.renderer = renderer
        self.textures = textures

        self.max_lives = 3

        self.heart_size = 30
        self.icon_size = 30
        self.pause_size = 36

    def draw_number(self, number, x, y, color):

        segments = {
            0: "abcdef",
            1: "bc",
            2: "abged",
            3: "abgcd",
            4: "fgbc",
            5: "afgcd",
            6: "afgecd",
            7: "abc",
            8: "abcdefg",
            9: "abfgcd"
        }

        segment_map = {
            "a": (4, 0, 12, 3),
            "b": (16, 3, 3, 10),
            "c": (16, 17, 3, 10),
            "d": (4, 27, 12, 3),
            "e": (1, 17, 3, 10),
            "f": (1, 3, 3, 10),
            "g": (4, 13, 12, 3)
        }

        for digit_index, digit in enumerate(str(max(0, number))):

            if not digit.isdigit():
                continue

            for segment in segments[int(digit)]:

                sx, sy, sw, sh = segment_map[segment]

                self.renderer.draw_rectangle(
                    x + digit_index * 23 + sx,
                    y + sy,
                    sw,
                    sh,
                    color
                )

    def draw(self, lives=3, level=1, keys=0, treasures=0):

        # Warna angka
        gold = (1.0, 0.80, 0.40, 1.0)

        # Posisi HUD
        center_x = self.renderer.width // 2

        start_x = center_x - 210
        start_y = 25

        # =================================
        # LIVES
        # =================================

        for i in range(self.max_lives):

            if i < lives:

                self.renderer.draw_texture(
                    self.textures["heart"],
                    start_x + i * 38,
                    start_y,
                    self.heart_size,
                    self.heart_size
                )

        # =================================
        # KEYS
        # =================================

        key_x = start_x + 145

        self.renderer.draw_texture(
            self.textures["key"],
            key_x,
            start_y,
            self.icon_size,
            self.icon_size
        )

        self.draw_number(
            keys,
            key_x + 38,
            start_y,
            gold
        )

        # =================================
        # TREASURES
        # =================================

        treasure_x = start_x + 255

        self.renderer.draw_texture(
            self.textures["treasure"],
            treasure_x,
            start_y,
            self.icon_size,
            self.icon_size
        )

        self.draw_number(
            treasures,
            treasure_x + 38,
            start_y,
            gold
        )

        # =================================
        # LEVEL
        # =================================

        level_x = start_x + 365

        self.draw_number(
            level,
            level_x,
            start_y,
            gold
        )

        # =================================
        # PAUSE
        # =================================

        self.renderer.draw_texture(
            self.textures["pause"],
            self.renderer.width - 55,
            25,
            self.pause_size,
            self.pause_size
        )
