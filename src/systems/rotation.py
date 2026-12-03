
class RotationSystem:

    def __init__(self, tilemap, respawn_system):

        self.tilemap = tilemap
        self.respawn_system = respawn_system

    def rotate_and_respawn(self):

        # Rotate map 90 degrees clockwise
        self.tilemap.rotate_map()

        # Respawn player
        self.respawn_system.respawn_player()

        print("[ROTATION] Map rotated and player respawned!")
