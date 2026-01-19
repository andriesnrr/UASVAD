"""
Poster A3 PORTRAIT - VERSI LENGKAP dengan Visual Elements.
Ukuran: 29.7 x 42.0 cm (Portrait)
Tema: Professional Academic Poster with Metrics & Icons.
"""

from pptx import Presentation
from pptx.util import Pt, Cm
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_poster():
    prs = Presentation()
    prs.slide_width = Cm(29.7)
    prs.slide_height = Cm(42.0)
    
    # --- COLORS ---
    PRIMARY = RGBColor(25, 55, 95)         # Deep Navy
    ACCENT = RGBColor(0, 150, 199)         # Teal Blue
    SUCCESS = RGBColor(39, 174, 96)        # Green
    WARNING = RGBColor(243, 156, 18)       # Orange
    WHITE = RGBColor(255, 255, 255)
    LIGHT_BG = RGBColor(245, 247, 250)
    DARK_TEXT = RGBColor(30, 30, 30)
    GREY_TEXT = RGBColor(100, 100, 100)
    
    # --- HELPER: Metric Card ---
    def add_metric_card(slide, x, y, w, h, number, label, color):
        # Card BG
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
        card.fill.solid()
        card.fill.fore_color.rgb = color
        card.line.fill.background()
        
        # Number
        num_box = slide.shapes.add_textbox(x, y + Cm(0.3), w, Cm(2))
        num_box.text_frame.paragraphs[0].text = number
        num_box.text_frame.paragraphs[0].font.name = 'Poppins'
        num_box.text_frame.paragraphs[0].font.size = Pt(28)
        num_box.text_frame.paragraphs[0].font.bold = True
        num_box.text_frame.paragraphs[0].font.color.rgb = WHITE
        num_box.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
        
        # Label
        lbl_box = slide.shapes.add_textbox(x, y + Cm(2), w, Cm(1))
        lbl_box.text_frame.paragraphs[0].text = label
        lbl_box.text_frame.paragraphs[0].font.name = 'Poppins'
        lbl_box.text_frame.paragraphs[0].font.size = Pt(10)
        lbl_box.text_frame.paragraphs[0].font.color.rgb = WHITE
        lbl_box.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    # --- HELPER: Section Header with Line ---
    def add_section_header(slide, text, y):
        # Line Left
        line_l = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Cm(1), y + Cm(0.5), Cm(5), Cm(0.1))
        line_l.fill.solid()
        line_l.fill.fore_color.rgb = ACCENT
        line_l.line.fill.background()
        
        # Title
        title = slide.shapes.add_textbox(Cm(6.5), y, Cm(16.7), Cm(1.2))
        title.text_frame.paragraphs[0].text = text.upper()
        title.text_frame.paragraphs[0].font.name = 'Poppins'
        title.text_frame.paragraphs[0].font.size = Pt(14)
        title.text_frame.paragraphs[0].font.bold = True
        title.text_frame.paragraphs[0].font.color.rgb = PRIMARY
        title.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
        
        # Line Right
        line_r = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Cm(23.7), y + Cm(0.5), Cm(5), Cm(0.1))
        line_r.fill.solid()
        line_r.fill.fore_color.rgb = ACCENT
        line_r.line.fill.background()

    # --- SLIDE SETUP ---
    try:
        slide = prs.slides.add_slide(prs.slide_layouts[6])
    except:
        slide = prs.slides.add_slide(prs.slide_layouts[0])
    
    bg = slide.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = WHITE

    # ==================================================================================
    # 1. HEADER SECTION
    # ==================================================================================
    header = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Cm(29.7), Cm(6))
    header.fill.solid()
    header.fill.fore_color.rgb = PRIMARY
    header.line.fill.background()
    
    # Decorative Circle (Logo Placeholder)
    logo = slide.shapes.add_shape(MSO_SHAPE.OVAL, Cm(12.35), Cm(0.8), Cm(5), Cm(5))
    logo.fill.solid()
    logo.fill.fore_color.rgb = ACCENT
    logo.line.fill.background()
    
    logo_txt = slide.shapes.add_textbox(Cm(12.35), Cm(2.5), Cm(5), Cm(1.5))
    logo_txt.text_frame.paragraphs[0].text = "AI"
    logo_txt.text_frame.paragraphs[0].font.name = 'Poppins'
    logo_txt.text_frame.paragraphs[0].font.size = Pt(32)
    logo_txt.text_frame.paragraphs[0].font.bold = True
    logo_txt.text_frame.paragraphs[0].font.color.rgb = WHITE
    logo_txt.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    # ==================================================================================
    # 2. TITLE (Below Header)
    # ==================================================================================
    title_box = slide.shapes.add_textbox(Cm(1), Cm(6.5), Cm(27.7), Cm(3))
    p = title_box.text_frame.paragraphs[0]
    p.text = "ANALISIS DAMPAK ARTIFICIAL INTELLIGENCE"
    p.font.name = 'Poppins'
    p.font.bold = True
    p.font.size = Pt(24)
    p.font.color.rgb = PRIMARY
    p.alignment = PP_ALIGN.CENTER
    
    p2 = title_box.text_frame.add_paragraph()
    p2.text = "PADA PERFORMA AKADEMIK SISWA"
    p2.font.name = 'Poppins'
    p2.font.size = Pt(18)
    p2.font.color.rgb = ACCENT
    p2.alignment = PP_ALIGN.CENTER

    # ==================================================================================
    # 3. METRIC CARDS (3 Cards in a Row)
    # ==================================================================================
    card_y = Cm(10)
    card_w = Cm(8.5)
    card_h = Cm(3.5)
    gap = Cm(1.1)
    
    add_metric_card(slide, Cm(1), card_y, card_w, card_h, "8,000+", "RESPONDEN", PRIMARY)
    add_metric_card(slide, Cm(1) + card_w + gap, card_y, card_w, card_h, "86%", "AKURASI MODEL", SUCCESS)
    add_metric_card(slide, Cm(1) + 2*(card_w + gap), card_y, card_w, card_h, "26", "VARIABEL DATA", WARNING)

    # ==================================================================================
    # 4. SECTION: VISUALISASI DATA
    # ==================================================================================
    add_section_header(slide, "Visualisasi Data", Cm(14.5))
    
    # Chart 1
    try:
        slide.shapes.add_picture('assets/poster_asset_scatter.png', Cm(1.5), Cm(16), Cm(13), Cm(8))
    except: pass
    
    # Chart 2
    try:
        slide.shapes.add_picture('assets/poster_asset_heatmap.png', Cm(15.2), Cm(16), Cm(13), Cm(8))
    except: pass
    
    # Chart Labels
    lbl1 = slide.shapes.add_textbox(Cm(1.5), Cm(24), Cm(13), Cm(1))
    lbl1.text_frame.paragraphs[0].text = "Korelasi Jam Belajar & Nilai"
    lbl1.text_frame.paragraphs[0].font.name = 'Poppins'
    lbl1.text_frame.paragraphs[0].font.size = Pt(9)
    lbl1.text_frame.paragraphs[0].font.italic = True
    lbl1.text_frame.paragraphs[0].font.color.rgb = GREY_TEXT
    lbl1.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    lbl2 = slide.shapes.add_textbox(Cm(15.2), Cm(24), Cm(13), Cm(1))
    lbl2.text_frame.paragraphs[0].text = "Dependensi AI vs Pemahaman"
    lbl2.text_frame.paragraphs[0].font.name = 'Poppins'
    lbl2.text_frame.paragraphs[0].font.size = Pt(9)
    lbl2.text_frame.paragraphs[0].font.italic = True
    lbl2.text_frame.paragraphs[0].font.color.rgb = GREY_TEXT
    lbl2.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    # ==================================================================================
    # 5. SECTION: TEMUAN KUNCI
    # ==================================================================================
    add_section_header(slide, "Temuan Kunci", Cm(25.5))
    
    findings = [
        ("1", "Jam belajar tetap menjadi faktor paling dominan dalam menentukan nilai akhir siswa."),
        ("2", "Penggunaan AI hanya memberikan keunggulan marginal (+0.05 poin) dibanding non-pengguna."),
        ("3", "Siswa dengan ketergantungan AI tinggi menunjukkan pemahaman konsep yang lebih rendah.")
    ]
    
    for i, (num, txt) in enumerate(findings):
        y_pos = Cm(27) + i * Cm(2.8)
        
        # Number Badge
        badge = slide.shapes.add_shape(MSO_SHAPE.OVAL, Cm(1.5), y_pos, Cm(1.5), Cm(1.5))
        badge.fill.solid()
        badge.fill.fore_color.rgb = ACCENT
        badge.line.fill.background()
        
        badge_txt = slide.shapes.add_textbox(Cm(1.5), y_pos + Cm(0.2), Cm(1.5), Cm(1))
        badge_txt.text_frame.paragraphs[0].text = num
        badge_txt.text_frame.paragraphs[0].font.name = 'Poppins'
        badge_txt.text_frame.paragraphs[0].font.size = Pt(16)
        badge_txt.text_frame.paragraphs[0].font.bold = True
        badge_txt.text_frame.paragraphs[0].font.color.rgb = WHITE
        badge_txt.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
        
        # Text
        finding_txt = slide.shapes.add_textbox(Cm(3.5), y_pos, Cm(25), Cm(2.5))
        finding_txt.text_frame.word_wrap = True
        finding_txt.text_frame.paragraphs[0].text = txt
        finding_txt.text_frame.paragraphs[0].font.name = 'Poppins'
        finding_txt.text_frame.paragraphs[0].font.size = Pt(11)
        finding_txt.text_frame.paragraphs[0].font.color.rgb = DARK_TEXT

    # ==================================================================================
    # 6. SECTION: KESIMPULAN & REKOMENDASI
    # ==================================================================================
    conc_y = Cm(36)
    
    # BG Strip
    conc_bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, conc_y, Cm(29.7), Cm(4))
    conc_bg.fill.solid()
    conc_bg.fill.fore_color.rgb = LIGHT_BG
    conc_bg.line.fill.background()
    
    # Conclusion Box
    conc_box = slide.shapes.add_textbox(Cm(1), conc_y + Cm(0.5), Cm(27.7), Cm(3))
    tf = conc_box.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = "KESIMPULAN"
    p.font.name = 'Poppins'
    p.font.bold = True
    p.font.size = Pt(12)
    p.font.color.rgb = PRIMARY
    p.alignment = PP_ALIGN.CENTER
    
    p = tf.add_paragraph()
    p.text = "AI adalah alat bantu yang efektif untuk efisiensi, namun TIDAK BISA menggantikan proses belajar kognitif. Rekomendasi: Gunakan AI sebagai 'Co-Pilot', bukan 'Autopilot'."
    p.font.name = 'Poppins'
    p.font.size = Pt(11)
    p.font.color.rgb = DARK_TEXT
    p.alignment = PP_ALIGN.CENTER
    p.space_before = Pt(5)

    # ==================================================================================
    # 7. FOOTER
    # ==================================================================================
    footer = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Cm(40.5), Cm(29.7), Cm(1.5))
    footer.fill.solid()
    footer.fill.fore_color.rgb = PRIMARY
    footer.line.fill.background()
    
    ft = slide.shapes.add_textbox(Cm(1), Cm(40.7), Cm(27.7), Cm(1))
    ft.text_frame.paragraphs[0].text = "KELOMPOK VAD  •  UAS VISUALISASI DATA 2024  •  Dibuat dengan Python & Streamlit"
    ft.text_frame.paragraphs[0].font.name = 'Poppins'
    ft.text_frame.paragraphs[0].font.size = Pt(10)
    ft.text_frame.paragraphs[0].font.color.rgb = WHITE
    ft.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    # Save
    prs.save('output/Poster_UAS_A3_Complete.pptx')
    print("Poster A3 Portrait Complete berhasil dibuat: output/Poster_UAS_A3_Complete.pptx")

if __name__ == "__main__":
    create_poster()
