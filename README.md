# MazeTre

MazeTre adalah game labirin 2D bergaya dungeon yang dibuat dengan Python,
Pygame, dan OpenGL. Jelajahi labirin, hindari jebakan, kumpulkan harta dan
kunci, lalu cari pintu keluar untuk melanjutkan ke level berikutnya.

## Gameplay

- Game memiliki tiga level labirin.
- Ambil harta dengan mendekati peti lalu menekan **E**. Setiap peti memulai
  puzzle mencocokkan pasangan kartu.
- Cocokkan semua pasangan kartu untuk menyelesaikan puzzle. Puzzle memiliki
  tiga kesempatan; jika habis, pemain kehilangan satu nyawa.
- Kumpulkan kunci untuk membuka jalan keluar ke level berikutnya.
- Hindari jebakan paku yang aktif dan nonaktif secara berkala, peti jebakan,
  serta monster yang berpatroli.
- Saat kehilangan nyawa dan masih punya kesempatan, labirin berputar 90°
  searah jarum jam lalu pemain di-respawn.
- Pemain memiliki tiga nyawa. Jika habis, level saat ini diulang; dari level
  2 atau 3, pemain kembali ke level sebelumnya.
- Selesaikan ketiga level untuk menang.

## Kontrol

| Tombol | Aksi |
| --- | --- |
| `W`, `A`, `S`, `D` atau tombol panah | Bergerak |
| `E` | Membuka peti saat berada di dekatnya |
| Klik kiri | Memilih kartu saat puzzle aktif |
| Klik ikon jeda | Membuka menu jeda |
| `Esc` | Menjeda permainan atau melanjutkan dari menu jeda |

Dari menu utama, tekan `Esc` untuk keluar. Saat berada di layar instruksi,
tekan `Esc` untuk kembali ke menu utama.

## Persyaratan

- Windows
- Python 3
- Git
- GPU/driver yang mendukung OpenGL

Dependensi Python tercantum di [`requirements.txt`](requirements.txt):
Pygame, PyOpenGL, PyOpenGL_accelerate, dan Pillow.

## Clone atau pull project

Untuk mengunduh project pertama kali:

```powershell
git clone https://github.com/its-goxic21/MazeTre.git
cd MazeTre
```

Jika project sudah pernah di-clone, masuk ke folder project lalu ambil
pembaruan terbaru:

```powershell
cd MazeTre
git pull
```

## Instalasi library

Dari folder utama project, buat dan aktifkan virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Lalu instal semua library yang diperlukan:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Jika PowerShell menolak menjalankan `Activate.ps1`, kamu bisa melewati
aktivasi dan memakai Python dari virtual environment secara langsung:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Menjalankan game

Jalankan perintah berikut dari folder utama project setelah virtual
environment diaktifkan:

```powershell
python .\src\main.py
```

Jika terminal sudah berada di folder `src`, jalankan:

```powershell
python .\main.py
```

Pastikan perintah dijalankan dari folder yang benar dan seluruh instalasi
dependensi selesai sebelum memulai game.