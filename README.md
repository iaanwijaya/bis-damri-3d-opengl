# Simulasi Interaktif Bis DAMRI 3D (PyOpenGL)

Proyek Tugas Akhir Semester (UAS) mata kuliah **Grafika Komputer** yang mengimplementasikan pemodelan objek 3D hierarkis, transformasi geometri, pencahayaan dasar, kamera orbit perspektif, serta animasi interaktif secara *real-time* menggunakan **Python** dan **PyOpenGL**.

---

## Gambaran Proyek

Program ini menampilkan objek utama **Bis DAMRI 3D** beserta lingkungan jalan raya yang dinamis pada laju **60 FPS**. Seluruh bentuk geometri 3D dibangun secara manual menggunakan fungsi primitif dasar OpenGL (`GL_QUADS`, `GL_QUAD_STRIP`, `GL_TRIANGLE_FAN`, dan `GL_LINES`) tanpa bergantung pada pustaka eksternal seperti GLUT.

### Fitur Utama
* **Pemodelan Hierarkis Bis DAMRI (10 Komponen):** Meliputi rangka bawah (*chassis*), bodi utama ber-*livery* biru-putih-kuning, deretan jendela & papan trayek LED, pintu penumpang berengsel yang dapat dibuka-tutup halus, unit AC atap, bumper & lampu (utama, sein, rem), kaca spion, 4 roda berpalang yang berputar, pemetaan tekstur transparan tulisan **"DAMRI"**, serta knalpot (peredam, pipa, & ujung pipa) lengkap dengan efek asap.
* **Efek Suspensi Bodi (*Parent-Child Hierarchy*):** Saat bis melaju, bagian bodi atas berayun naik-turun secara sinusoidal mengikuti kontur jalan, sementara keempat roda dan as roda tetap menapak presisi di permukaan aspal ($Y = 0.0$).
* **Asap Knalpot (Sistem Partikel):** Dari ujung pipa knalpot belakang kiri keluar partikel asap berupa bola transparan yang bergerak naik, membesar, memudar dari abu gelap ke abu muda, lalu menghilang. Asap keluar lebih padat saat bis melaju dan terseret ke belakang bis; saat mesin dimatikan (`E`) asap berhenti keluar.
* **Lingkungan 3D Dinamis & Efek Parallax:** Jalan aspal tak berujung (*infinite wrap-around*), marka jalan bergerak, trotoar, hamparan rumput, deretan lampu jalan, halte bus DAMRI, pepohonan, matahari ber-halo, serta gugus awan 3D yang bergerak dengan efek kedalaman (*parallax*).
* **Kontrol Kamera & Objek Independen:** Mendukung rotasi kamera orbit $360^\circ$, *zoom in/out*, serta rotasi objek bis secara mandiri pada sumbu horizontal dan vertikal.

---

## Struktur Folder Proyek

```text
damri_3d/
├── main.py           # Titik masuk utama (window, kamera, pencahayaan, input, & loop 60 FPS)
├── bus.py            # Perakitan 10 komponen objek utama Bis DAMRI, sistem partikel asap knalpot, & hierarki suspensi
├── environment.py    # Pembentuk latar jalan raya, halte, lampu jalan, pohon, matahari, & awan
├── primitives.py     # Fungsi primitif manual (kubus, silinder, bola, sumbu XYZ, & tekstur teks)
└── README.md         # Dokumentasi proyek dan panduan penggunaan
```

---

## Persyaratan & Instalasi (Set Up)

1. **Prasyarat Sistem:**
   * **Python 3.10** atau lebih baru.
   * Kartu grafis/driver yang mendukung OpenGL standar.

2. **Buka Folder Proyek di Terminal / VS Code:**
   Pastikan posisi direktori terminal sudah berada di dalam folder `damri_3d/`.

3. *(Opsional)* **Buat & Aktifkan Virtual Environment:**
   ```bash
   python -m venv .venv
   # Windows (PowerShell):
   .venv\Scripts\Activate.ps1
   # Linux / macOS:
   source .venv/bin/activate
   ```

4. **Install Pustaka yang Dibutuhkan:**
   ```bash
   python -m pip install pygame-ce PyOpenGL
   ```

---

## Cara Menjalankan Program

Jalankan berkas utama `main.py` melalui terminal:

```bash
python main.py
```

*(Catatan: Pastikan yang dijalankan adalah `main.py`, bukan file modul komponen seperti `bus.py` atau `primitives.py`).*

---

## Daftar Kontrol Keyboard

| Tombol | Fungsi Interaksi |
| :--- | :--- |
| **Panah Kiri / Kanan** (`←` / `→`) | Memutar kamera orbit secara horizontal $360^\circ$ mengelilingi adegan |
| **Panah Atas / Bawah** (`↑` / `↓`) | Mengatur sudut elevasi kamera secara vertikal ($5^\circ$ – $85^\circ$) |
| **`W` / `S`** | Memiringkan rotasi objek bis ke atas / bawah |
| **`A` / `D`** | Memutar orientasi objek bis ke kiri / kanan secara independen |
| **`+` / `-`** | Memperdekat (*zoom in*) atau memperjauh (*zoom out*) jarak kamera |
| **`SPACE`** | Menjalankan / menghentikan animasi bis melaju **maju** |
| **`B`** | Menjalankan / menghentikan animasi bis bergerak **mundur** |
| **`O`** | Membuka / menutup pintu penumpang sisi kanan secara halus ($0^\circ \leftrightarrow 75^\circ$) |
| **`E`** | Menyalakan / mematikan mesin (asap knalpot keluar / berhenti) |
| **`R`** | Mereset posisi kamera dan orientasi objek bis ke pengaturan awal |
| **`G`** | Menampilkan / menyembunyikan garis sumbu koordinat bantu XYZ |
| **`ESC`** | Keluar dari aplikasi |

---

## Tim Penyusun

**Program Studi S1 Teknik Informatika — Fakultas Ilmu Komputer, Universitas Sriwijaya (2026)**
* **Jeremia Edward Rado Manihuruk** (`09021182429037`)
* **Dirga Putra Wardana** (`09021382429130`)
* **Andrean Daud Marojahan Siregar** (`09021282429103`)
* **M. Ian Wijaya** (`09021382429135`)