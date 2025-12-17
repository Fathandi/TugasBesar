"# Penjelasan 4 Kategori Analisis NBA 2020

## 📊 Overview
Dokumen ini menjelaskan secara detail 4 kategori analisis yang digunakan untuk menganalisis data statistik pemain NBA musim 2020.

---

## 1️⃣ Kategori Statistik Penyerangan (Scoring & Efficiency)

### 🎯 Tujuan
Menganalisis kemampuan pemain dalam mencetak poin dan efisiensi shooting mereka.

### 📋 Kolom yang Digunakan

| Kolom | Deskripsi | Interpretasi |
|-------|-----------|-------------|
| **PTS** | Points Per Game | Rata-rata poin yang dicetak pemain per pertandingan |
| **FG%** | Field Goal Percentage | Persentase keberhasilan tembakan (overall) |
| **3P%** | 3-Point Percentage | Persentase keberhasilan tembakan 3 angka |
| **FT%** | Free Throw Percentage | Persentase keberhasilan free throw |
| **eFG%** | Effective Field Goal % | FG% yang disesuaikan (3-point bernilai lebih) |

### 🔍 Analisis yang Dilakukan

1. **Top 10 Scorers**
   - Menampilkan 10 pemain dengan rata-rata poin tertinggi
   - Membantu mengidentifikasi top offensive players

2. **PTS vs eFG% Correlation**
   - Scatter plot yang menunjukkan hubungan antara poin dan efisiensi
   - Bubble size = menit bermain (menunjukkan usage rate)
   - Pemain ideal: High PTS + High eFG%

### 📈 Visualisasi
- **Bar Chart**: Top 10 scorers (horizontal)
- **Scatter Plot**: PTS vs eFG% dengan bubble size berdasarkan MP

### 💡 Insights yang Didapat
- Siapa pemain paling produktif secara ofensif?
- Apakah scorer tinggi juga efisien?
- Pemain mana yang high volume tapi low efficiency?

---

## 2️⃣ Kategori Statistik Rebound & Pertahanan (Rebounding & Defense)

### 🎯 Tujuan
Menganalisis kontribusi pemain dalam rebounding dan defensive play.

### 📋 Kolom yang Digunakan

| Kolom | Deskripsi | Interpretasi |
|-------|-----------|-------------|
| **TRB** | Total Rebounds Per Game | Total rebound (ORB + DRB) per pertandingan |
| **ORB** | Offensive Rebounds | Rebound di area lawan (offensive end) |
| **DRB** | Defensive Rebounds | Rebound di area sendiri (defensive end) |
| **BLK** | Blocks Per Game | Rata-rata block per pertandingan |
| **STL** | Steals Per Game | Rata-rata steal per pertandingan |

### 🔍 Analisis yang Dilakukan

1. **Top 10 Rebounders**
   - Menampilkan pemain dengan TRB tertinggi
   - Breakdown ORB vs DRB untuk melihat tipe rebounder

2. **Defensive Centers Comparison**
   - Radar chart untuk top 5 centers
   - Membandingkan TRB, BLK, STL secara visual

### 📈 Visualisasi
- **Stacked Bar Chart**: ORB vs DRB untuk top 10 rebounders
- **Radar Chart**: Multi-dimensional comparison untuk centers

### 💡 Insights yang Didapat
- Siapa rebounder terbaik di liga?
- Apakah pemain lebih dominan di offensive atau defensive boards?
- Center mana yang paling dominan defensively?

---

## 3️⃣ Kategori Statistik Playmaking (Assist & Ball Handling)

### 🎯 Tujuan
Menganalisis kemampuan pemain dalam menciptakan peluang untuk teammates dan ball handling.

### 📋 Kolom yang Digunakan

| Kolom | Deskripsi | Interpretasi |
|-------|-----------|-------------|
| **AST** | Assists Per Game | Rata-rata assist per pertandingan |
| **TOV** | Turnovers Per Game | Rata-rata turnover per pertandingan |
| **MP** | Minutes Per Game | Menit bermain (context untuk usage) |

### 🔍 Analisis yang Dilakukan

1. **Top 10 Assist Leaders**
   - Menampilkan playmaker terbaik di liga
   - Menunjukkan TOV untuk konteks

2. **AST vs TOV Efficiency**
   - Scatter plot dengan ideal ratio line (2:1)
   - Pemain di atas garis = playmaker efisien
   - Pemain di bawah garis = high risk playmaker

3. **AST/TOV Ratio Calculation**
   - Custom metric untuk mengukur playmaking efficiency
   - Ratio > 2.0 = excellent playmaker
   - Ratio 1.5-2.0 = good
   - Ratio < 1.5 = needs improvement

### 📈 Visualisasi
- **Bar Chart**: Top 10 assist leaders
- **Scatter Plot**: AST vs TOV dengan ideal ratio line

### 💡 Insights yang Didapat
- Siapa playmaker terbaik di liga?
- Apakah high assist players juga high turnover?
- Playmaker mana yang paling efisien (high AST, low TOV)?

---

## 4️⃣ Kategori Statistik Penggunaan & Utilitas (Usage & Versatility)

### 🎯 Tujuan
Menganalisis seberapa banyak pemain digunakan dan kontribusi overall mereka.

### 📋 Kolom yang Digunakan

| Kolom | Deskripsi | Interpretasi |
|-------|-----------|-------------|
| **MP** | Minutes Per Game | Rata-rata menit bermain per game |
| **G** | Games Played | Total game yang dimainkan |
| **GS** | Games Started | Game sebagai starting lineup |
| **PF** | Personal Fouls | Rata-rata foul per game |
| **Age** | Player Age | Usia pemain |

### 🔍 Analisis yang Dilakukan

1. **Top Minutes Leaders**
   - Pemain dengan MP tertinggi (workhorse players)
   - Menunjukkan reliance tim pada pemain

2. **Minutes by Position**
   - Average MP untuk setiap posisi
   - Memahami load management per posisi

3. **Usage Correlation**
   - Heatmap korelasi antara MP, G, GS, PTS, PF
   - Memahami relationship antar metrics

4. **High Usage Players**
   - Filter: MP > 30 dan G > 50
   - Pemain yang heavily relied upon

### 📈 Visualisasi
- **Bar Chart**: Average minutes by position
- **Heatmap**: Correlation matrix (MP, G, GS, PTS, PF)

### 💡 Insights yang Didapat
- Siapa iron man di liga? (high MP + high G)
- Posisi mana yang paling demanding?
- Bagaimana korelasi antara usage dan performance?
- Apakah high minute players juga high foul?

---

## 🎯 Methodology Notes

### Data Cleaning
- **Missing Values**: Semua nilai kosong diganti dengan 0
- **Qualification Filters**: 
  - Offensive analysis: Min 10 MPG
  - Playmaking analysis: Min 5 AST
  - Defensive centers: Position contains 'C'

### Statistical Calculations
- **AST/TOV Ratio**: `AST / TOV` (if TOV > 0, else AST)
- **DEF_SCORE**: `BLK + STL` (composite defensive metric)
- **Ideal AST/TOV Line**: 2:1 ratio (industry standard)

### Visualization Standards
- **Resolution**: 300 DPI (high quality)
- **Color Palettes**:
  - Offensive: Viridis, Plasma
  - Defensive: Coolwarm
  - Playmaking: Mako, YlGnBu
  - Utility: Rocket, RdYlGn
- **Chart Types**:
  - Bar/Horizontal Bar: Rankings
  - Scatter: Correlations
  - Radar: Multi-dimensional comparison
  - Heatmap: Correlation matrix

---

## 📚 Interpretation Guide

### Reading Scatter Plots
- **X-axis**: Independent variable (e.g., eFG%, TOV)
- **Y-axis**: Dependent variable (e.g., PTS, AST)
- **Bubble size**: Contextual metric (e.g., MP)
- **Color**: Intensity/gradient of Y-axis value

### Reading Correlation Heatmaps
- **-1.0 to -0.5**: Strong negative correlation
- **-0.5 to 0.0**: Weak negative correlation
- **0.0 to 0.5**: Weak positive correlation
- **0.5 to 1.0**: Strong positive correlation

### Basketball Context
- **PG (Point Guard)**: Highest AST, lower PTS
- **SG (Shooting Guard)**: Balanced scoring and assists
- **SF (Small Forward)**: Versatile, moderate stats
- **PF (Power Forward)**: High rebounds, moderate scoring
- **C (Center)**: Highest TRB, BLK, lower 3P%

---

## 🔧 Customization Tips

### Menambah Kategori Baru
1. Buat analyzer di `src/application/analyzers/`
2. Implement `IStatisticsAnalyzer` interface
3. Buat visualizer di `src/infrastructure/visualization/`
4. Implement `IChartVisualizer` interface
5. Register di `analyzer.py`

### Modifikasi Filters
Edit di masing-masing analyzer:
```python
# Example: Change minimum minutes filter
qualified_players = data[data['MP'] >= 15.0]  # Change from 10 to 15
```

### Ubah Chart Style
Edit di masing-masing visualizer:
```python
# Change color palette
self._color_palette = sns.color_palette(\"rocket\", 10)

# Change figure size
plt.rcParams['figure.figsize'] = (16, 8)
```

---

## 📖 References

- **NBA Stats**: [stats.nba.com](https://stats.nba.com)
- **Basketball Reference**: [basketball-reference.com](https://www.basketball-reference.com)
- **Clean Architecture**: Robert C. Martin (Uncle Bob)
- **Visualization**: Matplotlib & Seaborn documentation

---

**Created with ❤️ for NBA Data Analysis**
"