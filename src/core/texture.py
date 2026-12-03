
from OpenGL.GL import *
from PIL import Image


class Texture:

    def __init__(self, filepath):

        self.texture_id = glGenTextures(1)

        # Load image tanpa membalik orientasi
        image = Image.open(filepath).convert("RGBA")

        self.width, self.height = image.size

        # Ambil pixel data langsung dari Pillow
        image_data = image.tobytes()

        glBindTexture(GL_TEXTURE_2D, self.texture_id)

        # Texture filtering untuk pixel art
        glTexParameteri(
            GL_TEXTURE_2D,
            GL_TEXTURE_MIN_FILTER,
            GL_NEAREST
        )

        glTexParameteri(
            GL_TEXTURE_2D,
            GL_TEXTURE_MAG_FILTER,
            GL_NEAREST
        )

        # Texture wrapping
        glTexParameteri(
            GL_TEXTURE_2D,
            GL_TEXTURE_WRAP_S,
            GL_CLAMP
        )

        glTexParameteri(
            GL_TEXTURE_2D,
            GL_TEXTURE_WRAP_T,
            GL_CLAMP
        )

        # Upload texture ke GPU
        glTexImage2D(
            GL_TEXTURE_2D,
            0,
            GL_RGBA,
            self.width,
            self.height,
            0,
            GL_RGBA,
            GL_UNSIGNED_BYTE,
            image_data
        )

        glBindTexture(GL_TEXTURE_2D, 0)

        print(
            f"[TEXTURE] Loaded: {filepath} "
            f"({self.width}x{self.height})"
        )

    def bind(self):

        glBindTexture(
            GL_TEXTURE_2D,
            self.texture_id
        )

    def unbind(self):

        glBindTexture(
            GL_TEXTURE_2D,
            0
        )

    def delete(self):

        if self.texture_id:

            glDeleteTextures(
                [self.texture_id]
            )

            self.texture_id = 0
