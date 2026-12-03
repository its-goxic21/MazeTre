
class TileMap:

    FLOOR = 0
    WALL = 1

    def __init__(self, renderer, floor_texture, wall_textures):

        self.renderer = renderer
        self.floor_texture = floor_texture
        self.wall_textures = wall_textures

        self.tile_size = 32

        self.width = 20
        self.height = 15

        # Rotasi map: 0, 90, 180, 270
        self.rotation = 0

        self.offset_x = 0
        self.offset_y = 0

        self.grid = self.create_maze()

        self.update_layout()

    def create_maze(self):

        grid = []

        for y in range(self.height):

            row = []

            for x in range(self.width):

                if (
                    x == 0 or
                    y == 0 or
                    x == self.width - 1 or
                    y == self.height - 1
                ):
                    row.append(self.WALL)

                else:
                    row.append(self.FLOOR)

            grid.append(row)

        walls = [
            (3, 2), (4, 2), (5, 2), (6, 2),
            (8, 2), (9, 2), (10, 2),
            (3, 3), (6, 3), (10, 3),
            (3, 4), (4, 4), (6, 4),
            (6, 5), (7, 5), (8, 5),
            (11, 5), (12, 5), (13, 5),
            (3, 7), (4, 7), (5, 7),
            (8, 7), (9, 7), (10, 7),
            (13, 7), (14, 7),
            (3, 8), (10, 8), (13, 8),
            (3, 9), (4, 9), (5, 9),
            (7, 9), (8, 9), (13, 9),
            (7, 10), (13, 10),
            (7, 11), (8, 11), (9, 11),
            (12, 11), (13, 11)
        ]

        for x, y in walls:
            grid[y][x] = self.WALL

        return grid

    # Ukuran map setelah rotasi
    @property
    def screen_width(self):

        if self.rotation in (90, 270):
            return self.height

        return self.width

    @property
    def screen_height(self):

        if self.rotation in (90, 270):
            return self.width

        return self.height

    def update_layout(self):

        map_pixel_width = (
            self.screen_width * self.tile_size
        )

        map_pixel_height = (
            self.screen_height * self.tile_size
        )

        self.offset_x = (
            self.renderer.width - map_pixel_width
        ) // 2

        self.offset_y = (
            self.renderer.height - map_pixel_height
        ) // 2

    # Mengubah koordinat grid asli menjadi koordinat tampilan
    def world_to_screen(self, x, y):

        if self.rotation == 0:
            return x, y

        elif self.rotation == 90:
            return self.height - 1 - y, x

        elif self.rotation == 180:
            return (
                self.width - 1 - x,
                self.height - 1 - y
            )

        elif self.rotation == 270:
            return y, self.width - 1 - x

    # Mengubah koordinat tampilan menjadi koordinat grid asli
    def screen_to_world(self, x, y):

        if self.rotation == 0:
            return x, y

        elif self.rotation == 90:
            return y, self.height - 1 - x

        elif self.rotation == 180:
            return (
                self.width - 1 - x,
                self.height - 1 - y
            )

        elif self.rotation == 270:
            return self.width - 1 - y, x

    # Memeriksa apakah posisi tampilan merupakan dinding
    def is_wall_screen(self, x, y):

        if (
            x < 0 or
            y < 0 or
            x >= self.screen_width or
            y >= self.screen_height
        ):
            return True

        world_x, world_y = self.screen_to_world(x, y)

        return (
            self.grid[world_y][world_x] == self.WALL
        )

    # Memutar map 90 derajat searah jarum jam
    def rotate_map(self):

        self.rotation = (self.rotation + 90) % 360

        self.update_layout()

        print(f"[MAP] Rotation: {self.rotation} degrees")

    def get_wall_texture(self, x, y):

        neighbors = set()

        directions = {
            "U": (0, -1),
            "D": (0, 1),
            "L": (-1, 0),
            "R": (1, 0)
        }

        for direction, (dx, dy) in directions.items():

            nx = x + dx
            ny = y + dy

            if (
                0 <= nx < self.width and
                0 <= ny < self.height and
                self.grid[ny][nx] == self.WALL
            ):
                neighbors.add(direction)

        if len(neighbors) >= 3:
            return self.wall_textures["cross"]

        if neighbors == {"L", "R"}:
            return self.wall_textures["horizontal"]

        if neighbors == {"U", "D"}:
            return self.wall_textures["vertical"]

        corners = {
            frozenset({"U", "L"}): "corner_tl",
            frozenset({"U", "R"}): "corner_tr",
            frozenset({"D", "L"}): "corner_bl",
            frozenset({"D", "R"}): "corner_br"
        }

        corner = corners.get(frozenset(neighbors))

        if corner:
            return self.wall_textures[corner]

        return self.wall_textures["deadend"]

    def draw(self):

        for y in range(self.height):

            for x in range(self.width):

                # Cari posisi visual setelah rotasi
                screen_col, screen_row = self.world_to_screen(x, y)

                screen_x = (
                    self.offset_x +
                    screen_col * self.tile_size
                )

                screen_y = (
                    self.offset_y +
                    screen_row * self.tile_size
                )

                # Gambar lantai
                self.renderer.draw_texture(
                    self.floor_texture,
                    screen_x,
                    screen_y,
                    self.tile_size,
                    self.tile_size
                )

                # Gambar dinding
                if self.grid[y][x] == self.WALL:

                    wall_texture = self.get_wall_texture(x, y)

                    self.renderer.draw_texture(
                        wall_texture,
                        screen_x,
                        screen_y,
                        self.tile_size,
                        self.tile_size,
                        self.rotation
                    )

    def rotate_map(self):

        self.rotation = (self.rotation + 90) % 360

        self.update_layout()

        print(f"[MAP] Rotation: {self.rotation} degrees")