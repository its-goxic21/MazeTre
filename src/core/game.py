
import random
import pygame
from pygame.locals import DOUBLEBUF, OPENGL

from .renderer import Renderer
from .asset_loader import AssetLoader

from world.tilemap import TileMap
from world.levels import MONSTER_PATHS
from entities.player import Player
from entities.treasure import Treasure
from entities.monster import Monster

from systems.respawn import RespawnSystem
from systems.rotation import RotationSystem
from systems.life_system import LifeSystem
from systems.level_manager import LevelManager
from systems.puzzle import Puzzle

from ui.hud import HUD
from ui.menu import Menu


class Game:

    def __init__(self, width, height, title, fps):

        self.width = width
        self.height = height
        self.title = title
        self.fps = fps

        self.running = True

        # Core
        self.renderer = None
        self.assets = None
        self.clock = None

        # World
        self.tilemap = None
        self.floor_texture = None
        self.wall_textures = {}

        # Player
        self.player = None
        self.player_textures = {}

        # Gameplay systems
        self.respawn_system = None
        self.rotation_system = None
        self.life_system = None
        self.level_manager = None

        # Treasure
        self.treasure_textures = {}
        self.treasures = []
        self.active_treasure = None

        self.keys_collected = 0
        self.treasures_collected = 0

        # Overall game statistics
        self.total_retries = 0
        self.total_deaths = 0
        self.total_collections = 0
        self.total_play_time = 0.0

        # Spikes (D) & Exit (E)
        self.spikes = []
        self.spike_timer = 0.0
        self.spikes_active = True
        self.spike_interval = 0.8
        self.spike_cooldown = 0.0
        self.monsters = []
        self.monster_textures = []

        # Effects & Popups
        self.respawn_effect_textures = []
        self.collection_effect_textures = []
        self.spawn_anim_timer = 0.0
        self.spawn_anim_duration = 0.6
        self.item_anim_timer = 0.0
        self.item_anim_duration = 0.6
        self.item_anim_pos = None
        self.popup_timer = 0.0
        self.popup_text = ""
        self.popup_texture = None

        # Puzzle
        self.puzzle = None

        # UI
        self.hud = None
        self.hud_textures = {}

        # Menu states
        # MAIN_MENU, HOW_TO_PLAY, PLAYING,
        # PAUSED, GAME_OVER, VICTORY, STATISTICS
        self.menu = None
        self.menu_state = "MAIN_MENU"

    # ==========================================
    # INITIALIZATION
    # ==========================================

    def initialize(self):

        pygame.init()

        pygame.display.set_caption(self.title)

        pygame.display.set_mode(
            (self.width, self.height),
            DOUBLEBUF | OPENGL
        )

        # Renderer
        self.renderer = Renderer(
            self.width,
            self.height
        )

        self.renderer.initialize()

        # Asset Loader
        self.assets = AssetLoader()

        # ======================================
        # LOAD UI ASSETS
        # ======================================

        self.hud_textures = {

            "heart": self.assets.load_texture(
                "icon_heart",
                "ui/icon_heart.png"
            ),

            "key": self.assets.load_texture(
                "icon_key",
                "ui/icon_key.png"
            ),

            "treasure": self.assets.load_texture(
                "icon_treasure",
                "ui/icon_treasure.png"
            ),

            "pause": self.assets.load_texture(
                "icon_pause",
                "ui/icon_pause.png"
            )
        }

        # ======================================
        # LOAD TREASURE ASSETS
        # ======================================

        self.treasure_textures = {

            "closed": self.assets.load_texture(
                "chest_closed",
                "treasures/chest_closed.png"
            ),

            "open": self.assets.load_texture(
                "chest_open",
                "treasures/chest_open.png"
            ),

            "key": self.assets.load_texture(
                "treasure_key",
                "treasures/key.png"
            )
        }

        print("[TREASURE] Textures loaded!")

        # ======================================
        # LOAD PUZZLE ASSETS
        # ======================================

        self.puzzle_card_back = self.assets.load_texture(
            "puzzle_card_back",
            "ui/inventory_slot.png"
        )

        self.puzzle_card_textures = {

            "chest": self.assets.load_texture(
                "puzzle_chest",
                "treasures/chest_open.png"
            ),

            "coin": self.assets.load_texture(
                "puzzle_coin",
                "treasures/coin.png"
            ),

            "door": self.assets.load_texture(
                "puzzle_door",
                "treasures/exit_door.png"
            ),

            "gem": self.assets.load_texture(
                "puzzle_gem",
                "treasures/gem.png"
            ),

            "key": self.assets.load_texture(
                "puzzle_key",
                "treasures/key.png"
            ),

            "trap": self.assets.load_texture(
                "puzzle_trap",
                "treasures/spike_trap.png"
            )
        }

        # ======================================
        # INITIALIZE PUZZLE SYSTEM
        # ======================================

        self.puzzle = Puzzle(
            self.renderer
        )

        print("[PUZZLE] Puzzle System: Ready")

        # ======================================
        # LOAD ENVIRONMENT ASSETS
        # ======================================

        self.floor_texture = self.assets.load_texture(
            "floor",
            "environment/floor_stone.png"
        )

        self.wall_textures = {

            "horizontal": self.assets.load_texture(
                "wall_horizontal",
                "environment/wall_horizontal.png"
            ),

            "vertical": self.assets.load_texture(
                "wall_vertical",
                "environment/wall_vertical.png"
            ),

            "corner_bl": self.assets.load_texture(
                "wall_corner_bl",
                "environment/wall_corner_bl.png"
            ),

            "corner_br": self.assets.load_texture(
                "wall_corner_br",
                "environment/wall_corner_br.png"
            ),

            "corner_tl": self.assets.load_texture(
                "wall_corner_tl",
                "environment/wall_corner_tl.png"
            ),

            "corner_tr": self.assets.load_texture(
                "wall_corner_tr",
                "environment/wall_corner_tr.png"
            ),

            "cross": self.assets.load_texture(
                "wall_cross",
                "environment/wall_cross.png"
            ),

            "deadend": self.assets.load_texture(
                "wall_deadend",
                "environment/wall_deadend.png"
            )
        }

        # ======================================
        # INITIALIZE TILEMAP
        # ======================================

        self.tilemap = TileMap(
            self.renderer,
            self.floor_texture,
            self.wall_textures
        )

        # ======================================
        # LOAD PLAYER ASSETS
        # ======================================

        self.player_textures = {

            "up": self.assets.load_texture(
                "player_up",
                "player/player_up.png"
            ),

            "down": self.assets.load_texture(
                "player_down",
                "player/player_down.png"
            ),

            "left": self.assets.load_texture(
                "player_left",
                "player/player_left.png"
            ),

            "right": self.assets.load_texture(
                "player_right",
                "player/player_right.png"
            )
        }

        # ======================================
        # INITIALIZE PLAYER
        # ======================================

        self.player = Player(
            self.renderer,
            self.tilemap,
            self.player_textures
        )

        # ======================================
        # INITIALIZE RESPAWN SYSTEM
        # ======================================

        self.respawn_system = RespawnSystem(
            self.player,
            spawn_x=1,
            spawn_y=1
        )

        # ======================================
        # INITIALIZE ROTATION SYSTEM
        # ======================================

        self.rotation_system = RotationSystem(
            self.tilemap,
            self.respawn_system
        )

        # ======================================
        # INITIALIZE LIFE SYSTEM
        # ======================================

        self.life_system = LifeSystem(
            self.rotation_system
        )

        # ======================================
        # INITIALIZE LEVEL MANAGER
        # ======================================

        self.level_manager = LevelManager(
            self.tilemap,
            self.respawn_system,
            self.life_system
        )

        self.life_system.level_manager = self.level_manager

        # ======================================
        # INITIALIZE HUD
        # ======================================

        self.hud = HUD(
            self.renderer,
            self.hud_textures
        )

        # ======================================
        # INITIALIZE MENU
        # ======================================

        self.menu = Menu(
            self.width,
            self.height
        )

        self.menu_state = "MAIN_MENU"

        self.monster_textures = [
            self.assets.load_texture(f"wraith_idle_{i}", f"monsters/wraith/wraith_idle_{i}.png")
            for i in range(1, 5)
        ]

        self.treasure_textures["open"] = self.assets.load_texture(
            "chest_open",
            "treasures/chest_open.png"
        )
        self.respawn_effect_textures = [
            self.assets.load_texture(f"respawn_effect_{i}", f"effects/respawn_effect_{i}.png")
            for i in range(1, 5)
        ]
        self.collection_effect_textures = [
            self.assets.load_texture(f"collection_effect_{i}", f"effects/collection_effect_{i}.png")
            for i in range(1, 5)
        ]

        # ======================================
        # INITIALIZE LEVEL ENTITIES
        # ======================================

        self.build_level_entities()

        print("[TREASURE] Treasure System: Ready")

        # ======================================
        # INITIALIZATION COMPLETE
        # ======================================

        print("================================")
        print("[GAME] Initialization complete!")

        print(
            "[PLAYER] Position:",
            self.player.grid_x,
            self.player.grid_y
        )

        print("[MAP] Rotation:", self.tilemap.rotation)
        print("[SYSTEM] Respawn System: Ready")
        print("[SYSTEM] Rotation System: Ready")
        print("[SYSTEM] Life System: Ready")
        print("[SYSTEM] Level Manager: Ready")
        print("[SYSTEM] HUD: Ready")
        print("================================")

        self.clock = pygame.time.Clock()

    # ==========================================
    # EVENT HANDLING
    # ==========================================

    def handle_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                self.running = False
                continue

            # ESC handling
            if (
                event.type == pygame.KEYDOWN
                and event.key == pygame.K_ESCAPE
            ):

                if self.menu_state == "MAIN_MENU":
                    self.running = False

                elif self.menu_state == "HOW_TO_PLAY":
                    self.menu_state = "MAIN_MENU"

                elif self.menu_state == "PLAYING":
                    self.menu_state = "PAUSED"

                elif self.menu_state == "PAUSED":
                    self.menu_state = "PLAYING"

                continue

            # Menu input
            if self.menu_state != "PLAYING":

                if (
                    event.type == pygame.MOUSEBUTTONDOWN
                    and event.button == 1
                ):

                    action = self.menu.handle_click(
                        event.pos,
                        self.menu_state
                    )

                    self.handle_menu_action(action)

                continue

            # Gameplay keyboard input
            if event.type == pygame.KEYDOWN:

                testing_levels = {
                    pygame.K_8: 1,
                    pygame.K_KP8: 1,
                    pygame.K_9: 2,
                    pygame.K_KP9: 2,
                    pygame.K_0: 3,
                    pygame.K_KP0: 3,
                }

                if event.key in testing_levels:
                    self.set_testing_level(testing_levels[event.key])
                    continue

                # Jangan proses gerakan ketika puzzle aktif.
                if self.puzzle.active:
                    continue

                if event.key in (pygame.K_w, pygame.K_UP):
                    self.player.move(0, -1)

                elif event.key in (pygame.K_s, pygame.K_DOWN):
                    self.player.move(0, 1)

                elif event.key in (pygame.K_a, pygame.K_LEFT):
                    self.player.move(-1, 0)

                elif event.key in (pygame.K_d, pygame.K_RIGHT):
                    self.player.move(1, 0)

                elif event.key == pygame.K_e:

                    if self.active_treasure is not None:
                        print("[PUZZLE] Puzzle is already active!")

                    else:

                        for treasure in self.treasures:

                            if treasure.interact(self.player):

                                self.active_treasure = treasure

                                self.puzzle.start()

                                print(
                                    "[PUZZLE] Picture Matching started!"
                                )

                                break

            # Gameplay mouse input
            elif event.type == pygame.MOUSEBUTTONDOWN:

                if event.button == 1 and self.puzzle.active:
                    self.handle_puzzle_click(*event.pos)

                if event.button == 1:

                    pause_rect = pygame.Rect(
                        self.width - 55,
                        25,
                        36,
                        36
                    )

                    if pause_rect.collidepoint(event.pos):

                        self.menu_state = "PAUSED"
                        continue

    # ==========================================
    # MENU ACTIONS
    # ==========================================

    def handle_menu_action(self, action):

        if action is None:
            return

        if action == "PLAY":
            self.start_new_game()

        elif action == "HOW_TO_PLAY":
            self.menu_state = "HOW_TO_PLAY"

        elif action == "EXIT":
            self.running = False

        elif action == "RESUME":
            self.menu_state = "PLAYING"

        elif action == "RESTART":
            # Restart from pause does not count as Retry.
            self.restart_current_level()

        elif action == "MAIN_MENU":
            self.menu_state = "MAIN_MENU"

        elif action == "RETRY":
            # Count only when the Retry button is pressed.
            self.total_retries += 1

            print(
                "[STATS] Total retries:",
                self.total_retries
            )

            self.restart_current_level()

    def start_new_game(self):

        # Reset overall statistics for a new run.
        self.total_retries = 0
        self.total_deaths = 0
        self.total_collections = 0
        self.total_play_time = 0.0

        self.level_manager.current_level = 1

        self.restart_current_level()

        print("[STATS] New game statistics initialized!")

    def restart_current_level(self):

        self.puzzle.close()

        self.active_treasure = None

        self.level_manager.reset_current_level()

        self.build_level_entities()

        self.menu_state = "PLAYING"

        print("[GAME] Level restarted!")

    def set_testing_level(self, level):

        self.puzzle.close()
        self.active_treasure = None

        self.level_manager.set_level(level)
        self.build_level_entities()

        self.menu_state = "PLAYING"

        print(f"[GAME] Testing level set to {level}.")

    # ==========================================
    # PUZZLE INPUT
    # ==========================================

    def handle_puzzle_click(self, mouse_x, mouse_y):

        width = self.renderer.width
        height = self.renderer.height

        panel_width = 540
        panel_height = 300

        panel_x = (width - panel_width) // 2
        panel_y = (height - panel_height) // 2

        card_width = self.puzzle.card_width
        card_height = self.puzzle.card_height
        card_gap = self.puzzle.card_gap

        grid_width = (
            card_width * 4
            + card_gap * 3
        )

        start_x = panel_x + (panel_width - grid_width) // 2
        start_y = panel_y + 65

        for index in range(len(self.puzzle.cards)):

            row = index // 4
            col = index % 4

            x = start_x + col * (card_width + card_gap)
            y = start_y + row * (card_height + card_gap)

            if (
                x <= mouse_x <= x + card_width
                and y <= mouse_y <= y + card_height
            ):

                result = self.puzzle.select_card(index)

                if result:
                    print("[PUZZLE] Result:", result)

                break

    # ==========================================
    # LIFE LOSS HANDLING
    # ==========================================

    def handle_life_loss(self, reason):

        previous_lives = self.life_system.lives

        # Count every lost life.
        self.total_deaths += 1

        print(
            "[STATS] Total deaths:",
            self.total_deaths
        )

        self.life_system.lose_life(reason)

        if previous_lives == 1:

            self.puzzle.close()

            self.active_treasure = None

            self.build_level_entities()

            self.menu_state = "GAME_OVER"

            print("[GAME] Game Over menu opened.")

    # ==========================================
    # BUILD LEVEL ENTITIES
    # ==========================================

    def build_level_entities(self):

        # Spawn player at S
        sx, sy = self.tilemap.start_pos

        self.respawn_system.spawn_x = sx
        self.respawn_system.spawn_y = sy

        self.respawn_system.respawn_player()

        # Reset level counters
        self.keys_collected = 0
        self.treasures_collected = 0
        self.active_treasure = None

        # Build treasures: M = TRAP
        # T = 1 random KEY + rest COLLECTION
        self.treasures = []

        for mx, my in self.tilemap.monster_positions:

            self.treasures.append(
                Treasure(
                    self.renderer,
                    self.tilemap,
                    self.treasure_textures["closed"],
                    mx,
                    my,
                    Treasure.TRAP
                )
            )

        t_positions = list(
            self.tilemap.treasure_positions
        )

        random.shuffle(t_positions)

        for idx, (tx, ty) in enumerate(t_positions):

            t_type = (
                Treasure.KEY
                if idx == 0
                else Treasure.COLLECTION
            )

            self.treasures.append(
                Treasure(
                    self.renderer,
                    self.tilemap,
                    self.treasure_textures["closed"],
                    tx,
                    ty,
                    t_type
                )
            )

        # Build spikes (D)
        self.spikes = list(
            self.tilemap.spike_positions
        )

        self.spike_timer = 0.0
        self.spikes_active = True
        self.spike_cooldown = 0.0

        # Build patrolling monsters
        self.monsters = [
            Monster(
                self.renderer,
                self.tilemap,
                self.monster_textures,
                cfg["waypoints"],
                loop=cfg["loop"],
                move_interval=0.5
            )
            for cfg in MONSTER_PATHS.get(self.level_manager.current_level, [])
        ]

        self.spawn_anim_timer = self.spawn_anim_duration

    # ==========================================
    # UPDATE
    # ==========================================

    def update(self, delta_time):

        if self.menu_state != "PLAYING":
            return

        # Count active gameplay time only.
        # Pause and menu time are excluded.
        self.total_play_time += delta_time

        if self.spawn_anim_timer > 0.0:
            self.spawn_anim_timer = max(0.0, self.spawn_anim_timer - delta_time)
        if self.item_anim_timer > 0.0:
            self.item_anim_timer = max(0.0, self.item_anim_timer - delta_time)
        if self.popup_timer > 0.0:
            self.popup_timer = max(0.0, self.popup_timer - delta_time)

        # Update spike 0.8s toggle
        self.spike_timer += delta_time

        if self.spike_timer >= self.spike_interval:

            self.spike_timer -= self.spike_interval

            self.spikes_active = not self.spikes_active

        if self.spike_cooldown > 0.0:

            self.spike_cooldown = max(
                0.0,
                self.spike_cooldown - delta_time
            )

        # Update patrolling monsters & check collision
        if not self.puzzle.active:
            for monster in self.monsters:
                monster.update(delta_time)
                if self.spike_cooldown <= 0.0 and monster.is_colliding_with(self.player):
                    self.spike_cooldown = 1.0
                    self.handle_life_loss("Hit patrolling monster")
                    return

        # Check spike collision
        if (
            not self.puzzle.active
            and self.spikes_active
            and self.spike_cooldown <= 0.0
        ):

            for sp_x, sp_y in self.spikes:

                scr_x, scr_y = self.tilemap.world_to_screen(
                    sp_x,
                    sp_y
                )

                if (
                    self.player.grid_x == scr_x
                    and self.player.grid_y == scr_y
                ):

                    self.spike_cooldown = 1.0

                    self.handle_life_loss(
                        "Hit spike trap"
                    )

                    return

        # Check exit collision (requires at least 1 key)
        if (
            not self.puzzle.active
            and self.tilemap.exit_pos is not None
            and self.keys_collected > 0
        ):

            ex_x, ex_y = self.tilemap.world_to_screen(
                *self.tilemap.exit_pos
            )

            if (
                self.player.grid_x == ex_x
                and self.player.grid_y == ex_y
            ):

                if (
                    self.level_manager.current_level
                    < self.level_manager.max_level
                ):

                    next_lvl = (
                        self.level_manager.current_level + 1
                    )

                    print(
                        f"[LEVEL] Advancing to Level {next_lvl}!"
                    )

                    self.level_manager.set_level(next_lvl)

                    self.build_level_entities()

                else:

                    print(
                        "[GAME] All available levels completed!"
                    )

                    self.puzzle.close()

                    self.active_treasure = None

                    # Open final statistics screen.
                    self.menu_state = "STATISTICS"

                    print("========== FINAL STATISTICS ==========")
                    print("Retries:", self.total_retries)
                    print("Deaths:", self.total_deaths)
                    print("Collections:", self.total_collections)
                    print("Play Time:", self.total_play_time)
                    print("======================================")

                return

        # Update puzzle timer
        result = None

        if self.puzzle.active:
            result = self.puzzle.update(delta_time)

        # ======================================
        # PUZZLE FAILED
        # ======================================

        if result == "failed" or self.puzzle.failed:

            print(
                "[PUZZLE] Picture Matching failed!"
            )

            if self.active_treasure is not None:

                self.active_treasure.complete_puzzle(
                    False
                )

            self.puzzle.close()

            self.active_treasure = None

            self.handle_life_loss(
                "Picture Matching failed"
            )

            return

        # ======================================
        # PUZZLE SUCCESS
        # ======================================

        if result == "success" or self.puzzle.completed:

            print(
                "[PUZZLE] Picture Matching completed!"
            )

            if self.active_treasure is not None:

                treasure = self.active_treasure

                treasure.complete_puzzle(True)
                treasure.texture = self.treasure_textures["open"]

                if treasure.treasure_type == "collection":

                    self.treasures_collected += 1
                    self.total_collections += 1
                    self.item_anim_timer = self.item_anim_duration
                    self.item_anim_pos = (treasure.grid_x, treasure.grid_y)
                    self.popup_timer = 1.5
                    self.popup_text = "COLLECTION FOUND!"
                    self.popup_texture = self.puzzle_card_textures.get("gem")

                    print(
                        "[GAME] Treasures collected:",
                        self.treasures_collected
                    )

                    print(
                        "[STATS] Total collections:",
                        self.total_collections
                    )

                elif treasure.treasure_type == "key":

                    self.keys_collected += 1
                    self.item_anim_timer = self.item_anim_duration
                    self.item_anim_pos = (treasure.grid_x, treasure.grid_y)
                    self.popup_timer = 1.5
                    self.popup_text = "KEY FOUND!"
                    self.popup_texture = self.puzzle_card_textures.get("key")

                    print(
                        "[GAME] Keys collected:",
                        self.keys_collected
                    )

                elif treasure.treasure_type == "trap":

                    self.popup_timer = 1.8
                    self.popup_text = "ANDA TERKENA JEBAKAN!"
                    self.popup_texture = self.puzzle_card_textures.get("trap")
                    self.spawn_anim_timer = self.spawn_anim_duration

                    print(
                        "[GAME] Trap treasure activated!"
                    )

                    self.active_treasure = None

                    self.puzzle.close()

                    self.handle_life_loss(
                        "Trap treasure activated"
                    )

                    return

            self.active_treasure = None

            self.puzzle.close()

    # ==========================================
    # RENDER
    # ==========================================

    def render(self):

        self.renderer.clear()

        # Render world during gameplay and overlays
        if self.menu_state in (
            "PLAYING",
            "PAUSED",
            "GAME_OVER",
            "VICTORY"
        ):

            self.tilemap.draw()

            # Exit
            if self.tilemap.exit_pos is not None:

                ex_x, ex_y = self.tilemap.world_to_screen(
                    *self.tilemap.exit_pos
                )

                px = (
                    self.tilemap.offset_x
                    + ex_x * self.tilemap.tile_size
                )

                py = (
                    self.tilemap.offset_y
                    + ex_y * self.tilemap.tile_size
                )

                self.renderer.draw_texture(
                    self.puzzle_card_textures["door"],
                    px,
                    py,
                    self.tilemap.tile_size,
                    self.tilemap.tile_size
                )

            # Spikes
            if self.spikes_active:

                for sp_x, sp_y in self.spikes:

                    scr_x, scr_y = self.tilemap.world_to_screen(
                        sp_x,
                        sp_y
                    )

                    px = (
                        self.tilemap.offset_x
                        + scr_x * self.tilemap.tile_size
                    )

                    py = (
                        self.tilemap.offset_y
                        + scr_y * self.tilemap.tile_size
                    )

                    self.renderer.draw_texture(
                        self.puzzle_card_textures["trap"],
                        px,
                        py,
                        self.tilemap.tile_size,
                        self.tilemap.tile_size
                    )

            # Treasures
            for treasure in self.treasures:
                treasure.draw()

            # Draw patrolling monsters
            for monster in self.monsters:
                monster.draw()

            # Player
            self.player.draw()

            # Draw spawn animation over player
            if self.spawn_anim_timer > 0.0 and self.respawn_effect_textures:
                progress = 1.0 - (self.spawn_anim_timer / self.spawn_anim_duration)
                idx = min(len(self.respawn_effect_textures) - 1, int(progress * len(self.respawn_effect_textures)))
                ts = self.tilemap.tile_size
                px = self.tilemap.offset_x + self.player.grid_x * ts
                py = self.tilemap.offset_y + self.player.grid_y * ts
                self.renderer.draw_texture(self.respawn_effect_textures[idx], px, py, ts, ts)

            # Draw collection/key effect over treasure
            if self.item_anim_timer > 0.0 and self.item_anim_pos and self.collection_effect_textures:
                progress = 1.0 - (self.item_anim_timer / self.item_anim_duration)
                idx = min(len(self.collection_effect_textures) - 1, int(progress * len(self.collection_effect_textures)))
                sx, sy = self.tilemap.world_to_screen(*self.item_anim_pos)
                ts = self.tilemap.tile_size
                px = self.tilemap.offset_x + sx * ts
                py = self.tilemap.offset_y + sy * ts
                self.renderer.draw_texture(self.collection_effect_textures[idx], px, py, ts, ts)

            # Draw auto-hide center popup
            if self.popup_timer > 0.0 and self.popup_text:
                box_w, box_h = 340, 110
                bx = (self.width - box_w) // 2
                by = (self.height - box_h) // 2
                self.renderer.draw_rectangle(bx, by, box_w, box_h, (0.08, 0.08, 0.12, 0.9))
                if self.popup_texture is not None:
                    self.renderer.draw_texture(self.popup_texture, bx + 20, by + 25, 60, 60)
                    self.menu._text(self.popup_text, bx + 95, by + 44, self.menu.stat_font)
                else:
                    self.menu._text(self.popup_text, bx + 30, by + 44, self.menu.stat_font)

            # HUD
            self.hud.draw(
                lives=self.life_system.lives,
                level=self.level_manager.current_level,
                keys=self.keys_collected,
                treasures=self.treasures_collected
            )

            # Puzzle overlay
            if (
                self.puzzle.active
                and self.menu_state == "PLAYING"
            ):

                self.puzzle.draw()

        # Menu overlay
        if self.menu_state != "PLAYING":

            stats = {
                "retries": self.total_retries,
                "deaths": self.total_deaths,
                "collections": self.total_collections,
                "play_time": self.total_play_time
            }

            self.menu.draw(
                self.menu_state,
                stats
            )

        pygame.display.flip()

    # ==========================================
    # GAME LOOP
    # ==========================================

    def run(self):

        try:

            self.initialize()

            while self.running:

                delta_time = (
                    self.clock.tick(self.fps) / 1000.0
                )

                self.handle_events()

                self.update(delta_time)

                self.render()

        finally:

            if self.assets is not None:
                self.assets.unload_all()

            pygame.quit()

            print("[GAME] Shutdown complete!")
