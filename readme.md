# NBA 2020 Data Analysis System

## 📊 Overview

Sistem analisis data NBA 2020 dengan **Clean Architecture** dan **Object-Oriented Programming (OOP)**. Sistem ini melakukan data cleaning, analisis statistik, dan visualisasi data dalam 4 kategori utama.

## 🏗️ Architecture

Proyek ini menggunakan **Clean Architecture** dengan pembagian layer sebagai berikut:

```
/app/
├── rawData/                    # Data mentah (raw)
│   └── 3. NBA_2020.csv
├── finalData/                  # Data yang sudah dibersihkan
│   └── 3. NBA_2020.csv
├── output/                     # Hasil visualisasi (charts)
│   ├── 1_offensive_*.png
│   ├── 2_defensive_*.png
│   ├── 3_playmaking_*.png
│   └── 4_utility_*.png
├── src/
│   ├── domain/                 # Domain layer (business logic)
│   │   ├── entities.py         # Entity classes
│   │   ├── repositories.py     # Repository interfaces
│   │   ├── analyzers.py        # Analyzer interfaces
│   │   └── visualizers.py      # Visualizer interfaces
│   ├── application/            # Application layer (use cases)
│   │   ├── data_cleaner.py     # Data cleaning service
│   │   └── analyzers/
│   │       ├── offensive_analyzer.py
│   │       ├── defensive_analyzer.py
│   │       ├── playmaking_analyzer.py
│   │       └── utility_analyzer.py
│   └── infrastructure/         # Infrastructure layer (implementation)
│       ├── data/
│       │   └── csv_repository.py  # CSV data access
│       └── visualization/
│           ├── offensive_visualizer.py
│           ├── defensive_visualizer.py
│           ├── playmaking_visualizer.py
│           └── utility_visualizer.py
├── cleaner.py                  # Script untuk data cleaning
├── analyzer.py                 # Script untuk analisis & visualisasi
├── main.py                     # Main entry point (pipeline lengkap)
├── requirements.txt            # Python dependencies
└── README.md
```

## 📋 4 Kategori Analisis

### 1. **Offensive Statistics (Scoring & Efficiency)**
**Deskripsi:** Menganalisis kemampuan penyerangan dan efisiensi pemain dalam mencetak poin.

**Kolom yang digunakan:**
- `PTS` - Points per game
- `FG%` - Field goal percentage
- `3P%` - 3-point percentage
- `FT%` - Free throw percentage
- `eFG%` - Effective field goal percentage

**Visualisasi:**
- Bar chart: Top 10 pemain dengan PTS tertinggi
- Scatter plot: Hubungan antara PTS dan eFG% (bubble size = minutes played)

---

### 2. **Defensive Statistics (Rebounding & Defense)**
**Deskripsi:** Menganalisis kontribusi pemain dalam rebound dan pertahanan.

**Kolom yang digunakan:**
- `TRB` - Total rebounds per game
- `ORB` - Offensive rebounds
- `DRB` - Defensive rebounds
- `BLK` - Blocks per game
- `STL` - Steals per game

**Visualisasi:**
- Bar chart: Top 10 rebounders dengan breakdown ORB/DRB
- Radar chart: Perbandingan statistik defensif untuk top 5 centers

---

### 3. **Playmaking Statistics (Assist & Ball Handling)**
**Deskripsi:** Menganalisis kemampuan pemain dalam menciptakan peluang dan ball handling.

**Kolom yang digunakan:**
- `AST` - Assists per game
- `TOV` - Turnovers per game
- `MP` - Minutes per game
- `AST/TOV Ratio` - Efficiency metric (calculated)

**Visualisasi:**
- Bar chart: Top 10 assist leaders
- Scatter plot: AST vs TOV untuk melihat playmaker efisien (dengan ideal ratio line 2:1)

---

### 4. **Utility Statistics (Usage & Versatility)**
**Deskripsi:** Menganalisis penggunaan pemain dan kontribusi di berbagai aspek.

**Kolom yang digunakan:**
- `MP` - Minutes per game
- `G` - Games played
- `GS` - Games started
- `PF` - Personal fouls
- `Age` - Player age

**Visualisasi:**
- Bar chart: Average minutes played by position
- Heatmap: Korelasi antara MP, G, GS, PTS, dan PF

## 🚀 Installation

### Prerequisites
- Python 3.8+
- pip
- Virtual Environment (venv)

### Setup

```bash
# Install dependencies
pip install -r requirements.txt
```

### Dependencies
- `pandas` - Data manipulation
- `matplotlib` - Data visualization
- `seaborn` - Statistical visualization
- `numpy` - Numerical operations

## 💻 Usage

### Opsi 1: Jalankan Pipeline Lengkap

```bash
python main.py
```

Ini akan menjalankan:
1. Data cleaning (`cleaner.py`)
2. Data analysis & visualization (`analyzer.py`)

### Opsi 2: Jalankan Secara Terpisah

#### Step 1: Data Cleaning
```bash
python cleaner.py
```

Script ini akan:
- Membaca data dari `rawData/3. NBA_2020.csv`
- Mengganti semua nilai kosong (NaN) dengan 0
- Menyimpan hasil ke `finalData/3. NBA_2020.csv`

#### Step 2: Analysis & Visualization
```bash
python analyzer.py
```

Script ini akan:
- Membaca cleaned data dari `finalData/3. NBA_2020.csv`
- Melakukan analisis untuk 4 kategori
- Menghasilkan 8 chart visualisasi di folder `output/`

## 📊 Output Charts

Setelah menjalankan analyzer, Anda akan mendapatkan 8 file chart:

1. `1_offensive_top_scorers.png` - Top 10 scorers bar chart
2. `2_offensive_pts_vs_efg.png` - PTS vs eFG% scatter plot
3. `3_defensive_top_rebounders.png` - Top 10 rebounders with ORB/DRB
4. `4_defensive_centers_radar.png` - Top 5 centers radar chart
5. `5_playmaking_assist_leaders.png` - Top 10 assist leaders
6. `6_playmaking_ast_vs_tov.png` - AST vs TOV scatter plot
7. `7_utility_minutes_by_position.png` - Minutes by position bar chart
8. `8_utility_usage_correlation.png` - Usage correlation heatmap

## 🏛️ Design Principles

### 1. **Clean Architecture**
- **Domain Layer**: Berisi business logic dan interfaces
- **Application Layer**: Berisi use cases dan service logic
- **Infrastructure Layer**: Berisi implementation details (database, visualization)

### 2. **SOLID Principles**
- **Single Responsibility**: Setiap class memiliki satu tanggung jawab
- **Open/Closed**: Open for extension, closed for modification
- **Liskov Substitution**: Implementasi dapat diganti tanpa merusak program
- **Interface Segregation**: Interface yang spesifik dan tidak berlebihan
- **Dependency Inversion**: Depend on abstractions, not concretions

### 3. **Type Hints & Documentation**
- Semua function memiliki type hints lengkap
- Docstring untuk semua class dan method
- Clear parameter dan return type annotations

### 4. **Python Strict Typing**
```python
from typing import List, Dict, Any

def analyze(self, data: pd.DataFrame) -> Dict[str, Any]:
    """Analyze statistics with proper type hints."""
    pass
```

## 🧪 Code Quality Features

✅ **Python Strict Typing** - Type hints di semua function dan method
✅ **Clean Code** - Readable, maintainable, dan well-structured
✅ **OOP Design** - Proper encapsulation, inheritance, dan polymorphism
✅ **Clean Architecture** - Separation of concerns dengan layer pattern
✅ **Documentation** - Comprehensive docstrings dan comments
✅ **Error Handling** - Proper exception handling dan error messages

## 📖 Example Usage in Code

### Data Cleaning
```python
from src.infrastructure.data.csv_repository import CSVPlayerStatsRepository
from src.application.data_cleaner import DataCleanerService

# Dependency injection
repository = CSVPlayerStatsRepository()
cleaner = DataCleanerService(repository)

# Clean data
cleaned_data = cleaner.clean_data(
    "rawData/3. NBA_2020.csv",
    "finalData/3. NBA_2020.csv"
)
```

### Analysis
```python
from src.application.analyzers.offensive_analyzer import OffensiveAnalyzer
from src.infrastructure.visualization.offensive_visualizer import OffensiveVisualizer

# Analyze
analyzer = OffensiveAnalyzer()
results = analyzer.analyze(data)

# Visualize
visualizer = OffensiveVisualizer()
visualizer.visualize(results, "output")
```

## 🔧 Customization

### Menambah Kategori Analisis Baru

1. **Buat Analyzer baru** di `src/application/analyzers/`:
```python
class NewAnalyzer(IStatisticsAnalyzer):
    def analyze(self, data: pd.DataFrame) -> Dict[str, Any]:
        # Your analysis logic
        pass
```

2. **Buat Visualizer baru** di `src/infrastructure/visualization/`:
```python
class NewVisualizer(IChartVisualizer):
    def visualize(self, analysis_result: Dict[str, Any], output_dir: str) -> None:
        # Your visualization logic
        pass
```

3. **Tambahkan ke analyzer.py**:
```python
analyzers = [
    (OffensiveAnalyzer(), OffensiveVisualizer()),
    (NewAnalyzer(), NewVisualizer()),  # Add here
]
```

## 📝 Notes

- Data mentah harus ada di `rawData/3. NBA_2020.csv`
- Semua missing values akan diganti dengan 0
- Charts disimpan dengan resolusi 300 DPI (high quality)
- Minimum playing time filters diterapkan untuk beberapa analisis

## 🤝 Contributing

Untuk menambah fitur atau memperbaiki bug:
1. Ikuti clean architecture pattern yang ada
2. Gunakan type hints dan docstrings
3. Test sebelum commit

## 📄 License

MIT License - Feel free to use and modify!

## 👨‍💻 Author

Created with ❤️ using Clean Architecture principles and OOP best practices.

---

**Happy Analyzing! 🏀📊**
