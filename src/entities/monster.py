class Monster:

    def __init__(
        self,
        renderer,
        tilemap,
        textures,
        waypoints,
        loop=True,
        move_interval=0.5,
        anim_interval=0.15
    ):
        self.renderer = renderer
        self.tilemap = tilemap
        self.textures = textures
        self.waypoints = list(waypoints)
        self.loop = loop
        self.move_interval = move_interval
        self.anim_interval = anim_interval

        self.wp_index = 0
        self.wp_dir = 1
        self.move_timer = 0.0

        self.frame_index = 0
        self.anim_timer = 0.0

        if self.waypoints:
            self.grid_x, self.grid_y = self.waypoints[0]
        else:
            self.grid_x, self.grid_y = 0, 0

    def update(self, delta_time):
        if self.textures:
            self.anim_timer += delta_time
            if self.anim_timer >= self.anim_interval:
                self.anim_timer -= self.anim_interval
                self.frame_index = (self.frame_index + 1) % len(self.textures)

        if len(self.waypoints) <= 1:
            return

        self.move_timer += delta_time
        if self.move_timer >= self.move_interval:
            self.move_timer -= self.move_interval
            if self.loop:
                self.wp_index = (self.wp_index + 1) % len(self.waypoints)
            else:
                next_idx = self.wp_index + self.wp_dir
                if next_idx >= len(self.waypoints) or next_idx < 0:
                    self.wp_dir *= -1
                    next_idx = self.wp_index + self.wp_dir
                self.wp_index = next_idx

            self.grid_x, self.grid_y = self.waypoints[self.wp_index]

    def is_colliding_with(self, player):
        scr_x, scr_y = self.tilemap.world_to_screen(self.grid_x, self.grid_y)
        return player.grid_x == scr_x and player.grid_y == scr_y

    def draw(self):
        if not self.textures:
            return

        texture = self.textures[self.frame_index]
        scr_x, scr_y = self.tilemap.world_to_screen(self.grid_x, self.grid_y)
        tile_size = self.tilemap.tile_size

        px = self.tilemap.offset_x + scr_x * tile_size
        py = self.tilemap.offset_y + scr_y * tile_size

        self.renderer.draw_texture(
            texture,
            px,
            py,
            tile_size,
            tile_size
        )
