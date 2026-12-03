
from pathlib import Path

from .texture import Texture


# Lokasi folder assets
ASSET_DIR = Path(__file__).resolve().parents[2] / "assets"


class AssetLoader:

    def __init__(self):

        self.textures = {}

    def load_texture(self, name, filepath):

        if name not in self.textures:

            path = ASSET_DIR / filepath

            if not path.exists():
                raise FileNotFoundError(
                    f"Asset tidak ditemukan: {path}"
                )

            self.textures[name] = Texture(str(path))

        return self.textures[name]

    def get_texture(self, name):

        return self.textures.get(name)

    def unload_all(self):

        for texture in self.textures.values():
            texture.delete()

        self.textures.clear()
