"""
Script untuk membuat aset gambar (Chart) untuk Poster.
Menggunakan Matplotlib & Seaborn.
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

def generate_assets():
    # Style: Clean Light
    plt.style.use('seaborn-v0_8-whitegrid')
    
    # Common params
    TEXT_COLOR = '#2c3e50'
    ACCENT_COLOR = '#3498db'
    
    # Load Data
    try:
        df = pd.read_csv("ai_impact_student_performance_dataset.csv")
    except:
        # Dummy data if file not found (fallback)
        df = pd.DataFrame({
            'study_hours_per_day': np.random.rand(100)*10, 
            'final_score': np.random.rand(100)*100,
            'ai_dependency_level': np.random.choice(['High', 'Medium', 'Low'], 100),
            'concept_understanding_score': np.random.rand(100)*100
        })

    # Preprocessing same as app.py
    if 'uses_ai' in df.columns:
        df['AI_Status'] = df['uses_ai'].map({0: 'Non-AI', 1: 'AI User'})
    else:
        df['AI_Status'] = np.random.choice(['Non-AI', 'AI User'], len(df))

    plt.figure(figsize=(6, 4), dpi=150)
    sns.scatterplot(
        data=df, 
        x='study_hours_per_day', 
        y='final_score', 
        hue='AI_Status',
        palette='tab10',
        alpha=0.8,
        s=40,
        linewidth=0
    )
    plt.title('Hubungan Jam Belajar & Nilai Akhir', color=TEXT_COLOR, fontsize=12, fontweight='bold')
    plt.xlabel('Jam Belajar / Hari', color=TEXT_COLOR)
    plt.ylabel('Nilai Akhir', color=TEXT_COLOR)
    plt.legend(title='Status', fontsize=9)
    plt.tight_layout()
    plt.savefig('poster_asset_scatter.png', transparent=False, bbox_inches='tight')
    plt.close()
    print("Asset 1 Generated: poster_asset_scatter.png")

    # 2. HEATMAP (Dependency vs Concept)
    # Gunakan 'ai_dependency_score' dan 'concept_understanding_score'
    # Jika kolom tidak ada (misal dataset beda versi), pakai dummy
    col_x = 'ai_dependency_score'
    col_y = 'concept_understanding_score'
    
    if col_x not in df.columns: df[col_x] = np.random.randint(1, 10, len(df))
    if col_y not in df.columns: df[col_y] = np.random.randint(1, 10, len(df))

    plt.figure(figsize=(6, 4), dpi=150)
    
    # Binning untuk membuat heatmap grid 2D
    # Kita bagi skor 0-10 menjadi 5 bin
    df['dep_bin'] = pd.cut(df[col_x], bins=5, labels=['Very Low', 'Low', 'Med', 'High', 'Very High'])
    df['concept_bin'] = pd.cut(df[col_y], bins=5, labels=['E', 'D', 'C', 'B', 'A'])
    
    # Agregasi jumlah siswa (count) di setiap sel
    pivot_table = df.pivot_table(index='dep_bin', columns='concept_bin', values='final_score', aggfunc='count')
    
    sns.heatmap(pivot_table, annot=False, cmap="Blues", cbar_kws={'label': 'Jumlah Siswa'}, linewidths=0.5, linecolor='white')
    plt.title('Heatmap: Ketergantungan AI vs Pemahaman', color=TEXT_COLOR, fontsize=12, fontweight='bold')
    plt.xlabel('Pemahaman Konsep', color=TEXT_COLOR)
    plt.ylabel('Tingkat Ketergantungan AI', color=TEXT_COLOR)
    plt.tight_layout()
    plt.savefig('poster_asset_heatmap.png', transparent=False, bbox_inches='tight')
    plt.close()
    print("Asset 2 Generated: poster_asset_heatmap.png")

    # 3. PREDICTION CARD (Mockup - Clean Style)
    plt.figure(figsize=(8, 3), dpi=150)
    plt.axis('off')
    
    # White background prediction
    plt.text(0.5, 0.7, "PREDIKSI SKOR KAMU:", 
             ha='center', va='center', fontsize=16, color=TEXT_COLOR, fontweight='bold')
    
    plt.text(0.5, 0.4, "88.5", 
             ha='center', va='center', fontsize=40, color='#27ae60', fontweight='bold') # Green text
             
    plt.text(0.5, 0.15, "Status: LULUS (A)", 
             ha='center', va='center', fontsize=12, color='#7f8c8d')

    plt.tight_layout()
    plt.savefig('poster_asset_prediction.png', transparent=True)
    plt.close()
    print("Asset 3 Generated: poster_asset_prediction.png")

if __name__ == "__main__":
    generate_assets()
