"""
Script untuk generate dokumentasi Word (.docx) lengkap
tentang Dashboard Dampak AI pada Performa Siswa
"""

from docx import Document
from docx.shared import Inches, Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# Buat dokumen baru
doc = Document()

# Set margins
sections = doc.sections
for section in sections:
    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin = Cm(3)
    section.right_margin = Cm(2.5)

# ============ HALAMAN JUDUL ============
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = title.add_run("\n\n\n\n\n")
run = title.add_run("DOKUMENTASI DASHBOARD\n")
run.bold = True
run.font.size = Pt(24)

subtitle = doc.add_paragraph()
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = subtitle.add_run("ANALISIS DAMPAK ARTIFICIAL INTELLIGENCE\nPADA PERFORMA AKADEMIK SISWA")
run.bold = True
run.font.size = Pt(18)

desc = doc.add_paragraph()
desc.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = desc.add_run("\n\n\nStudi Kasus Penggunaan Tools AI dalam Pembelajaran\ndengan Dataset 8,000+ Siswa")
run.font.size = Pt(12)

doc.add_paragraph()
doc.add_paragraph()

info = doc.add_paragraph()
info.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = info.add_run("Dibuat dengan:\nStreamlit | Pandas | Plotly | Python")
run.font.size = Pt(11)
run.italic = True

doc.add_page_break()

# ============ DAFTAR ISI ============
doc.add_heading('DAFTAR ISI', level=1)
toc_items = [
    ("BAB 1: PENDAHULUAN", "1"),
    ("    1.1 Latar Belakang Masalah", "1"),
    ("    1.2 Tujuan Analisis", "2"),
    ("    1.3 Manfaat Dashboard", "2"),
    ("BAB 2: DESKRIPSI DATASET", "3"),
    ("    2.1 Sumber Data", "3"),
    ("    2.2 Deskripsi Variabel", "3"),
    ("BAB 3: PENJELASAN VISUALISASI", "5"),
    ("    3.1 Tab Ringkasan", "5"),
    ("    3.2 Tab Demografi", "8"),
    ("    3.3 Tab Analisis AI", "10"),
    ("    3.4 Tab Performa", "12"),
    ("    3.5 Tab Korelasi", "14"),
    ("    3.6 Tab Insight & Prediksi", "15"),
    ("BAB 4: KESIMPULAN DAN REKOMENDASI", "16"),
    ("BAB 5: TEKNOLOGI YANG DIGUNAKAN", "17"),
]

for item, page in toc_items:
    p = doc.add_paragraph()
    p.add_run(item)
    p.add_run("\t" * 8 + page)

doc.add_page_break()

# ============ BAB 1: PENDAHULUAN ============
doc.add_heading('BAB 1: PENDAHULUAN', level=1)

doc.add_heading('1.1 Latar Belakang Masalah', level=2)
doc.add_paragraph(
    "Di era digital saat ini, Artificial Intelligence (AI) telah menjadi bagian integral dalam berbagai "
    "aspek kehidupan, termasuk pendidikan. Tools AI seperti ChatGPT, Google Gemini, GitHub Copilot, dan Claude "
    "semakin banyak digunakan oleh siswa untuk membantu proses belajar mereka."
)
doc.add_paragraph(
    "Fenomena ini menimbulkan beberapa pertanyaan kritis yang perlu dijawab melalui analisis data:"
)

bullet_points = [
    "Apakah penggunaan AI benar-benar meningkatkan performa akademik siswa?",
    "Bagaimana pola penggunaan AI yang optimal untuk belajar?",
    "Apakah ada risiko ketergantungan yang dapat menurunkan kemampuan berpikir mandiri?",
    "Faktor-faktor apa saja yang paling mempengaruhi keberhasilan akademik siswa?"
]
for point in bullet_points:
    doc.add_paragraph(point, style='List Bullet')

doc.add_paragraph(
    "Dashboard ini dibuat untuk menjawab pertanyaan-pertanyaan tersebut melalui analisis data komprehensif "
    "terhadap 8,000+ siswa dengan berbagai latar belakang penggunaan AI."
)

doc.add_heading('1.2 Tujuan Analisis', level=2)
doc.add_paragraph("Dashboard ini dibuat dengan tujuan:")

tujuan = [
    "Mengukur perbedaan performa antara siswa pengguna AI dan non-pengguna AI secara kuantitatif",
    "Mengidentifikasi pola penggunaan AI yang efektif vs tidak efektif",
    "Menganalisis korelasi antara berbagai faktor dengan performa akademik",
    "Menemukan faktor-faktor kunci penentu kelulusan siswa",
    "Memberikan rekomendasi berbasis data untuk siswa, guru, dan institusi pendidikan"
]
for i, t in enumerate(tujuan, 1):
    doc.add_paragraph(f"{i}. {t}")

doc.add_heading('1.3 Manfaat Dashboard', level=2)

doc.add_paragraph("Bagi Siswa:", style='List Bullet')
doc.add_paragraph("Memahami cara optimal menggunakan AI untuk belajar tanpa mengorbankan pemahaman mandiri")

doc.add_paragraph("Bagi Guru:", style='List Bullet')
doc.add_paragraph("Monitoring dan evaluasi penggunaan AI di kelas, serta identifikasi siswa dengan ketergantungan tinggi")

doc.add_paragraph("Bagi Institusi:", style='List Bullet')
doc.add_paragraph("Dasar pembuatan kebijakan penggunaan AI di lingkungan pendidikan")

doc.add_paragraph("Bagi Peneliti:", style='List Bullet')
doc.add_paragraph("Data dan insight untuk studi lanjutan tentang dampak AI pada pembelajaran")

doc.add_page_break()

# ============ BAB 2: DESKRIPSI DATASET ============
doc.add_heading('BAB 2: DESKRIPSI DATASET', level=1)

doc.add_heading('2.1 Sumber Data', level=2)
doc.add_paragraph("Dataset yang digunakan dalam dashboard ini memiliki spesifikasi sebagai berikut:")

specs = [
    ("Platform", "Kaggle"),
    ("Nama Dataset", "AI Impact on Student Performance"),
    ("Jumlah Data", "8,002 siswa"),
    ("Jumlah Variabel", "26 kolom"),
    ("Format", "CSV (Comma Separated Values)")
]

table = doc.add_table(rows=1, cols=2)
table.style = 'Table Grid'
hdr_cells = table.rows[0].cells
hdr_cells[0].text = 'Spesifikasi'
hdr_cells[1].text = 'Keterangan'
for spec, val in specs:
    row_cells = table.add_row().cells
    row_cells[0].text = spec
    row_cells[1].text = val

doc.add_paragraph()

doc.add_heading('2.2 Deskripsi Variabel', level=2)

# Variabel Demografi
doc.add_heading('A. Variabel Demografi', level=3)
table = doc.add_table(rows=1, cols=3)
table.style = 'Table Grid'
hdr = table.rows[0].cells
hdr[0].text = 'Variabel'
hdr[1].text = 'Tipe'
hdr[2].text = 'Deskripsi'

demo_vars = [
    ("student_id", "Integer", "ID unik setiap siswa"),
    ("age", "Integer", "Usia siswa (14-24 tahun)"),
    ("gender", "Kategori", "Jenis kelamin (Male, Female, Other)"),
    ("grade_level", "Kategori", "Tingkat kelas (10th, 11th, 12th, 1st Year, 2nd Year, 3rd Year)")
]
for var, tipe, desc in demo_vars:
    row = table.add_row().cells
    row[0].text = var
    row[1].text = tipe
    row[2].text = desc

doc.add_paragraph()

# Variabel Kebiasaan
doc.add_heading('B. Variabel Kebiasaan Belajar', level=3)
table = doc.add_table(rows=1, cols=3)
table.style = 'Table Grid'
hdr = table.rows[0].cells
hdr[0].text = 'Variabel'
hdr[1].text = 'Tipe'
hdr[2].text = 'Deskripsi'

habit_vars = [
    ("study_hours_per_day", "Float", "Jam belajar per hari"),
    ("sleep_hours", "Float", "Jam tidur per malam"),
    ("social_media_hours", "Float", "Jam menggunakan media sosial per hari"),
    ("tutoring_hours", "Float", "Jam les tambahan per minggu")
]
for var, tipe, desc in habit_vars:
    row = table.add_row().cells
    row[0].text = var
    row[1].text = tipe
    row[2].text = desc

doc.add_paragraph()

# Variabel AI
doc.add_heading('C. Variabel Penggunaan AI', level=3)
table = doc.add_table(rows=1, cols=3)
table.style = 'Table Grid'
hdr = table.rows[0].cells
hdr[0].text = 'Variabel'
hdr[1].text = 'Tipe'
hdr[2].text = 'Deskripsi'

ai_vars = [
    ("uses_ai", "Binary", "Apakah menggunakan AI (0=Tidak, 1=Ya)"),
    ("ai_usage_time_minutes", "Integer", "Durasi penggunaan AI per hari (menit)"),
    ("ai_tools_used", "Kategori", "Tools AI yang digunakan (ChatGPT, Gemini, Copilot, Claude, dll)"),
    ("ai_usage_purpose", "Kategori", "Tujuan penggunaan (Exam Prep, Notes, Coding, Homework, Doubt Solving)"),
    ("ai_dependency_score", "Float", "Tingkat ketergantungan pada AI (skala 1-10)"),
    ("ai_generated_content_percentage", "Float", "Persentase konten yang dihasilkan AI"),
    ("ai_prompts_per_week", "Integer", "Jumlah prompts/pertanyaan ke AI per minggu"),
    ("ai_ethics_score", "Float", "Skor etika penggunaan AI (skala 1-10)")
]
for var, tipe, desc in ai_vars:
    row = table.add_row().cells
    row[0].text = var
    row[1].text = tipe
    row[2].text = desc

doc.add_paragraph()

# Variabel Performa
doc.add_heading('D. Variabel Performa Akademik', level=3)
table = doc.add_table(rows=1, cols=3)
table.style = 'Table Grid'
hdr = table.rows[0].cells
hdr[0].text = 'Variabel'
hdr[1].text = 'Tipe'
hdr[2].text = 'Deskripsi'

perf_vars = [
    ("last_exam_score", "Float", "Skor ujian terakhir (0-100)"),
    ("assignment_scores_avg", "Float", "Rata-rata nilai tugas (0-100)"),
    ("attendance_percentage", "Float", "Persentase kehadiran (0-100%)"),
    ("concept_understanding_score", "Float", "Skor pemahaman konsep (1-10)"),
    ("study_consistency_index", "Float", "Indeks konsistensi belajar (1-10)"),
    ("improvement_rate", "Float", "Tingkat peningkatan performa (%)"),
    ("class_participation_score", "Float", "Skor partisipasi kelas (1-10)"),
    ("final_score", "Float", "Skor akhir keseluruhan (0-100)"),
    ("passed", "Binary", "Status kelulusan (0=Tidak Lulus, 1=Lulus)"),
    ("performance_category", "Kategori", "Kategori performa (High, Medium, Low)")
]
for var, tipe, desc in perf_vars:
    row = table.add_row().cells
    row[0].text = var
    row[1].text = tipe
    row[2].text = desc

doc.add_page_break()

# ============ BAB 3: PENJELASAN VISUALISASI ============
doc.add_heading('BAB 3: PENJELASAN DASHBOARD INTERAKTIF', level=1)

doc.add_paragraph(
    "Dashboard ini dirancang dengan pendekatan 'Storytelling with Data', di mana visualisasi "
    "disusun bukan hanya sebagai grafik, tetapi sebagai narasi yang menjawab pertanyaan spesifik."
)

# Tab 1
doc.add_heading('3.1 Tab 1: Cerita Data (Overview)', level=2)
doc.add_paragraph("Tab ini bertujuan memberikan gambaran besar dan menjawab pertanyaan mendasar pengguna.")

doc.add_heading('3.1.1 Scatter Plot: Hubungan Jam Belajar vs Nilai', level=3)
doc.add_paragraph("Pertanyaan: 'Apakah belajar lebih lama menjamin nilai bagus?'")
doc.add_paragraph("Visualisasi: Scatter plot dengan sumbu X (Jam Belajar) dan Y (Skor Akhir).")
doc.add_paragraph("Insight: Tren positif terlihat jelas, namun ada outlier. Ini mengajarkan bahwa kuantitas belajar penting, tapi bukan satu-satunya faktor.")

doc.add_heading('3.1.2 Heatmap: Bahaya Ketergantungan AI', level=3)
doc.add_paragraph("Pertanyaan: 'Apakah ketergantungan pada AI berbahaya?'")
doc.add_paragraph("Visualisasi: Density Heatmap antara Skor Ketergantungan AI vs Pemahaman Konsep.")
doc.add_paragraph("Insight: Terdapat konsentrasi data yang menunjukkan korelasi negatif: semakin tinggi ketergantungan, semakin rendah pemahaman konsep mendalam.")

# Tab 2
doc.add_heading('3.2 Tab 2: Komparasi AI vs Manusia', level=2)
doc.add_paragraph("Tab ini memvalidasi apakah pengguna AI benar-benar lebih unggul secara statistik.")

doc.add_heading('3.2.1 Bar Chart Perbandingan', level=3)
doc.add_paragraph("Visualisasi: Bar chart rata-rata nilai antara kelompok 'Pakai AI' vs 'Tidak Pakai AI'.")
doc.add_paragraph("Temuan: Perbedaan skor sangat tipis (marginal), membuktikan bahwa AI bukanlah penentu utama kesuksesan.")

doc.add_heading('3.2.2 Radar Chart Profil Kompetensi', level=3)
doc.add_paragraph("Visualisasi: Spider/Radar chart yang membandingkan 5 dimensi (Nilai, Jam Belajar, Konsep, Kehadiran, Tugas).")
doc.add_paragraph("Fungsi: Membantu melihat kekuatan dan kelemahan multi-dimensi dari setiap kelompok siswa.")

# Tab 3
doc.add_heading('3.3 Tab 3: Simulasi Prediksi (Fitur Unggulan)', level=2)
doc.add_paragraph("Fitur ini adalah implementasi Machine Learning sederhana (Random Forest Regressor) yang ditanamkan langsung dalam dashboard.")
doc.add_paragraph("Cara Kerja:")
doc.add_paragraph("1. Pengguna memasukkan data kebiasaan mereka (slider jam belajar, kehadiran, dll).")
doc.add_paragraph("2. Sistem memproses input tersebut menggunakan model yang dilatih pada 8,000 data siswa.")
doc.add_paragraph("3. Sistem menampilkan prediksi nilai akhir secara real-time.")
doc.add_paragraph("Tujuan: Memberikan feedback personal kepada pengguna agar mereka tahu aspek mana yang perlu diperbaiki.")

doc.add_page_break()

# ============ BAB 4: KESIMPULAN ============
doc.add_heading('BAB 4: KESIMPULAN DAN REKOMENDASI', level=1)

doc.add_heading('4.1 Temuan Utama', level=2)
doc.add_paragraph("Berdasarkan analisis dashboard yang telah diperbarui:")
doc.add_paragraph("1. Kualitas Belajar > Kuantitas AI: Pemahaman konsep dan konsistensi belajar memiliki dampak jauh lebih besar daripada sekadar penggunaan tools canggih.")
doc.add_paragraph("2. Pedang Bermata Dua: AI membantu efisiensi, tetapi ketergantungan tinggi berkorelasi dengan penurunan pemahamaman dasar.")

doc.add_heading('4.2 Rekomendasi', level=2)
doc.add_paragraph("Disarankan bagi siswa untuk menggunakan AI sebagai 'mentor' untuk bertanya, bukan 'joki' untuk mengerjakan tugas. Bagi institusi, dashboard ini dapat digunakan sebagai alat monitoring dini untuk mendeteksi siswa yang berisiko gagal karena pola belajar yang salah.")

# Simpan dokumen
doc.save('Dokumentasi_Dashboard_AI_Performa_Siswa_Revisi.docx')
print("Dokumen berhasil dibuat: Dokumentasi_Dashboard_AI_Performa_Siswa_Revisi.docx")
