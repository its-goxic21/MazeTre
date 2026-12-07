
import pygame
from OpenGL.GL import (
    GL_BLEND, GL_MODELVIEW, GL_ONE_MINUS_SRC_ALPHA,
    GL_PROJECTION, GL_QUADS, GL_SRC_ALPHA, glBegin, glBlendFunc,
    glColor4f, glDisable, glEnable, glEnd, glLoadIdentity, glMatrixMode,
    glOrtho, glPopMatrix, glPushMatrix, glVertex2f, glViewport,
    glRasterPos2f, glDrawPixels, glPixelStorei, GL_UNPACK_ALIGNMENT,
    GL_RGBA, GL_UNSIGNED_BYTE, GL_TEXTURE_2D, GL_DEPTH_TEST, glIsEnabled
)


class Menu:
    """Simple OpenGL overlay menu for MazeTre."""

    def __init__(self, width, height):
        self.width = width
        self.height = height

        pygame.font.init()

        self.title_font = pygame.font.SysFont("consolas", 48, bold=True)
        self.subtitle_font = pygame.font.SysFont("consolas", 20)
        self.button_font = pygame.font.SysFont("consolas", 25, bold=True)
        self.small_font = pygame.font.SysFont("consolas", 17)
        self.stat_font = pygame.font.SysFont("consolas", 22, bold=True)

        self.button_rects = []

    def _rect(self, x, y, w, h, color):
        glColor4f(*color)
        glBegin(GL_QUADS)

        glVertex2f(x, y)
        glVertex2f(x + w, y)
        glVertex2f(x + w, y + h)
        glVertex2f(x, y + h)

        glEnd()

    def _text(self, text, x, y, font, color=(235, 235, 235)):
        surface = font.render(str(text), True, color)

        data = pygame.image.tostring(surface, "RGBA", True)

        glColor4f(1.0, 1.0, 1.0, 1.0)
        glPixelStorei(GL_UNPACK_ALIGNMENT, 1)

        glRasterPos2f(x, y + surface.get_height())

        glDrawPixels(
            surface.get_width(),
            surface.get_height(),
            GL_RGBA,
            GL_UNSIGNED_BYTE,
            data
        )

    def _center_text(self, text, y, font, color=(235, 235, 235)):
        surface = font.render(str(text), True, color)

        self._text(
            text,
            (self.width - surface.get_width()) // 2,
            int(y),
            font,
            color
        )

    def _button(self, label, action, y, mouse_pos):
        w = 300
        h = 54
        x = (self.width - w) // 2
        y = int(y)

        hovered = (
            x <= mouse_pos[0] <= x + w
            and y <= mouse_pos[1] <= y + h
        )

        fill = (
            (0.38, 0.25, 0.13, 0.98)
            if hovered
            else (0.16, 0.17, 0.19, 0.96)
        )

        self._rect(x, y, w, h, fill)
        self._rect(x, y, w, 3, (0.72, 0.53, 0.29, 1.0))

        rendered = self.button_font.render(
            label,
            True,
            (245, 232, 207)
        )

        self._text(
            label,
            x + (w - rendered.get_width()) // 2,
            y + (h - rendered.get_height()) // 2,
            self.button_font,
            (245, 232, 207)
        )

        self.button_rects.append(
            (pygame.Rect(x, y, w, h), action)
        )

    def _begin_overlay(self):
        self._texture_was_enabled = bool(glIsEnabled(GL_TEXTURE_2D))
        self._depth_was_enabled = bool(glIsEnabled(GL_DEPTH_TEST))

        glDisable(GL_TEXTURE_2D)
        glDisable(GL_DEPTH_TEST)

        glViewport(0, 0, self.width, self.height)

        glMatrixMode(GL_PROJECTION)
        glPushMatrix()
        glLoadIdentity()

        glOrtho(
            0, self.width,
            self.height, 0,
            -1, 1
        )

        glMatrixMode(GL_MODELVIEW)
        glPushMatrix()
        glLoadIdentity()

        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

    def _end_overlay(self):
        glDisable(GL_BLEND)

        glMatrixMode(GL_MODELVIEW)
        glPopMatrix()

        glMatrixMode(GL_PROJECTION)
        glPopMatrix()

        glMatrixMode(GL_MODELVIEW)

        if self._texture_was_enabled:
            glEnable(GL_TEXTURE_2D)

        if self._depth_was_enabled:
            glEnable(GL_DEPTH_TEST)

    def _format_time(self, total_seconds):
        total_seconds = max(0, int(total_seconds))

        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        seconds = total_seconds % 60

        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"

    def _draw_stat_row(self, label, value, y, panel_x, panel_width):
        label_x = panel_x + 35

        value_surface = self.stat_font.render(
            str(value),
            True,
            (226, 190, 130)
        )

        value_x = (
            panel_x + panel_width - 35
            - value_surface.get_width()
        )

        self._text(
            label,
            label_x,
            y,
            self.stat_font,
            (220, 220, 215)
        )

        self._text(
            value,
            value_x,
            y,
            self.stat_font,
            (226, 190, 130)
        )

    def _draw_statistics(self, stats, mouse_pos):
        self._center_text(
            "DUNGEON COMPLETED",
            int(self.height * 0.12),
            self.title_font,
            (226, 190, 130)
        )

        self._center_text(
            "Your adventure has come to an end.",
            int(self.height * 0.12) + 62,
            self.subtitle_font,
            (190, 190, 185)
        )

        panel_width = min(560, self.width - 60)
        panel_height = 245

        panel_x = (self.width - panel_width) // 2
        panel_y = int(self.height * 0.32)

        self._rect(
            panel_x,
            panel_y,
            panel_width,
            panel_height,
            (0.10, 0.11, 0.12, 0.96)
        )

        self._rect(
            panel_x,
            panel_y,
            panel_width,
            3,
            (0.72, 0.53, 0.29, 1.0)
        )

        self._draw_stat_row(
            "TOTAL RETRIES",
            stats.get("retries", 0),
            panel_y + 30,
            panel_x,
            panel_width
        )

        self._draw_stat_row(
            "TOTAL DEATHS",
            stats.get("deaths", 0),
            panel_y + 82,
            panel_x,
            panel_width
        )

        self._draw_stat_row(
            "TOTAL COLLECTIONS",
            stats.get("collections", 0),
            panel_y + 134,
            panel_x,
            panel_width
        )

        self._draw_stat_row(
            "TOTAL PLAY TIME",
            self._format_time(stats.get("play_time", 0)),
            panel_y + 186,
            panel_x,
            panel_width
        )

        self._button(
            "BACK TO MAIN MENU",
            "MAIN_MENU",
            int(self.height * 0.82),
            mouse_pos
        )

    def draw(self, state, stats=None):
        self.button_rects = []

        self._begin_overlay()

        self._rect(
            0, 0,
            self.width,
            self.height,
            (0.025, 0.035, 0.045, 0.90)
        )

        mouse_pos = pygame.mouse.get_pos()

        if state == "MAIN_MENU":
            self._center_text(
                "MAZETRE",
                self.height * 0.20,
                self.title_font,
                (226, 190, 130)
            )

            self._center_text(
                "DARK DUNGEON PUZZLE ADVENTURE",
                self.height * 0.20 + 62,
                self.subtitle_font,
                (175, 180, 184)
            )

            self._button("PLAY", "PLAY", int(self.height * 0.46), mouse_pos)
            self._button("HOW TO PLAY", "HOW_TO_PLAY", int(self.height * 0.46) + 70, mouse_pos)
            self._button("EXIT", "EXIT", int(self.height * 0.46) + 140, mouse_pos)

        elif state == "HOW_TO_PLAY":
            self._center_text(
                "HOW TO PLAY",
                int(self.height * 0.17),
                self.title_font,
                (226, 190, 130)
            )

            instructions = [
                "WASD / ARROW KEYS : Move around the dungeon",
                "E                 : Interact with a treasure chest",
                "Mouse click       : Select picture-matching cards",
                "R                 : Rotate the maze and respawn",
                "ESC               : Return to the previous screen",
                "",
                "Find a key, unlock the exit, and avoid traps.",
                "Every treasure chest requires solving a puzzle."
            ]

            y = int(self.height * 0.34)

            for line in instructions:
                self._center_text(
                    line,
                    y,
                    self.small_font,
                    (220, 220, 215)
                )
                y += 31

            self._button(
                "BACK",
                "MAIN_MENU",
                int(self.height * 0.78),
                mouse_pos
            )

        elif state == "PAUSED":
            self._center_text(
                "PAUSED",
                int(self.height * 0.25),
                self.title_font,
                (226, 190, 130)
            )

            self._button("RESUME", "RESUME", int(self.height * 0.43), mouse_pos)
            self._button("RESTART", "RESTART", int(self.height * 0.43) + 70, mouse_pos)
            self._button("MAIN MENU", "MAIN_MENU", int(self.height * 0.43) + 140, mouse_pos)

        elif state == "GAME_OVER":
            self._center_text(
                "GAME OVER",
                int(self.height * 0.27),
                self.title_font,
                (210, 100, 85)
            )

            self._center_text(
                "You ran out of chances.",
                int(self.height * 0.27) + 65,
                self.subtitle_font,
                (215, 215, 210)
            )

            self._button("RETRY", "RETRY", int(self.height * 0.48), mouse_pos)
            self._button("MAIN MENU", "MAIN_MENU", int(self.height * 0.48) + 70, mouse_pos)

        elif state == "VICTORY":
            self._center_text(
                "VICTORY!",
                int(self.height * 0.27),
                self.title_font,
                (226, 190, 130)
            )

            self._center_text(
                "You escaped the dungeon.",
                int(self.height * 0.27) + 65,
                self.subtitle_font,
                (215, 215, 210)
            )

            self._button("PLAY AGAIN", "PLAY", int(self.height * 0.48), mouse_pos)
            self._button("MAIN MENU", "MAIN_MENU", int(self.height * 0.48) + 70, mouse_pos)

        elif state == "STATISTICS":
            self._draw_statistics(
                stats or {},
                mouse_pos
            )

        self._end_overlay()

    def handle_click(self, position, state):
        for rect, action in self.button_rects:
            if rect.collidepoint(position):
                return action

        return None
