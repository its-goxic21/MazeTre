
class LevelManager:

    def __init__(self, tilemap, respawn_system, life_system, on_level_reset=None):

        self.tilemap = tilemap
        self.respawn_system = respawn_system
        self.life_system = life_system
        self.on_level_reset = on_level_reset

        self.current_level = 1
        self.max_level = 3

        print("[LEVEL] Level Manager initialized!")

    def handle_game_over(self):

        print("================================")
        print("[LEVEL] Game Over!")
        print("[LEVEL] Current Level:", self.current_level)

        if self.current_level > 1:
            self.current_level -= 1

            print(
                "[LEVEL] Returning to Level:",
                self.current_level
            )

        else:
            print("[LEVEL] Restarting Level 1!")

        self.reset_current_level()

    def reset_current_level(self):

        # Reset maze for current level
        self.tilemap.load_level(self.current_level)

        # Reset rotation
        self.tilemap.rotation = 0
        self.tilemap.update_layout()

        # Respawn player
        self.respawn_system.respawn_player()

        # Restore lives
        self.life_system.reset_lives()

        if self.on_level_reset:
            self.on_level_reset()

        print("[LEVEL] Reset complete!")
        print("[LEVEL] Current Level:", self.current_level)
        print("================================")

    def set_level(self, level):

        self.current_level = max(
            1,
            min(level, self.max_level)
        )

        self.reset_current_level()
