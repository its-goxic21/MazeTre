
class Player:

    def __init__(self, renderer, tilemap, textures):

        self.renderer = renderer
        self.tilemap = tilemap
        self.textures = textures

        self.tile_size = 32

        # Posisi aktual player
        self.grid_x = 1
        self.grid_y = 1

        self.direction = "down"

    def move(self, dx, dy):

        # Update arah hadap
        if dx > 0:
            self.direction = "right"

        elif dx < 0:
            self.direction = "left"

        elif dy > 0:
            self.direction = "down"

        elif dy < 0:
            self.direction = "up"

        # Hitung posisi tujuan
        new_x = self.grid_x + dx
        new_y = self.grid_y + dy

        # Periksa collision
        if self.tilemap.is_wall_screen(new_x, new_y):
            print("[PLAYER] Wall detected!")
            return

        # Update posisi
        self.grid_x = new_x
        self.grid_y = new_y

        print(
            f"[PLAYER] Position: ({self.grid_x}, {self.grid_y})"
        )

    def draw(self):

        tile_size = self.tilemap.tile_size

        screen_x = (
            self.tilemap.offset_x +
            self.grid_x * tile_size
        )

        screen_y = (
            self.tilemap.offset_y +
            self.grid_y * tile_size
        )

        texture = self.textures.get(self.direction)

        if texture is None:
            return

        # Player tidak ikut berotasi
        self.renderer.draw_texture(
            texture,
            screen_x,
            screen_y,
            tile_size,
            tile_size
        )
