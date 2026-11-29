# GestureInput — Fase 0 (Proof of Concept)

Pipeline Python murni: webcam → MediaPipe HandLandmarker → klasifikasi heuristik → state machine → One Euro Filter → injeksi mouse Windows.
Tujuan Fase 0: **validasi latensi, kehalusan kursor, dan kelayakan** di satu laptop target — bukan fitur lengkap.

## Cara kerja: "mode kursor" (seperti touchpad)

Di luar mode kursor, semua gestur **diabaikan** (tangan bebas melintas di depan kamera). Satu gestur membuka mode, lalu semua fitur touchpad bekerja di dalamnya.

| Gestur | Aksi |
|---|---|
| **Telapak terbuka, ditahan 0,5 dtk** | **Masuk mode kursor** |
| Telapak terbuka (di dalam mode) | Kursor bergerak (titik acuan: pusat telapak) |
| Pinch ibu jari + telunjuk | Tombol kiri ditekan saat pinch, dilepas saat pinch dilepas = **klik** |
| Pinch dua kali cepat | **Double-click** (digabung oleh OS) |
| Pinch ditahan > 0,35 dtk, gerakkan tangan | **Drag** (lepas pinch = lepas tombol) |
| Pinch ibu jari + **jari tengah** | **Klik kanan** (sekali per pinch) |
| Dua jari (telunjuk + tengah), naik/turun | Scroll (rate control) |
| **Kepalan, ditahan 0,5 dtk** (atau tangan hilang > 1 dtk) | **Keluar mode kursor** |
| **Shaka** (ibu jari + kelingking), tahan 2 dtk | **Freeze / unfreeze** (selalu aktif, juga di luar mode) |

Ditunda: zoom dua tangan (Fase 2), overlay final, guard input fisik (FR-12), kalibrasi.

Pose yang tidak dikenali di dalam mode hanya ditahan (tidak keluar mode, tidak ada output). Tombol mouse yang sedang tertekan **selalu dilepas** bila pinch hilang, tangan hilang > 0,2 dtk, freeze, keluar mode, atau program ditutup.

## Menjalankan (Windows, Python 3.10–3.12)

```bat
python -m venv .venv && .venv\Scripts\activate
pip install -r requirements.txt
python scripts\download_model.py        :: sekali saja; setelah itu offline
python -m gesture_core --dry-run        :: UJI PERTAMA: preview saja, mouse asli tidak disentuh
python -m gesture_core                  :: kontrol mouse sungguhan
python -m gesture_core --no-preview     :: ukur latensi tanpa beban jendela preview
python -m pytest tests                  :: atau: python -m unittest discover -s tests -t .
```

**Pengaman:** `Ctrl+Alt+F` = freeze/unfreeze, `Ctrl+Alt+Q` = keluar, `q`/`ESC` di jendela preview, `Ctrl+C` di terminal.
Gunakan `--dry-run` dulu sampai label di preview stabil.

## Build tanpa install apa pun (GitHub Actions)

Workflow `.github/workflows/build-windows.yml` menjalankan tes, membangun `GestureInput.exe` (PyInstaller, **model sudah terbundel**), lalu menjalankan `--selfcheck` pada exe hasil build.

```bash
git init && git add . && git commit -m "GestureInput Fase 0"
git branch -M main
git remote add origin https://github.com/<user>/<repo>.git
git push -u origin main
```

1. Buka tab **Actions** → run **Build Windows** (±5–10 menit).
2. Unduh artifact **GestureInput-windows-x64**, ekstrak, klik dua kali `GestureInput-DryRun.bat`.
3. Rilis permanen: `git tag v0.1.0 && git push origin v0.1.0` → zip otomatis muncul di halaman **Releases**.

Build manual: Actions → Build Windows → *Run workflow*. Artifact `requirements-lock` berisi versi persis dependensi yang dipakai (untuk di-pin nanti).
Repo privat memakai kuota menit Actions (runner Windows dihitung lebih mahal); repo publik gratis.

## Jalankan dari kode sumber, semua dalam satu folder (tanpa .exe)

Cocok bila Smart App Control memblokir exe/DLL hasil bundle. Butuh Python 3.10–3.12 yang sudah terpasang.

1. Ekstrak proyek ke satu folder (mis. `D:\GestureInput`). Bila dari zip unduhan: klik kanan zip → Properties → **Unblock** sebelum ekstrak.
2. Klik dua kali **`setup.bat`** (sekali saja): membuat `.venv`, memasang library, mengunduh model, lalu menjalankan cek instalasi.
3. Sehari-hari: **`jalankan-dryrun.bat`** (uji, mouse tidak disentuh) atau **`jalankan.bat`** (mouse sungguhan). `cek-instalasi.bat` untuk diagnosis.

Isi folder yang dibuat setup: `.venv` (library; kira-kira beberapa ratus MB), `models` (model tangan), `.cache` (cache pip/matplotlib/pyc).
**Menghapus folder = menghapus semuanya.** Di luar folder hanya Python itu sendiri dan file sementara Windows (TEMP).
Update kode: timpa file proyek lalu klik `setup.bat` lagi (cepat; hanya menambah yang kurang).

## Urutan validasi (sesuai PRD §13)

1. `--dry-run`: lihat skeleton; pastikan label `open_palm / pinch / pinch_middle / two_finger / fist / shaka` benar. Perhatikan baris `ext i/m/r/p`, `pinch=` dan `pinchM=` — itu angka yang perlu di-tuning.
2. Mode kursor: apakah masuk/keluar terasa wajar? Atur `engage_hold_s`, `exit_hold_s`, `mode_lost_s`.
3. Pinch: apakah klik/drag meleset? Atur `pinch_on/pinch_off`, `drag_hold_s`, `post_click_lock_s`. Klik kanan salah baca? Atur `pinch_middle_min_ratio`.
4. Kehalusan kursor: atur `one_euro_min_cutoff` (naik = lebih responsif, lebih jitter) dan `one_euro_beta` (naik = lag cepat berkurang).
5. Scroll dua jari: atur `scroll_deadzone`, `scroll_gain`, `scroll_invert`.
6. Baca log latensi p50/p95/p99 setiap 100 frame.

Override konfigurasi: buat JSON berisi kunci dari `gesture_core/config.py`, lalu `--config profil.json`.

## Keputusan desain yang menyimpang / memperjelas PRD

1. **Freeze = gestur shaka**, bukan "telapak tertutup": telapak tertutup ≈ kepalan, dan keluar-mode/drag (≤ 0,5 dtk) selalu terpicu lebih dulu dari freeze (2 dtk).
2. **Mode kursor**: gestur hanya bekerja setelah telapak terbuka ditahan; kepalan ditahan keluar dari mode. Menghindari false trigger saat tangan hanya melintas (PRD §12).
3. **Drag = pinch ditahan**, bukan kepalan (PRD FR-05): tombol kiri turun saat pinch dan naik saat dilepas, sehingga klik, double-click, dan drag memakai satu gestur seperti touchpad. Kepalan dipakai untuk keluar mode.
4. **Klik kanan = pinch ibu jari + jari tengah** (tambahan; PRD belum memilikinya).
5. **Titik kursor = pusat telapak**, bukan pergelangan: lebih stabil saat pinch. Kursor ditahan begitu pinch mulai terbentuk, supaya klik tidak menggeser target; kursor baru mengikuti tangan bila pinch ditahan (drag).
6. **One Euro Filter diterapkan di piksel layar**, bukan koordinat ternormalisasi. `beta=0.02` dari PRD hanya bermakna pada satuan piksel/detik.
7. **Double-click dihasilkan OS** dari dua pinch cepat; kursor dikunci 0,4 dtk setelah klik (bukan drag) agar tidak melampaui toleransi ~4 px Windows.
8. **Scroll = rate control**: kecepatan sebanding offset vertikal dari titik awal pose (tangan naik = scroll naik, tahan = terus scroll, kembali ke tengah = berhenti). Perlu divalidasi dalam uji pengguna.
9. **Output mouse via ctypes murni** (`SetCursorPos`, `mouse_event`); `pynput` hanya untuk hotkey global. `SetProcessDPIAware()` dipanggil agar koordinat tidak meleset di layar DPI tinggi. Backend melepas tombol yang masih tertekan saat ditutup.
10. `two_finger` dibaca sebagai pose + gerak oleh state machine; classifier ML belum diperlukan di Fase 0. `num_hands=1`.
11. Pipeline memiliki 3 thread dengan buffer tunggal; control loop berjalan di thread utama (bersama preview OpenCV).

## Batasan pengukuran latensi (penting)

Metrik `frame_total` dan `pinch->click` dihitung dari saat `cap.read()` kembali. **Latensi sensor kamera + driver USB (sering 30–80 ms) dan latensi tampilan layar tidak terukur.** Untuk target p95 < 120 ms yang sebenarnya, ukur end-to-end dengan kamera eksternal (mis. video 240 fps dari ponsel yang merekam tangan dan layar sekaligus). `pinch->click` kini dihitung sampai tombol turun, dan sudah memasukkan penundaan konfirmasi `pinch_confirm_frames`.

## Status verifikasi

- Teruji otomatis (58 tes, tanpa kamera): One Euro Filter, classifier (landmark sintetis), state machine (mode kursor, klik, drag, klik kanan, scroll, freeze, pelepasan tombol), pemetaan kursor, pipeline end-to-end dengan backend dry-run.
- **Belum teruji pada perangkat nyata:** capture kamera, callback MediaPipe `LIVE_STREAM`, injeksi mouse Windows (termasuk tombol turun/naik dan klik kanan), hotkey. Semua ambang batas klasifikasi (`ext_ratio`, `pinch_on`, `pinch_middle_min_ratio`, dst.) adalah tebakan awal dan perlu di-tuning dengan tangan nyata.
