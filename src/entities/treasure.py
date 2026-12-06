
class Treasure:

    COLLECTION = "collection"
    TRAP = "trap"
    KEY = "key"

    def __init__(
        self,
        renderer,
        tilemap,
        texture,
        grid_x,
        grid_y,
        treasure_type
    ):

        self.renderer = renderer
        self.tilemap = tilemap
        self.texture = texture

        # Koordinat world
        self.grid_x = grid_x
        self.grid_y = grid_y

        self.treasure_type = treasure_type

        self.collected = False
        self.unlocked = False

        self.tile_size = 32

    # ======================================
    # PLAYER DISTANCE CHECK
    # ======================================

    def is_player_near(self, player):

        screen_x, screen_y = self.tilemap.world_to_screen(
            self.grid_x,
            self.grid_y
        )

        return (
            player.grid_x == screen_x and
            player.grid_y == screen_y
        )

    # ======================================
    # TREASURE INTERACTION
    # ======================================

    def interact(self, player):

        if self.collected or self.unlocked:
            return False

        if not self.is_player_near(player):
            return False

        self.unlocked = True

        print("================================")
        print("[TREASURE] Treasure discovered!")
        print("[TREASURE] Type:", self.treasure_type)
        print("[TREASURE] Picture Matching opened!")
        print("================================")

        return True

    # ======================================
    # PUZZLE RESULT
    # ======================================

    def complete_puzzle(self, success):

        if not self.unlocked:
            return False

        self.unlocked = False

        if not success:

            print("[TREASURE] Puzzle failed!")

            return False

        self.collected = True

        print("[TREASURE] Puzzle completed!")
        print("[TREASURE] Type:", self.treasure_type)

        if self.treasure_type == self.COLLECTION:

            print("[TREASURE] Added to collection!")

        elif self.treasure_type == self.TRAP:

            print("[TREASURE] Trap treasure activated!")

        elif self.treasure_type == self.KEY:

            print("[TREASURE] Key obtained!")

        return True

    # ======================================
    # RESET TREASURE
    # ======================================

    def reset(self):

        self.collected = False
        self.unlocked = False

        print(
            "[TREASURE] Reset:",
            self.treasure_type
        )

    # ======================================
    # DRAW TREASURE
    # ======================================

    def draw(self):

        if self.collected or self.texture is None:
            return

        screen_col, screen_row = self.tilemap.world_to_screen(
            self.grid_x,
            self.grid_y
        )

        tile_size = self.tilemap.tile_size

        screen_x = (
            self.tilemap.offset_x +
            screen_col * tile_size
        )

        screen_y = (
            self.tilemap.offset_y +
            screen_row * tile_size
        )

        self.renderer.draw_texture(
            self.texture,
            screen_x,
            screen_y,
            tile_size,
            tile_size
        )