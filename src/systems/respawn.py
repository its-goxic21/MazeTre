
class RespawnSystem:

    def __init__(self, player, spawn_x=1, spawn_y=1):

        self.player = player

        self.spawn_x = spawn_x
        self.spawn_y = spawn_y

    def respawn_player(self):

        sx, sy = self.player.tilemap.world_to_screen(
            self.spawn_x,
            self.spawn_y
        )
        self.player.grid_x = sx
        self.player.grid_y = sy

        self.player.direction = "down"

        print("[RESPAWN] Player respawned!")
