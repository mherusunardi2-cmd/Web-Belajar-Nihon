import json

# 1. Baca data materi
with open('data_kana.json', 'r', encoding='utf-8') as f: data_kana = json.load(f)
with open('data_kanji.json', 'r', encoding='utf-8') as f: data_kanji = json.load(f)
with open('data_kotoba.json', 'r', encoding='utf-8') as f: data_kotoba = json.load(f)

# Memisahkan data dengan rapi agar JS tahu kategori masing-masing
js_data_string = json.dumps({
    "hiragana": data_kana['hiragana'],
    "katakana": data_kana['katakana'],
    "kanji": data_kanji,
    "kotoba": data_kotoba
})

# 2. Setup HTML & Logika
html_content = f"""<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Nihongo Master: 0 to N3</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>

    <!-- POP-UP INPUT NAMA -->
    <div id="welcome-modal" class="modal-overlay hidden">
        <div class="modal-box">
            <h2>Hajimemashite!</h2>
            <p>Selamat datang di Nihongo Master. Siapa namamu?</p>
            <input type="text" id="name-input" placeholder="Ketik namamu..." autocomplete="off" onkeypress="handleEnter(event)">
            <button class="btn-primary" onclick="saveName()">Mulai Belajar</button>
        </div>
    </div>

    <!-- Navigasi Utama (Tombol kuis sekarang memanggil layar persiapan) -->
    <nav>
        <button class="nav-btn active" onclick="switchPage('materi-kana', this)">あ Kana</button>
        <button class="nav-btn" onclick="switchPage('materi-kanji', this)">漢 Kanji</button>
        <button class="nav-btn" onclick="switchPage('materi-kotoba', this)">詞 Kotoba</button>
        <button class="nav-btn" onclick="switchPage('kuis-page', this); showQuizPrep();">🎮 Kuis</button>
        <button class="nav-btn" onclick="switchPage('rapor-page', this); generateRapor();" style="border-color:#2a9d8f; color:#2a9d8f;">📊 Rapor & Evaluasi</button>
    </nav>

    <div class="main-container">
        
        <!-- Papan Status Player -->
        <div class="stats-bar">
            <div style="text-align: center;"><span style="font-size: 0.95rem; color:#666; font-weight:bold;">Pelajar</span><br><span id="display-name" class="stat-val" style="color:var(--secondary);">Guest</span></div>
            <div style="text-align: center;"><span style="font-size: 0.95rem; color:#666; font-weight:bold;">Total XP</span><br><span id="xp-val" class="stat-val">0</span></div>
            <div style="text-align: center;"><span style="font-size: 0.95rem; color:#666; font-weight:bold;">Streak</span><br><span id="streak-val" class="stat-val">0</span></div>
        </div>

        <!-- HALAMAN KANA -->
        <div id="materi-kana" class="page active">
            <header><h1>Hiragana & Katakana</h1></header>
            <div class="grid-container">
"""

for item in data_kana['hiragana']:
    html_content += f"""<div class="kartu"><span class="badge">Hiragana</span><div class="huruf">{item['huruf']}</div><div class="detail">{item['romaji']}</div></div>"""
for item in data_kana['katakana']:
    html_content += f"""<div class="kartu"><span class="badge" style="background:#1d3557;">Katakana</span><div class="huruf">{item['huruf']}</div><div class="detail">{item['romaji']}</div></div>"""

html_content += """</div></div><!-- HALAMAN KANJI -->
        <div id="materi-kanji" class="page">
            <header><h1>Koleksi Kanji (N5 - N3)</h1></header>
            <div class="grid-container">
"""

for item in data_kanji:
    warna_badge = "#2a9d8f" if item['level'] == "N5" else ("#e63946" if item['level'] == "N4" else "#f4a261")
    html_content += f"""<div class="kartu"><span class="badge" style="background:{warna_badge};">{item['level']}</span><div class="huruf">{item['kanji']}</div><div class="detail">Onyomi: {item['onyomi']}</div><div class="detail">Kunyomi: {item['kunyomi']}</div><div class="detail" style="color:var(--primary); font-weight:bold; margin-top:5px;">{item['arti']}</div></div>"""

html_content += """</div></div><!-- HALAMAN KOTOBA -->
        <div id="materi-kotoba" class="page">
            <header><h1>Kosakata (Kotoba)</h1></header>
            <div class="grid-container">
"""

for item in data_kotoba:
    warna_badge = "#2a9d8f" if item['level'] == "N5" else ("#e63946" if item['level'] == "N4" else "#f4a261")
    html_content += f"""<div class="kartu"><span class="badge" style="background:{warna_badge};">{item['level']}</span><div class="huruf" style="font-size:1.8rem; margin-top:10px;">{item['kotoba']}</div><div class="detail" style="color:var(--primary); font-weight:bold; margin-top:10px;">{item['arti']}</div></div>"""

html_content += f"""</div></div><!-- HALAMAN KUIS -->
        <div id="kuis-page" class="page">
            <header><h1>Uji Kemampuanmu</h1></header>
            
            <div class="quiz-box">
                <!-- LAYAR PERSIAPAN (Muncul menutupi kuis sebelum dimulai) -->
                <div id="quiz-prep-screen" class="quiz-prep-overlay">
                    <h2 style="font-size: 2.2rem; color: var(--secondary); margin-bottom: 15px;">Siap Menguji Ingatan?</h2>
                    <p style="color: #555; margin-bottom: 30px; font-size: 1.1rem;">Fokus! Kamu hanya punya waktu <strong>10 detik</strong> per soal.</p>
                    <button class="btn-primary" style="width: auto; padding: 15px 40px; font-size: 1.3rem;" onclick="startQuizNow()">🚀 Mulai Kuis!</button>
                </div>

                <!-- KONTROL KUIS: Pilihan Kategori & Timer -->
                <div class="quiz-header">
                    <select id="quiz-category" class="quiz-select" onchange="setKategori(false)">
                        <option value="all">🎲 Mode Campuran (Semua)</option>
                        <option value="hiragana">あ Mode Hiragana</option>
                        <option value="katakana">ア Mode Katakana</option>
                        <option value="kanji">漢 Mode Kanji</option>
                        <option value="kotoba">詞 Mode Kotoba</option>
                    </select>
                    <div class="timer-box">⏳ <span id="timer-val">10</span>s</div>
                </div>

                <div id="question-area" class="quiz-question">あ</div>
                <div class="options-grid">
                    <button class="option-btn" onclick="answerSelected(this)"></button>
                    <button class="option-btn" onclick="answerSelected(this)"></button>
                    <button class="option-btn" onclick="answerSelected(this)"></button>
                    <button class="option-btn" onclick="answerSelected(this)"></button>
                </div>
                <div id="feedback-area" class="feedback"></div>
            </div>
        </div>

        <!-- HALAMAN RAPOR & EVALUASI -->
        <div id="rapor-page" class="page">
            <header><h1>Hasil Evaluasi Personal</h1></header>
            <div class="rapor-card">
                <div id="rapor-nama-user" class="rapor-nama">Memuat nama...</div>
                <div style="font-size: 1.2rem; color: #555;">Berdasarkan total perolehan <strong style="color:var(--primary);"><span id="rapor-xp">0</span> XP</strong>, kamu saat ini berada di:</div>
                <div id="rapor-badge" class="level-badge">Level ...</div>
                <div class="rapor-rekomendasi">
                    <strong>💡 Rekomendasi Belajar:</strong><br>
                    <span id="rapor-saran">Memuat rekomendasi...</span>
                </div>
                
                <!-- TOMBOL RESET NAMA -->
                <button class="btn-reset" onclick="resetProfile()">🔄 Ganti Pengguna (Reset Nama)</button>
            </div>
        </div>

    </div>

    <!-- LOGIKA JAVASCRIPT MUTAKHIR -->
    <script>
        const db = {js_data_string};
        
        // Memetakan data
        const bankSoal = {{
            hiragana: db.hiragana.map(i => ({{ soal: i.huruf, jawaban: i.romaji, tipe: 'hiragana' }})),
            katakana: db.katakana.map(i => ({{ soal: i.huruf, jawaban: i.romaji, tipe: 'katakana' }})),
            kanji: db.kanji.map(i => ({{ soal: i.kanji, jawaban: i.arti, tipe: 'kanji' }})),
            kotoba: db.kotoba.map(i => ({{ soal: i.kotoba, jawaban: i.arti, tipe: 'kotoba' }}))
        }};

        let activeBank = [];
        let currentXP = parseInt(localStorage.getItem('nihongo_xp')) || 0;
        let currentStreak = 0;
        let correctAnswer = "";
        let userName = localStorage.getItem('nihongo_name') || "";
        
        // Variabel Timer & Kuis
        let timerInterval;
        let timeLeft = 10;
        let isQuizActive = false;

        window.onload = function() {{
            document.getElementById('xp-val').innerText = currentXP;
            if (userName === "") {{
                document.getElementById('welcome-modal').classList.remove('hidden');
                document.getElementById('name-input').focus();
            }} else {{
                document.getElementById('display-name').innerText = userName;
            }}
        }}

        // --- FITUR PROFIL ---
        function handleEnter(event) {{ if (event.key === "Enter") saveName(); }}

        function saveName() {{
            const input = document.getElementById('name-input').value.trim();
            if (input !== "") {{
                userName = input;
                localStorage.setItem('nihongo_name', userName);
                document.getElementById('display-name').innerText = userName;
                document.getElementById('welcome-modal').classList.add('hidden');
            }} else {{ alert("Namanya diisi dulu ya!"); }}
        }}

        // FUNGSI BARU: Reset Nama Pengguna
        function resetProfile() {{
            if(confirm("Yakin ingin mengganti nama profil? (Catatan: XP belajarmu tidak akan dihapus).")) {{
                localStorage.removeItem('nihongo_name');
                userName = "";
                document.getElementById('name-input').value = "";
                document.getElementById('display-name').innerText = "Guest";
                document.getElementById('welcome-modal').classList.remove('hidden');
                document.getElementById('name-input').focus();
            }}
        }}

        // --- NAVIGASI ---
        function switchPage(pageId, btn) {{
            document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
            document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));
            document.getElementById(pageId).classList.add('active');
            btn.classList.add('active');
            
            // Matikan timer otomatis saat pindah tab (kalau lagi kuis)
            if(pageId !== 'kuis-page') {{
                clearInterval(timerInterval);
                isQuizActive = false;
            }}
        }}

        // --- FITUR KUIS & TIMER ---
        
        // FUNGSI BARU: Memunculkan layar persiapan
        function showQuizPrep() {{
            clearInterval(timerInterval);
            isQuizActive = false;
            document.getElementById('quiz-prep-screen').classList.remove('hidden');
        }}

        // FUNGSI BARU: Mulai kuis setelah tombol di-klik
        function startQuizNow() {{
            document.getElementById('quiz-prep-screen').classList.add('hidden');
            setKategori(true); // set kategori dan mulai kuis
        }}

        function setKategori(forceStart = false) {{
            const kategori = document.getElementById('quiz-category').value;
            if (kategori === 'all') {{
                activeBank = [...bankSoal.hiragana, ...bankSoal.katakana, ...bankSoal.kanji, ...bankSoal.kotoba];
            }} else {{
                activeBank = [...bankSoal[kategori]];
            }}
            
            // Jika dipanggil dari tombol ganti kategori saat kuis berjalan ATAU tombol Mulai
            if(forceStart || isQuizActive) {{
                initQuiz();
            }}
        }}

        function startTimer() {{
            clearInterval(timerInterval);
            timeLeft = 10;
            document.getElementById('timer-val').innerText = timeLeft;
            isQuizActive = true;
            
            timerInterval = setInterval(() => {{
                timeLeft--;
                document.getElementById('timer-val').innerText = timeLeft;
                
                if (timeLeft <= 0) {{
                    clearInterval(timerInterval);
                    isQuizActive = false;
                    waktuHabis();
                }}
            }}, 1000);
        }}

        function waktuHabis() {{
            const tombols = document.querySelectorAll('.option-btn');
            tombols.forEach(t => t.disabled = true);
            
            document.getElementById('feedback-area').innerHTML = `<span style='color:#e63946;'>Waktu Habis! Jawaban: ${{correctAnswer}}</span>`;
            currentStreak = 0;
            document.getElementById('streak-val').innerText = currentStreak;
            
            setTimeout(initQuiz, 2000);
        }}

        function initQuiz() {{
            document.getElementById('feedback-area').innerText = "";
            
            const soalBenar = activeBank[Math.floor(Math.random() * activeBank.length)];
            correctAnswer = soalBenar.jawaban;
            const tipeSoal = soalBenar.tipe;
            
            const questionElement = document.getElementById('question-area');
            questionElement.innerText = soalBenar.soal;
            questionElement.style.fontSize = soalBenar.soal.length > 2 ? '2.5rem' : '5rem';
            
            let poolPilihan = bankSoal[tipeSoal]; 
            let pilihanJawaban = [correctAnswer];
            
            while(pilihanJawaban.length < 4) {{
                const pengacak = poolPilihan[Math.floor(Math.random() * poolPilihan.length)].jawaban;
                if(!pilihanJawaban.includes(pengacak)) pilihanJawaban.push(pengacak);
            }}
            
            pilihanJawaban.sort(() => Math.random() - 0.5);
            
            const tombols = document.querySelectorAll('.option-btn');
            tombols.forEach((tombol, i) => {{
                tombol.innerText = pilihanJawaban[i];
                tombol.disabled = false;
                tombol.style.backgroundColor = "#f8f9fa";
            }});
            
            startTimer();
        }}

        function answerSelected(button) {{
            if (!isQuizActive) return;
            
            clearInterval(timerInterval); 
            isQuizActive = false;
            
            const tombols = document.querySelectorAll('.option-btn');
            tombols.forEach(t => t.disabled = true); 
            
            if(button.innerText === correctAnswer) {{
                const bonusXP = timeLeft >= 5 ? 5 : 0; 
                const totalDapat = 10 + bonusXP;
                
                document.getElementById('feedback-area').innerHTML = `<span style='color:#2a9d8f;'>Benar! +${{totalDapat}} XP</span>`;
                button.style.backgroundColor = "#d4edda";
                currentXP += totalDapat;
                currentStreak += 1;
                localStorage.setItem('nihongo_xp', currentXP); 
            }} else {{
                document.getElementById('feedback-area').innerHTML = `<span style='color:#e63946;'>Salah! Jawaban: ${{correctAnswer}}</span>`;
                button.style.backgroundColor = "#f8d7da";
                currentStreak = 0;
            }}
            
            document.getElementById('xp-val').innerText = currentXP;
            document.getElementById('streak-val').innerText = currentStreak;
            
            setTimeout(initQuiz, 1500);
        }}

        // --- RAPOR ---
        function generateRapor() {{
            document.getElementById('rapor-nama-user').innerText = userName === "" ? "Pelajar Tanpa Nama" : userName;
            document.getElementById('rapor-xp').innerText = currentXP;
            let levelText = "", saranText = "", badgeColor = "";

            if (currentXP < 150) {{ levelText = "🏆 Pemula"; badgeColor = "#1d3557"; saranText = "Fokus hafalan Hiragana & Katakana."; }}
            else if (currentXP >= 150 && currentXP < 600) {{ levelText = "🥉 JLPT N5"; badgeColor = "#2a9d8f"; saranText = "Saatnya perbanyak Kosakata dasar dan Kanji N5."; }}
            else if (currentXP >= 600 && currentXP < 1500) {{ levelText = "🥈 JLPT N4"; badgeColor = "#e63946"; saranText = "Mulai belajar tata bahasa kalimat panjang & Kanji N4."; }}
            else {{ levelText = "🥇 JLPT N3"; badgeColor = "#f4a261"; saranText = "Luar Biasa! Kemampuan mandiri yang solid. Terus pertahankan."; }}

            const badge = document.getElementById('rapor-badge');
            badge.innerText = levelText; badge.style.backgroundColor = badgeColor;
            document.getElementById('rapor-saran').innerText = saranText;
        }}
    </script>
</body>
</html>
"""

# 3. Tulis ulang ke HTML
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("[SUKSES] Fitur Reset Nama dan Layar Persiapan Kuis (Ready? Start!) berhasil diterapkan.")