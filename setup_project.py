
from pathlib import Path

# Folder utama proyek
ROOT = Path(__file__).parent

# Struktur folder MazeTre
folders = [
    "assets/environment",
    "assets/player",
    "assets/monsters",
    "assets/treasures",
    "assets/effects",
    "assets/ui",

    "src/core",
    "src/entities",
    "src/systems",
    "src/world",
    "src/ui",

    "documentation",
]

# File Python awal
files = [
    "src/main.py",
    "src/settings.py",

    "src/core/__init__.py",
    "src/core/game.py",
    "src/core/renderer.py",
    "src/core/texture.py",
    "src/core/asset_loader.py",

    "src/entities/__init__.py",
    "src/entities/player.py",
    "src/entities/monster.py",
    "src/entities/treasure.py",
    "src/entities/trap.py",

    "src/systems/__init__.py",
    "src/systems/collision.py",
    "src/systems/puzzle.py",
    "src/systems/rotation.py",
    "src/systems/respawn.py",
    "src/systems/level_manager.py",
    "src/systems/statistics.py",

    "src/world/__init__.py",
    "src/world/tilemap.py",
    "src/world/maze_generator.py",

    "src/ui/__init__.py",
    "src/ui/hud.py",
    "src/ui/menu.py",
    "src/ui/result_screen.py",

    "requirements.txt",
    "README.md",
]

# Buat folder
for folder in folders:
    (ROOT / folder).mkdir(parents=True, exist_ok=True)

# Buat file jika belum tersedia
for file in files:
    path = ROOT / file

    if not path.exists():
        path.touch()

print("=" * 40)
print("MAZETRE PROJECT SETUP")
print("=" * 40)

print(f"Folder dibuat : {len(folders)}")
print(f"File diperiksa: {len(files)}")
print("Struktur proyek berhasil disiapkan!")
