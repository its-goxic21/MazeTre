
class LifeSystem:

    MAX_LIVES = 3

    def __init__(self, rotation_system):

        self.rotation_system = rotation_system

        self.level_manager = None

        self.lives = self.MAX_LIVES

    def lose_life(self, reason="Unknown"):

        if self.lives <= 0:
            return False

        self.lives -= 1

        print("================================")
        print(f"[LIFE] Reason: {reason}")
        print(f"[LIFE] Remaining: {self.lives}")
        print("================================")

        if self.lives > 0:

            self.rotation_system.rotate_and_respawn()

        else:

            self.handle_game_over()

        return True

    def handle_game_over(self):

        print("[LIFE] All chances exhausted!")
        print("[LIFE] Game Over!")

        if self.level_manager is not None:

            self.level_manager.handle_game_over()

    def reset_lives(self):

        self.lives = self.MAX_LIVES

        print("[LIFE] Lives restored:", self.lives)
