
from OpenGL.GL import *


class Renderer:

    def __init__(self, width, height):

        self.width = width
        self.height = height

    def initialize(self):

        glViewport(
            0,
            0,
            self.width,
            self.height
        )

        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()

        glOrtho(
            0,
            self.width,
            self.height,
            0,
            -1,
            1
        )

        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()

        glEnable(GL_BLEND)

        glBlendFunc(
            GL_SRC_ALPHA,
            GL_ONE_MINUS_SRC_ALPHA
        )

    def clear(self):

        glClearColor(
            0.08,
            0.08,
            0.08,
            1.0
        )

        glClear(GL_COLOR_BUFFER_BIT)

        glLoadIdentity()

    def draw_rectangle(
        self,
        x,
        y,
        width,
        height,
        color
    ):

        glColor4f(*color)

        glBegin(GL_QUADS)

        glVertex2f(x, y)
        glVertex2f(x + width, y)
        glVertex2f(x + width, y + height)
        glVertex2f(x, y + height)

        glEnd()

    def draw_texture(
        self,
        texture,
        x,
        y,
        width,
        height,
        rotation=0
    ):

        glEnable(GL_TEXTURE_2D)

        texture.bind()

        glColor4f(1, 1, 1, 1)

        # Simpan transformasi sebelumnya
        glPushMatrix()

        # Pindahkan titik rotasi ke tengah tile
        glTranslatef(
            x + width / 2,
            y + height / 2,
            0
        )

        # Putar tekstur
        glRotatef(
            rotation,
            0,
            0,
            1
        )

        glBegin(GL_QUADS)

        glTexCoord2f(0, 0)
        glVertex2f(
            -width / 2,
            -height / 2
        )

        glTexCoord2f(1, 0)
        glVertex2f(
            width / 2,
            -height / 2
        )

        glTexCoord2f(1, 1)
        glVertex2f(
            width / 2,
            height / 2
        )

        glTexCoord2f(0, 1)
        glVertex2f(
            -width / 2,
            height / 2
        )

        glEnd()

        # Kembalikan transformasi
        glPopMatrix()

        texture.unbind()

        glDisable(GL_TEXTURE_2D)
    