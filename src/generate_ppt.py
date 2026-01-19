"""
Script untuk generate file PowerPoint (.pptx) Professional & Menarik.
Tema: Dark Modern Tech (Navy Blue + Gold/White).
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Cm
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_professional_presentation():
    prs = Presentation()
    
    # --- DESIGN CONSTANTS ---
    # Colors
    BG_COLOR = RGBColor(13, 27, 42)      # #0D1B2A (Dark Navy)
    ACCENT_COLOR = RGBColor(255, 215, 0) # Gold
    TEXT_MAIN = RGBColor(255, 255, 255)  # White
    TEXT_SUB = RGBColor(224, 225, 221)   # Silver/Grey
    
    # --- HELPER FUNCTIONS ---
    def apply_background(slide):
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = BG_COLOR

    def add_title(slide, text):
        # Custom Title Box
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.4), Inches(9), Inches(1))
        tf = title_box.text_frame
        tf.word_wrap = True
        p = tf.add_paragraph()
        p.text = text
        p.font.name = 'Arial'
        p.font.size = Pt(36)
        p.font.color.rgb = ACCENT_COLOR
        p.font.bold = True
        
        # Add a decorative line under title
        shape = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(1.2), Inches(2), Inches(0.05)
        )
        shape.fill.solid()
        shape.fill.fore_color.rgb = TEXT_MAIN
        shape.line.fill.background() # No border

    def add_content_text(slide, text_list, left=Inches(0.5), top=Inches(1.5), font_size=20):
        # Custom Content Box
        width = Inches(9)
        height = Inches(5)
        box = slide.shapes.add_textbox(left, top, width, height)
        tf = box.text_frame
        tf.word_wrap = True
        
        for item in text_list:
            p = tf.add_paragraph()
            p.text = item
            p.font.name = 'Calibri'
            p.font.size = Pt(font_size)
            p.font.color.rgb = TEXT_SUB
            p.space_after = Pt(14) # Spacing antar poin
            
            if item.startswith("  -"): # Indentasi manual sederhana
                p.level = 1

    # --- SLIDE 1: MAIN TITLE ---
    slide1 = prs.slides.add_slide(prs.slide_layouts[6]) # 6 = Blank
    apply_background(slide1)
    
    # Center text
    box = slide1.shapes.add_textbox(Inches(1), Inches(2.5), Inches(8), Inches(2))
    tf = box.text_frame
    tf.word_wrap = True
    
    p = tf.add_paragraph()
    p.text = "ANALISIS DAMPAK AI"
    p.font.size = Pt(44)
    p.font.color.rgb = TEXT_MAIN
    p.font.bold = True
    p.alignment = PP_ALIGN.CENTER
    
    p2 = tf.add_paragraph()
    p2.text = "PADA PERFORMA AKADEMIK SISWA"
    p2.font.size = Pt(44)
    p2.font.color.rgb = ACCENT_COLOR
    p2.font.bold = True
    p2.alignment = PP_ALIGN.CENTER
    
    # Subtitle
    box_sub = slide1.shapes.add_textbox(Inches(2), Inches(5), Inches(6), Inches(1))
    tf_sub = box_sub.text_frame
    p_sub = tf_sub.add_paragraph()
    p_sub.text = "UAS Visualisasi Data | Kelompok VAD\nInteractive Dashboard Study"
    p_sub.font.size = Pt(18)
    p_sub.font.color.rgb = TEXT_SUB
    p_sub.alignment = PP_ALIGN.CENTER

    # --- SLIDE 2: LATAR BELAKANG ---
    slide2 = prs.slides.add_slide(prs.slide_layouts[6])
    apply_background(slide2)
    add_title(slide2, "LATAR BELAKANG")
    
    content2 = [
        "❓ FENOMENA: Penggunaan ChatGPT & Gemini sangat masif.",
        "❓ MASALAH: Apakah AI membantu belajar atau mematikan nalar?",
        "❓ SOLUSI: Analisis Data Objektif terhadap 8,000+ Siswa.",
        "",
        "\"Data lebih jujur daripada opini.\""
    ]
    add_content_text(slide2, content2)

    # --- SLIDE 3: METODOLOGI ---
    slide3 = prs.slides.add_slide(prs.slide_layouts[6])
    apply_background(slide3)
    add_title(slide3, "DATA & METODOLOGI")
    
    # Kiri: Data
    box_left = slide3.shapes.add_textbox(Inches(0.5), Inches(1.8), Inches(4), Inches(4))
    tfl = box_left.text_frame
    pl = tfl.add_paragraph()
    pl.text = "DATASET"
    pl.font.bold = True
    pl.font.color.rgb = ACCENT_COLOR
    pl.font.size = Pt(24)
    
    pl2 = tfl.add_paragraph()
    pl2.text = "• Sumber: Kaggle\n• Ukuran: 8,002 Baris\n• Variabel: 26 Kolom"
    pl2.font.color.rgb = TEXT_MAIN
    pl2.font.size = Pt(18)
    
    # Kanan: Tech
    box_right = slide3.shapes.add_textbox(Inches(5), Inches(1.8), Inches(4), Inches(4))
    tfr = box_right.text_frame
    pr = tfr.add_paragraph()
    pr.text = "TECH STACK"
    pr.font.bold = True
    pr.font.color.rgb = ACCENT_COLOR
    pr.font.size = Pt(24)
    
    pr2 = tfr.add_paragraph()
    pr2.text = "• Python (Pandas)\n• Streamlit (Dashboard)\n• Scikit-Learn (ML)"
    pr2.font.color.rgb = TEXT_MAIN
    pr2.font.size = Pt(18)
    
    # Garis pemisah
    line = slide3.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(4.75), Inches(1.8), Inches(0.05), Inches(3))
    line.fill.solid()
    line.fill.fore_color.rgb = TEXT_SUB

    # --- SLIDE 4: DEMO DASHBOARD ---
    slide4 = prs.slides.add_slide(prs.slide_layouts[6])
    apply_background(slide4)
    add_title(slide4, "DEMO DASHBOARD")
    
    # Placeholder box
    shape = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1), Inches(2), Inches(8), Inches(4.5))
    shape.fill.background() # Transparent fill
    shape.line.color.rgb = ACCENT_COLOR
    shape.line.width = Pt(2)
    
    txt = slide4.shapes.add_textbox(Inches(2), Inches(4), Inches(6), Inches(1))
    txt.text_frame.text = "[ TEMPEL VIDEO / GAMBAR DI SINI ]"
    txt.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    txt.text_frame.paragraphs[0].font.color.rgb = TEXT_SUB

    # --- SLIDE 5: INSIGHT 1 ---
    slide5 = prs.slides.add_slide(prs.slide_layouts[6])
    apply_background(slide5)
    add_title(slide5, "INSIGHT #1: KUANTITAS BELAJAR")
    
    content5 = [
        "1️⃣ JAM BELAJAR BERPENGARUH POSITIF",
        "Data menunjukkan semakin lama jam belajar, rata-rata nilai cenderung naik.",
        "",
        "⚠️ TAPI ADA SYARATNYA:",
        "Hanya berlaku jika 'Konsistensi Belajar' tinggi.",
        "Belajar sistem kebut semalam (Cramming) terbukti tidak efektif pada data."
    ]
    add_content_text(slide5, content5)

    # --- SLIDE 6: INSIGHT 2 ---
    slide6 = prs.slides.add_slide(prs.slide_layouts[6])
    apply_background(slide6)
    add_title(slide6, "INSIGHT #2: DAMPAK AI")
    
    content6 = [
        "2️⃣ AI: PEDANG BERMATA DUA",
        "Perbedaan skor rata-rata pengguna AI vs Non-AI sangat tipis (marginal).",
        "",
        "🚨 ZONA BAHAYA:",
        "Heatmap menunjukkan: Siswa dengan 'Dependency Score' tinggi memiliki 'Pemahaman Konsep' yang rendah.",
        "Penggunaan AI untuk 'Joki Tugas' menurunkan kemampuan nalar."
    ]
    add_content_text(slide6, content6)

    # --- SLIDE 7: MACHINE LEARNING ---
    slide7 = prs.slides.add_slide(prs.slide_layouts[6])
    apply_background(slide7)
    add_title(slide7, "FITUR PREDIKSI (ML)")
    
    content7 = [
        "🔮 SIMULASI INTERAKTIF",
        "Kami menanamkan model Random Forest Regressor ke dalam dashboard.",
        "",
        "User bisa menginput:",
        "  - Jam Belajar",
        "  - Penggunaan AI",
        "  - Kehadiran",
        "",
        "Output: Prediksi skor langsung keluar secara real-time."
    ]
    add_content_text(slide7, content7)

    # --- SLIDE 8: KESIMPULAN ---
    slide8 = prs.slides.add_slide(prs.slide_layouts[6])
    apply_background(slide8)
    add_title(slide8, "KESIMPULAN")
    
    # Big Number logic visual
    # Shape 1
    s1 = slide8.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(2), Inches(2.8), Inches(1.5))
    s1.fill.solid()
    s1.fill.fore_color.rgb = RGBColor(30, 50, 70)
    s1.text_frame.text = "AI BUKAN\nPENENTU"
    s1.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    s1.text_frame.paragraphs[0].font.bold = True
    
    # Shape 2
    s2 = slide8.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(3.6), Inches(2), Inches(2.8), Inches(1.5))
    s2.fill.solid()
    s2.fill.fore_color.rgb = RGBColor(30, 50, 70)
    s2.text_frame.text = "PRIORITASKAN\nPEMAHAMAN"
    s2.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    s2.text_frame.paragraphs[0].font.bold = True
    
    # Shape 3
    s3 = slide8.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(6.7), Inches(2), Inches(2.8), Inches(1.5))
    s3.fill.solid()
    s3.fill.fore_color.rgb = RGBColor(30, 50, 70)
    s3.text_frame.text = "GUNAKAN\nDENGAN BIJAK"
    s3.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    s3.text_frame.paragraphs[0].font.bold = True
    
    # Footer text
    ft = slide8.shapes.add_textbox(Inches(1), Inches(4), Inches(8), Inches(1))
    ft.text_frame.text = "\"Technology is a good servant but a bad master.\""
    ft.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    ft.text_frame.paragraphs[0].font.italic = True
    ft.text_frame.paragraphs[0].font.color.rgb = ACCENT_COLOR

    # --- SLIDE 9: THANK YOU ---
    slide9 = prs.slides.add_slide(prs.slide_layouts[6])
    apply_background(slide9)
    
    box = slide9.shapes.add_textbox(Inches(1), Inches(3), Inches(8), Inches(2))
    tf = box.text_frame
    p = tf.add_paragraph()
    p.text = "TERIMA KASIH"
    p.font.size = Pt(54)
    p.font.color.rgb = ACCENT_COLOR
    p.font.bold = True
    p.alignment = PP_ALIGN.CENTER

    # Save
    prs.save('Presentasi_UAS_Dashboard_Professional.pptx')
    print("File presentasi professional berhasil dibuat: Presentasi_UAS_Dashboard_Professional.pptx")

if __name__ == "__main__":
    create_professional_presentation()
