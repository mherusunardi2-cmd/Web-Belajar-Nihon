# 🇯🇵 Nihongo Master: 0 to N3

Nihongo Master adalah platform pembelajaran bahasa Jepang interaktif berbasis web. Proyek ini dibangun dengan pendekatan *zero-budget* (tanpa server dan *database* berbayar), memanfaatkan ekosistem statis dan *Local Storage* pada browser pengguna.

Aplikasi ini mencakup materi dari level dasar (Hiragana & Katakana) hingga menengah (JLPT N5 - N3), lengkap dengan sistem kuis dan gamifikasi (XP & Leveling).

🔗 **[Coba Mainkan Kuisnya di Sini] (GANTI_DENGAN_LINK_GITHUB_PAGES_KAMU)**

## 🚀 Fitur Utama
- **Materi Lengkap**: Koleksi Kana, Kanji (N5-N3), dan Kotoba (Kosakata).
- **Gamifikasi Offline**: Sistem XP, *Streak*, dan Profil Leveling yang disimpan aman di memori browser pengguna (`localStorage`).
- **Kuis Interaktif**: *Timer* tekanan waktu, deteksi jawaban cerdas sesuai tipe soal, dan filter kategori materi kuis.
- **Auto-Generator**: Menggunakan Python untuk merakit file HTML secara otomatis berdasarkan *database* JSON, membuat pengelolaan ribuan kosakata menjadi sangat mudah.

## 🛠️ Tech Stack
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Generator**: Python 3
- **Deployment**: GitHub Pages

## 📖 Cara Menjalankan & Menambah Materi
Proyek ini tidak mengetik data langsung ke dalam file HTML. Semua data disimpan di dalam file JSON agar mudah dikelola.

1. Buka file `data_kana.json`, `data_kanji.json`, atau `data_kotoba.json`.
2. Tambahkan kosakata baru dengan format JSON yang sudah ada.
3. Buka terminal dan jalankan *script* pembuat web otomatis:
   ```bash
   python generate.py
