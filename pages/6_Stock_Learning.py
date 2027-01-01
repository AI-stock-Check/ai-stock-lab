import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle
import streamlit as st
import pandas as pd
import numpy as np

# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Stock Market Academy | Beunta Market AI",
    page_icon="📚",
    layout="wide"
)

# =========================================================
# DESIGN
# =========================================================

st.markdown("""
<style>
.block-container {
    padding-top: 1.2rem;
    padding-bottom: 3rem;
}

.academy-header {
    text-align: center;
    padding: 12px 5px 25px;
}

.academy-title {
    font-size: 34px;
    font-weight: 900;
    letter-spacing: -1px;
}

.academy-subtitle {
    font-size: 14px;
    opacity: .7;
}

.section-title {
    font-size: 21px;
    font-weight: 850;
    margin-top: 15px;
    margin-bottom: 5px;
}

.visual-panel {
    border: 1px solid rgba(128,128,128,.25);
    border-radius: 14px;
    padding: 18px;
    margin: 12px 0 22px;
    background: rgba(128,128,128,.045);
}

.visual-title {
    font-size: 20px;
    font-weight: 850;
    text-align: center;
}

.visual-subtitle {
    font-size: 13px;
    opacity: .7;
    text-align: center;
    margin-bottom: 15px;
}

.visual-note {
    font-size: 12px;
    opacity: .7;
    margin-top: 8px;
}

.module-name {
    text-align: center;
    font-size: 12px;
    font-weight: 750;
    min-height: 36px;
    margin-top: 7px;
}

div[data-testid="stMetric"] {
    text-align: center;
}

div[data-testid="stMetricLabel"] {
    justify-content: center;
    font-weight: 700;
}

div[data-testid="stMetricValue"] {
    justify-content: center;
    font-weight: 850;
}

div.stButton > button {
    border-radius: 9px;
    font-weight: 700;
}

div[data-testid="stProgressBar"] {
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# COURSE DATABASE
# Format:
# title, content, quiz, options, answer, explanation, visual
# =========================================================

def L(title, content, quiz, options, answer, explanation, visual):
    return {
        "title": title,
        "content": content,
        "quiz": quiz,
        "options": options,
        "answer": answer,
        "explanation": explanation,
        "visual": visual
    }


COURSES = [

# =========================================================
# MODULE 1
# =========================================================

{
"title": "📘 MODULE 1 — STOCK MARKET FUNDAMENTALS",
"description": "Memahami dasar pasar saham dan cara kerja investasi.",
"lessons": [

L(
"1.1 — What Is a Stock?",
"""
## Apa itu saham?

Saham adalah bukti kepemilikan sebagian dari sebuah perusahaan.

Ketika membeli saham, investor memiliki bagian kepemilikan sesuai jumlah saham yang dimiliki.

### Contoh kepemilikan

Sebuah perusahaan menerbitkan 1.000.000 lembar saham. Kamu membeli 1.000 lembar.

Persentase kepemilikan:

\\[
\\frac{1.000}{1.000.000}\\times100\\%=0,1\\%
\\]

### Dua sumber potensi keuntungan

**Capital Gain**

Keuntungan dari kenaikan harga saham.

Contoh:
- Harga beli: $100
- Harga jual: $130
- Keuntungan: $30
- Return: 30%

**Dividend**

Pembagian sebagian keuntungan atau kas perusahaan kepada pemegang saham.

### Mengapa harga saham berubah?

- Kinerja perusahaan.
- Pertumbuhan pendapatan dan laba.
- Ekspektasi investor.
- Kondisi ekonomi.
- Suku bunga.
- Persaingan industri.
- Sentimen pasar.

Membeli saham berarti memiliki bagian dari bisnis, bukan sekadar membeli kode ticker.
""",
"Apa dua sumber utama keuntungan dari investasi saham?",
["Capital gain dan dividend", "Inflasi dan pajak", "Utang dan bunga", "Volume dan volatilitas"],
0,
"Capital gain berasal dari kenaikan harga saham, sedangkan dividend merupakan distribusi kepada pemegang saham.",
"ownership"
),

L(
"1.2 — How the Stock Market Works",
"""
## Bagaimana pasar saham bekerja?

Pasar saham adalah tempat saham diperdagangkan melalui bursa efek.

### Contoh bursa

| Negara | Bursa |
|---|---|
| Amerika Serikat | NYSE |
| Amerika Serikat | NASDAQ |
| Indonesia | BEI |
| Jepang | Tokyo Stock Exchange |
| Inggris | London Stock Exchange |

### Bid dan Ask

- **Bid:** harga yang bersedia dibayar pembeli.
- **Ask:** harga yang diminta penjual.
- **Spread:** selisih antara ask dan bid.

Contoh:
- Bid: $99.90
- Ask: $100.00
- Spread: $0.10

### Jenis order

**Market Order:** instruksi membeli atau menjual pada harga terbaik yang tersedia ketika dieksekusi.

**Limit Order:** instruksi membeli atau menjual pada harga tertentu atau lebih baik.

### Market Capitalization

\\[
Market\\ Cap = Share\\ Price \\times Shares\\ Outstanding
\\]

Contoh: harga $50 × 100 juta saham = market cap $5 miliar.
""",
"Apa arti Bid dalam perdagangan saham?",
["Harga yang diminta penjual", "Harga yang bersedia dibayar pembeli", "Nilai aset perusahaan", "Harga penutupan"],
1,
"Bid adalah harga penawaran dari pembeli.",
"bidask"
),

L(
"1.3 — Types of Stocks & Market Cycles",
"""
## Jenis saham

**Growth Stocks:** perusahaan yang diharapkan memiliki pertumbuhan pendapatan atau laba tinggi.

**Value Stocks:** saham yang diperdagangkan pada valuasi yang dianggap rendah dibanding fundamentalnya.

**Dividend Stocks:** perusahaan yang membagikan dividen.

**Blue Chip Stocks:** perusahaan besar dengan bisnis relatif mapan.

### Berdasarkan market cap

- Large Cap: kapitalisasi besar.
- Mid Cap: kapitalisasi menengah.
- Small Cap: kapitalisasi kecil.

Batas kategori dapat berbeda antarindeks dan penyedia data.

## Siklus pasar

- **Bull Market:** tren kenaikan pasar.
- **Correction:** penurunan sekitar 10% dari puncak.
- **Bear Market:** penurunan sekitar 20% atau lebih dari puncak, menurut definisi teknis yang umum.
- **Recovery:** tahap pemulihan setelah penurunan.

Pasar tidak selalu naik. Investor perlu mempunyai strategi untuk menghadapi berbagai kondisi.
""",
"Penurunan indeks sekitar 20% dari puncak biasanya disebut apa?",
["Bull market", "Recovery", "Bear market", "IPO"],
2,
"Bear market secara umum digunakan untuk menggambarkan penurunan sekitar 20% atau lebih dari puncak.",
"marketcycle"
)
]
},

# =========================================================
# MODULE 2
# =========================================================

{
"title": "📊 MODULE 2 — FUNDAMENTAL ANALYSIS",
"description": "Menganalisis kualitas bisnis dan kesehatan keuangan perusahaan.",
"lessons": [

L(
"2.1 — Understanding Financial Statements",
"""
## Tiga laporan keuangan utama

### 1. Income Statement

Menunjukkan pendapatan, biaya, dan keuntungan perusahaan selama periode tertentu.

Contoh:
- Revenue: $1.000 juta
- Cost of Revenue: $400 juta
- Gross Profit: $600 juta
- Operating Expenses: $350 juta
- Operating Income: $250 juta
- Net Income: $180 juta

### 2. Balance Sheet

Menunjukkan posisi keuangan perusahaan pada tanggal tertentu.

\\[
Assets = Liabilities + Equity
\\]

- Assets: aset perusahaan.
- Liabilities: kewajiban atau utang.
- Equity: ekuitas pemegang saham.

### 3. Cash Flow Statement

Menjelaskan pergerakan uang tunai.

- Operating Cash Flow: kas dari operasional.
- Investing Cash Flow: kas dari investasi.
- Financing Cash Flow: kas dari pendanaan.

Ketiganya perlu dibaca bersama. Perusahaan bisa mencatat laba tetapi memiliki arus kas operasional yang lemah.
""",
"Laporan keuangan mana yang menunjukkan aset dan utang perusahaan?",
["Income Statement", "Balance Sheet", "Cash Flow Statement", "Dividend Statement"],
1,
"Balance Sheet menunjukkan aset, liabilitas, dan ekuitas.",
"statements"
),

L(
"2.2 — Revenue, Earnings & Profitability",
"""
## Memahami pertumbuhan perusahaan

**Revenue** adalah pendapatan dari penjualan sebelum dikurangi biaya.

**Net Income** adalah keuntungan bersih setelah biaya, bunga, dan pajak.

### Earnings Per Share

\\[
EPS = \\frac{Net\\ Income - Preferred\\ Dividends}{Weighted\\ Average\\ Shares}
\\]

Contoh: laba bersih $100 juta dan 50 juta saham menghasilkan EPS $2.

### Growth Rate

\\[
Growth = \\frac{Nilai\\ Baru-Nilai\\ Lama}{Nilai\\ Lama}\\times100\\%
\\]

Revenue naik dari $100 juta menjadi $120 juta berarti pertumbuhan 20%.

### Profit Margin

\\[
Net\\ Margin = \\frac{Net\\ Income}{Revenue}\\times100\\%
\\]

Jika revenue $200 juta dan net income $20 juta, net margin adalah 10%.

Investor perlu memeriksa pertumbuhan revenue, EPS, margin, dan potensi dilusi saham.
""",
"Jika revenue $200 juta dan net income $20 juta, berapa Net Profit Margin?",
["2%", "5%", "10%", "20%"],
2,
"20 juta dibagi 200 juta dikali 100% menghasilkan 10%.",
"profit"
),

L(
"2.3 — Financial Ratios & Business Quality",
"""
## Rasio penting dalam fundamental analysis

### P/E

\\[
P/E = \\frac{Share\\ Price}{EPS}
\\]

Harga $100 dan EPS $5 menghasilkan P/E 20 kali.

### ROE

\\[
ROE = \\frac{Net\\ Income}{Average\\ Equity}\\times100\\%
\\]

Mengukur laba relatif terhadap ekuitas.

### ROA

Mengukur kemampuan aset menghasilkan laba.

### Debt to Equity

\\[
D/E = \\frac{Total\\ Debt}{Total\\ Equity}
\\]

Mengukur utang relatif terhadap ekuitas.

### Free Cash Flow

\\[
FCF = Operating\\ Cash\\ Flow - Capital\\ Expenditures
\\]

FCF menunjukkan kas yang tersisa setelah belanja modal.

### Checklist kualitas bisnis

1. Revenue bertumbuh.
2. Profit margin sehat.
3. Arus kas operasional kuat.
4. Utang terkendali.
5. ROE atau ROIC kompetitif.
6. Bisnis memiliki keunggulan kompetitif.

Jangan menggunakan satu rasio saja untuk mengambil keputusan.
""",
"Rasio apa yang mengukur laba bersih dibandingkan ekuitas?",
["P/E", "ROE", "P/B", "D/E"],
1,
"ROE mengukur laba bersih relatif terhadap ekuitas pemegang saham.",
"ratios"
)
]
},

# =========================================================
# MODULE 3
# =========================================================

{
"title": "📈 MODULE 3 — TECHNICAL ANALYSIS",
"description": "Membaca grafik harga, tren, volume, dan indikator teknikal.",
"lessons": [

L(
"3.1 — Candlestick & Price Charts",
"""
## Memahami candlestick

Candlestick menggambarkan pergerakan harga dalam satu periode.

Empat informasi utama:
- Open: harga pembukaan.
- High: harga tertinggi.
- Low: harga terendah.
- Close: harga penutupan.

### Bullish Candle

Close lebih tinggi daripada Open.

### Bearish Candle

Close lebih rendah daripada Open.

### Body dan Wick

- Body: jarak antara Open dan Close.
- Upper wick: rentang menuju High.
- Lower wick: rentang menuju Low.

### Timeframe

Contoh: 1 minute, 5 minutes, 1 hour, daily, weekly, dan monthly.

Pola candlestick seperti Doji, Hammer, Shooting Star, dan Engulfing bukan jaminan harga akan berbalik. Perhatikan konteks tren dan volume.
""",
"Apa yang dimaksud dengan Close pada candlestick?",
["Harga tertinggi", "Harga terendah", "Harga penutupan", "Harga pembukaan"],
2,
"Close adalah harga penutupan pada periode candlestick tersebut.",
"candlestick"
),

L(
"3.2 — Trend, Support & Resistance",
"""
## Memahami arah tren

**Uptrend**
- Higher High.
- Higher Low.

**Downtrend**
- Lower High.
- Lower Low.

**Sideways**
Harga bergerak dalam rentang tanpa tren yang jelas.

### Support

Area harga yang secara historis menarik minat pembeli sehingga penurunan berpotensi tertahan.

### Resistance

Area harga yang secara historis menarik minat penjual sehingga kenaikan berpotensi tertahan.

### Breakout dan Breakdown

Breakout terjadi ketika harga menembus resistance. Breakdown terjadi ketika harga menembus support ke bawah.

Support dan resistance merupakan area, bukan jaminan harga akan berbalik.
""",
"Pola Higher High dan Higher Low biasanya menunjukkan apa?",
["Uptrend", "Downtrend", "Sideways", "Market crash"],
0,
"Higher High dan Higher Low merupakan struktur umum tren naik.",
"trend"
),

L(
"3.3 — Technical Indicators",
"""
## Moving Average

Moving Average menghitung rata-rata harga dalam periode tertentu.

\\[
SMA = \\frac{P_1+P_2+...+P_n}{n}
\\]

EMA memberikan bobot lebih besar pada harga terbaru sehingga lebih responsif daripada SMA.

## RSI

RSI mengukur momentum dalam skala 0 sampai 100.

- Di atas 70: sering disebut overbought.
- Di bawah 30: sering disebut oversold.

Kondisi tersebut bukan sinyal otomatis untuk membeli atau menjual.

## MACD

MACD menggunakan perbedaan dua EMA untuk membaca momentum.

Komponennya:
- MACD Line.
- Signal Line.
- Histogram.

## Bollinger Bands

Menggunakan moving average dan standar deviasi untuk menggambarkan volatilitas.

Indikator adalah alat bantu analisis, bukan mesin prediksi yang selalu benar.
""",
"RSI secara umum menggunakan skala berapa?",
["0–10", "0–50", "0–100", "0–1.000"],
2,
"RSI memiliki skala dari 0 sampai 100.",
"indicators"
)
]
},

# =========================================================
# MODULE 4
# =========================================================

{
"title": "💰 MODULE 4 — STOCK VALUATION",
"description": "Menghitung nilai wajar dan memahami mahal atau murahnya saham.",
"lessons": [

L(
"4.1 — Intrinsic Value & Margin of Safety",
"""
## Apa itu valuation?

Valuation adalah proses memperkirakan nilai ekonomi perusahaan atau saham.

- Market Price: harga yang diperdagangkan di pasar.
- Intrinsic Value: estimasi nilai berdasarkan asumsi fundamental.

### Margin of Safety

\\[
MOS = \\frac{Intrinsic\\ Value-Market\\ Price}{Intrinsic\\ Value}\\times100\\%
\\]

Contoh:
- Intrinsic value: $150.
- Market price: $120.
- Margin of Safety: 20%.

### Mengapa penting?

Estimasi nilai intrinsik tidak pasti. Proyeksi pertumbuhan, margin, suku bunga, dan persaingan dapat berubah.

Margin of Safety memberikan ruang terhadap kesalahan estimasi.

Saham yang turun 50% belum tentu murah. Harga harus dibandingkan dengan nilai bisnisnya.
""",
"Jika intrinsic value $100 dan harga pasar $80, berapa Margin of Safety?",
["10%", "20%", "25%", "50%"],
1,
"(100 - 80) / 100 = 20%.",
"valuation"
),

L(
"4.2 — P/E, PEG & Relative Valuation",
"""
## Price to Earnings Ratio

\\[
P/E = \\frac{Price\\ per\\ Share}{EPS}
\\]

Harga $150 dan EPS $5 menghasilkan P/E 30 kali.

### Trailing P/E

Menggunakan laba historis.

### Forward P/E

Menggunakan estimasi laba masa depan.

### PEG Ratio

\\[
PEG = \\frac{P/E}{Expected\\ Earnings\\ Growth}
\\]

Jika P/E 30 dan estimasi pertumbuhan laba 15%, PEG adalah 2.

### Relative Valuation

Bandingkan metrik seperti P/E, P/B, EV/EBITDA, dan P/S dengan perusahaan sejenis.

P/E rendah tidak otomatis murah. Bisa jadi pasar memperkirakan laba akan turun.
""",
"Forward P/E menggunakan data apa?",
["Laba historis saja", "Estimasi laba masa depan", "Jumlah utang", "Nilai aset tetap"],
1,
"Forward P/E menggunakan proyeksi laba masa depan.",
"pe"
),

L(
"4.3 — Discounted Cash Flow",
"""
## Apa itu DCF?

Discounted Cash Flow memperkirakan nilai perusahaan berdasarkan arus kas masa depan yang didiskontokan ke nilai saat ini.

\\[
PV = \\frac{CF_t}{(1+r)^t}
\\]

Keterangan:
- PV: present value.
- CF: cash flow.
- r: discount rate.
- t: periode.

Contoh:
Arus kas tahun depan $110 dan discount rate 10%.

\\[
PV = \\frac{110}{1.10}=100
\\]

### Komponen DCF

1. Proyeksi Free Cash Flow.
2. Discount Rate.
3. Terminal Value.
4. Present Value.
5. Penyesuaian utang dan kas.

Hasil DCF sangat sensitif terhadap asumsi pertumbuhan dan discount rate. Gunakan beberapa skenario.
""",
"Jika cash flow tahun depan $110 dan discount rate 10%, berapa present value?",
["$90", "$100", "$110", "$121"],
1,
"110 dibagi 1,10 menghasilkan $100.",
"dcf"
)
]
},

# =========================================================
# MODULE 5
# =========================================================

{
"title": "🌎 MODULE 5 — ETFs & INDEX INVESTING",
"description": "Mengenal ETF, indeks, diversifikasi, dan biaya investasi.",
"lessons": [

L(
"5.1 — What Is an ETF?",
"""
## Apa itu ETF?

ETF atau Exchange Traded Fund adalah dana investasi yang unitnya diperdagangkan di bursa seperti saham.

Satu ETF dapat berisi banyak aset.

### Contoh ETF

| Ticker | Fokus |
|---|---|
| VOO | S&P 500 |
| SPYM | S&P 500 |
| QQQM | Nasdaq-100 |
| VXUS | Saham internasional di luar AS |
| SCHD | Saham dividen AS |
| SGOV | Treasury AS jangka sangat pendek |
| GLDM | Emas |

### ETF vs Individual Stocks

Individual stock memberikan eksposur ke satu perusahaan.

ETF dapat memberikan eksposur ke banyak aset sekaligus.

Namun ETF sektor tertentu tetap dapat terkonsentrasi pada satu industri.

Periksa holdings sebelum membeli.
""",
"Apa keuntungan utama broad market ETF?",
["Selalu menghasilkan keuntungan", "Memberikan eksposur ke banyak perusahaan", "Tidak memiliki risiko pasar", "Selalu membayar dividen tinggi"],
1,
"Broad market ETF memberikan eksposur ke banyak perusahaan dalam satu produk.",
"etf"
),

L(
"5.2 — Index Investing & Diversification",
"""
## Apa itu indeks saham?

Indeks adalah ukuran kinerja sekumpulan saham yang mengikuti aturan tertentu.

Contoh:
- S&P 500.
- Nasdaq-100.
- Dow Jones.
- IHSG.

Indeks bukan selalu produk investasi yang bisa dibeli langsung. Investor biasanya menggunakan ETF atau reksa dana indeks.

### Diversifikasi

Diversifikasi berarti menyebarkan investasi ke beberapa aset.

Contoh:
- Saham AS.
- Saham internasional.
- Obligasi.
- Kas.
- Emas.

### Korelasi

Korelasi menggambarkan hubungan pergerakan dua aset.

- Positif: cenderung bergerak searah.
- Negatif: cenderung berlawanan.
- Mendekati nol: hubungan linear relatif rendah.

Memiliki banyak ETF belum tentu semakin terdiversifikasi jika holdings-nya saling tumpang tindih.
""",
"Apa tujuan utama diversifikasi?",
["Menghilangkan seluruh risiko", "Menyebarkan risiko investasi", "Menjamin return 20%", "Menghindari semua koreksi pasar"],
1,
"Diversifikasi menyebarkan eksposur agar risiko tidak terkonsentrasi pada satu aset.",
"diversification"
),

L(
"5.3 — Expense Ratio, AUM & ETF Selection",
"""
## Expense Ratio

Expense Ratio adalah biaya operasional tahunan dana.

Contoh:
- Investasi: $10.000.
- Expense ratio: 0,03%.
- Perkiraan biaya tahunan: $3.

### AUM

Assets Under Management menunjukkan total aset yang dikelola ETF.

### Tracking Error

Mengukur seberapa jauh kinerja ETF menyimpang dari indeks acuannya.

### Bid-Ask Spread

Selisih harga beli dan jual di pasar.

### Checklist memilih ETF

1. Tujuan investasi.
2. Indeks atau aset yang diikuti.
3. Expense ratio.
4. AUM.
5. Likuiditas.
6. Bid-ask spread.
7. Holdings.
8. Tracking difference.
9. Domisili dana.
10. Risiko mata uang.

Harga per unit ETF yang lebih rendah tidak otomatis berarti lebih murah.
""",
"Expense ratio 0,10% pada investasi $10.000 setara biaya tahunan kira-kira berapa?",
["$1", "$10", "$100", "$1.000"],
1,
"$10.000 × 0,001 = $10 per tahun.",
"etfcost"
)
]
},

# =========================================================
# MODULE 6
# =========================================================

{
"title": "💵 MODULE 6 — DIVIDEND INVESTING",
"description": "Memahami dividen, yield, payout ratio, dan reinvestasi.",
"lessons": [

L(
"6.1 — Dividend Fundamentals",
"""
## Apa itu dividend?

Dividend adalah distribusi sebagian keuntungan atau kas perusahaan kepada pemegang saham.

### Dividend Per Share

Jumlah dividen yang dibayarkan untuk setiap saham.

Contoh:
100 saham × $0,50 = $50 sebelum pajak.

### Dividend Yield

\\[
Dividend\\ Yield = \\frac{Annual\\ Dividend}{Share\\ Price}\\times100\\%
\\]

Harga $100 dan dividen tahunan $4 menghasilkan yield 4%.

### Tanggal penting

- Declaration Date: pengumuman dividen.
- Ex-Dividend Date: tanggal penting untuk menentukan hak dividen.
- Record Date: tanggal pencatatan pemegang saham.
- Payment Date: tanggal pembayaran.

Dividen bukan keuntungan gratis. Harga saham dapat menyesuaikan saat memasuki ex-dividend date.
""",
"Jika dividen tahunan $5 dan harga saham $100, berapa dividend yield?",
["2%", "5%", "10%", "20%"],
1,
"5 dibagi 100 dikali 100% menghasilkan 5%.",
"dividend"
),

L(
"6.2 — Payout Ratio & Dividend Growth",
"""
## Dividend Payout Ratio

\\[
Payout\\ Ratio = \\frac{Dividends}{Net\\ Income}\\times100\\%
\\]

Contoh:
- Net income: $100 juta.
- Dividends: $40 juta.
- Payout ratio: 40%.

### Mengapa payout ratio penting?

Payout ratio yang terlalu tinggi dapat membatasi ruang perusahaan untuk ekspansi, membayar utang, dan menghadapi kondisi ekonomi buruk.

### Dividend Growth

Dividend growth adalah pertumbuhan dividen dari waktu ke waktu.

### Dividend Trap

Dividend trap terjadi ketika yield terlihat sangat tinggi akibat harga saham jatuh, sementara kemampuan perusahaan membayar dividen melemah.

### Periksa sebelum membeli

- Free cash flow.
- Payout ratio.
- Utang.
- Stabilitas bisnis.
- Riwayat dividen.
- Prospek laba.
""",
"Perusahaan memiliki net income $200 juta dan membayar dividen $100 juta. Berapa payout ratio?",
["25%", "40%", "50%", "100%"],
2,
"100 juta dibagi 200 juta dikali 100% menghasilkan 50%.",
"payout"
),

L(
"6.3 — Dividend Reinvestment & Total Return",
"""
## Apa itu DRIP?

Dividend Reinvestment Plan adalah mekanisme menggunakan dividen untuk membeli kembali saham atau unit dana.

### Contoh compounding

\\[
FV = PV(1+r)^n
\\]

Modal awal $10.000, return hipotetis 8% per tahun, dan periode 10 tahun:

\\[
FV = 10.000(1,08)^{10}
\\]

Nilai akhir sekitar $21.589.

Ini ilustrasi matematis, bukan prediksi return.

### Total Return

Total return memperhitungkan:
- Perubahan harga aset.
- Dividen atau distribusi.
- Reinvestasi distribusi jika digunakan dalam perhitungan.

Yield 7% belum tentu lebih baik daripada yield 2%. Perubahan harga juga memengaruhi hasil total.
""",
"Apa arti DRIP?",
["Menjual saham setiap bulan", "Menggunakan dividen untuk membeli kembali saham", "Menghitung utang perusahaan", "Menghindari seluruh pajak"],
1,
"DRIP adalah reinvestasi dividen untuk menambah kepemilikan investasi.",
"compounding"
)
]
},

# =========================================================
# MODULE 7
# =========================================================

{
"title": "🛡️ MODULE 7 — RISK MANAGEMENT",
"description": "Mengelola risiko, volatilitas, drawdown, dan ukuran posisi.",
"lessons": [

L(
"7.1 — Investment Risk & Volatility",
"""
## Apa itu risiko investasi?

Risiko adalah kemungkinan hasil aktual berbeda dari yang diharapkan, termasuk kehilangan modal.

### Jenis risiko

**Market Risk:** risiko penurunan pasar secara umum.

**Company Risk:** risiko yang berasal dari bisnis perusahaan.

**Liquidity Risk:** kesulitan menjual aset pada harga wajar.

**Currency Risk:** perubahan nilai tukar.

**Interest Rate Risk:** perubahan suku bunga terhadap nilai investasi.

**Concentration Risk:** terlalu banyak modal pada satu aset atau sektor.

### Volatility

Volatilitas menggambarkan besarnya fluktuasi harga.

Standard deviation adalah salah satu ukuran statistik untuk mengukur penyebaran return.

Volatilitas bukan satu-satunya ukuran risiko. Risiko kehilangan modal secara permanen juga penting.
""",
"Risiko akibat terlalu banyak modal pada satu saham disebut apa?",
["Currency risk", "Concentration risk", "Interest rate risk", "Liquidity premium"],
1,
"Concentration risk muncul saat portofolio terlalu bergantung pada aset atau sektor tertentu.",
"risk"
),

L(
"7.2 — Drawdown & Position Sizing",
"""
## Maximum Drawdown

\\[
Drawdown = \\frac{Current\\ Value-Peak\\ Value}{Peak\\ Value}\\times100\\%
\\]

Contoh:
- Portfolio peak: $100.000.
- Nilai terendah: $70.000.
- Drawdown: -30%.

### Kerugian dan pemulihan

| Kerugian | Return untuk pulih |
|---:|---:|
| -10% | +11,1% |
| -20% | +25% |
| -30% | +42,9% |
| -40% | +66,7% |
| -50% | +100% |

### Position Sizing

Position sizing menentukan berapa besar modal yang dialokasikan ke investasi.

Contoh:
Portofolio $50.000 dengan alokasi 5% berarti posisi $2.500.

Hindari konsentrasi berlebihan dan sesuaikan posisi dengan risiko investasi.
""",
"Jika portofolio turun 50%, berapa return yang diperlukan untuk kembali ke nilai awal?",
["25%", "50%", "75%", "100%"],
3,
"Nilai $100 turun menjadi $50. Untuk kembali ke $100 dibutuhkan kenaikan 100%.",
"drawdown"
),

L(
"7.3 — Asset Allocation & Rebalancing",
"""
## Asset Allocation

Asset allocation adalah pembagian modal ke berbagai kelas aset.

Contoh:
- Saham: 60%.
- Obligasi: 30%.
- Kas: 10%.

### Mengapa alokasi penting?

Tujuan, jangka waktu, dan toleransi risiko setiap investor berbeda.

### Rebalancing

Rebalancing adalah mengembalikan alokasi portofolio ke target.

Jika saham naik sehingga porsinya menjadi 75%, investor dapat mengevaluasi apakah perlu menyesuaikan kembali alokasi.

### Metode rebalancing

1. Berdasarkan kalender.
2. Berdasarkan batas penyimpangan.
3. Menggunakan kontribusi baru.

Dana darurat sebaiknya dipisahkan dari investasi berisiko.
""",
"Apa tujuan rebalancing?",
["Menggandakan return", "Mengembalikan alokasi ke target", "Menghilangkan pajak", "Menghindari semua kerugian"],
1,
"Rebalancing membantu menjaga alokasi aset sesuai rencana.",
"allocation"
)
]
},

# =========================================================
# MODULE 8
# =========================================================

{
"title": "🧠 MODULE 8 — INVESTOR PSYCHOLOGY",
"description": "Memahami emosi dan bias perilaku saat mengambil keputusan investasi.",
"lessons": [

L(
"8.1 — Fear, Greed & FOMO",
"""
## Psikologi pasar

Harga saham dipengaruhi fundamental dan perilaku investor.

**Fear:** ketakutan dapat mendorong investor menjual karena khawatir harga terus turun.

**Greed:** keserakahan dapat mendorong pengambilan risiko berlebihan.

**FOMO:** rasa takut tertinggal peluang.

Contoh: saham naik 30% dalam beberapa hari lalu investor membeli hanya karena melihat orang lain untung.

**Herd Mentality:** mengikuti mayoritas tanpa analisis sendiri.

### Cara mengendalikan emosi

1. Buat rencana sebelum membeli.
2. Tentukan alasan kepemilikan.
3. Tetapkan batas alokasi.
4. Hindari keputusan impulsif.
5. Evaluasi berdasarkan data.
""",
"Membeli saham hanya karena semua orang membicarakannya disebut apa?",
["Value investing", "FOMO", "Rebalancing", "Dividend growth"],
1,
"FOMO adalah rasa takut tertinggal peluang yang dapat mendorong keputusan impulsif.",
"emotion"
),

L(
"8.2 — Behavioral Biases",
"""
## Bias perilaku investor

**Loss Aversion:** kerugian terasa lebih menyakitkan dibanding kesenangan dari keuntungan setara.

**Confirmation Bias:** hanya mencari informasi yang mendukung pendapat sendiri.

**Anchoring Bias:** terlalu terpaku pada satu angka, seperti harga beli atau ATH.

**Recency Bias:** menganggap kondisi terbaru akan terus berlangsung.

**Overconfidence:** terlalu yakin pada kemampuan memprediksi pasar.

### Cara mengurangi bias

- Tulis alasan membeli.
- Cari bukti yang bertentangan.
- Gunakan skenario alternatif.
- Evaluasi hasil secara objektif.
- Pisahkan opini dari data.

Harga beli pribadi tidak menentukan nilai wajar perusahaan.
""",
"Terlalu terpaku pada harga beli sendiri merupakan contoh bias apa?",
["Anchoring bias", "FOMO", "Rebalancing", "Compound interest"],
0,
"Anchoring bias adalah kecenderungan terlalu terpaku pada angka atau informasi awal.",
"bias"
),

L(
"8.3 — Building Investor Discipline",
"""
## Membangun disiplin investasi

Investor disiplin tidak harus selalu benar memprediksi pasar. Yang penting memiliki proses konsisten.

### Investment Policy Statement

IPS adalah dokumen pedoman investasi pribadi.

Isinya dapat mencakup:
- Tujuan investasi.
- Jangka waktu.
- Target alokasi.
- Batas risiko.
- Kebutuhan likuiditas.
- Aturan rebalancing.
- Kondisi menjual.

### Investment Journal

Catat setiap keputusan:
- Mengapa membeli?
- Berapa harga beli?
- Apa risiko utamanya?
- Berapa horizon investasi?
- Kapan evaluasi?

Review berkala membantu memeriksa apakah alasan kepemilikan masih berlaku.
""",
"Apa fungsi utama Investment Policy Statement?",
["Menjamin keuntungan", "Membuat aturan dan tujuan investasi", "Memprediksi harga harian", "Menghilangkan volatilitas"],
1,
"IPS membantu investor memiliki pedoman yang konsisten.",
"discipline"
)
]
},

# =========================================================
# MODULE 9
# =========================================================

{
"title": "🚀 MODULE 9 — INVESTMENT STRATEGIES",
"description": "Mengenal berbagai pendekatan investasi dan cara menggunakannya.",
"lessons": [

L(
"9.1 — Buy and Hold, DCA & Lump Sum",
"""
## Buy and Hold

Membeli aset dan memegangnya dalam jangka panjang selama alasan investasi tetap berlaku.

## Dollar Cost Averaging

DCA menginvestasikan jumlah uang tetap secara berkala.

Contoh: $500 setiap bulan.

Kelebihan:
- Membentuk disiplin.
- Mengurangi ketergantungan pada satu titik pembelian.

Kekurangan:
- Tidak menjamin harga beli lebih murah.
- Jika pasar terus naik, sebagian modal mungkin terlambat diinvestasikan.

## Lump Sum

Menginvestasikan modal sekaligus.

Kelebihan: seluruh modal langsung mendapatkan eksposur pasar.

Risiko: pembelian sebelum penurunan dapat menimbulkan kerugian awal lebih besar.

Pilih metode berdasarkan kondisi keuangan, horizon, dan toleransi risiko.
""",
"Apa arti DCA?",
["Membeli semua aset sekaligus", "Menginvestasikan jumlah tetap secara berkala", "Menjual aset setiap bulan", "Menghitung nilai perusahaan"],
1,
"DCA adalah investasi berkala dengan nominal yang telah ditentukan.",
"strategy"
),

L(
"9.2 — Value, Growth & Momentum Investing",
"""
## Value Investing

Mencari perusahaan yang harga pasarnya dianggap lebih rendah daripada estimasi nilai intrinsik.

Fokus:
- Fundamental.
- Valuasi.
- Margin of Safety.
- Kualitas bisnis.

## Growth Investing

Berfokus pada perusahaan dengan potensi pertumbuhan pendapatan dan laba tinggi.

Fokus:
- Revenue growth.
- EPS growth.
- Ukuran pasar.
- Keunggulan kompetitif.

## Momentum Investing

Menggunakan kekuatan tren harga sebagai dasar strategi.

Fokus:
- Relative strength.
- Tren harga.
- Volume.
- Breakout.
- Manajemen risiko.

Setiap strategi memiliki risiko dan aturan yang berbeda.
""",
"Strategi yang berfokus pada tren dan kekuatan pergerakan harga disebut apa?",
["Value investing", "Momentum investing", "Dividend investing", "Index investing"],
1,
"Momentum investing memanfaatkan tren dan kekuatan pergerakan harga.",
"strategies"
),

L(
"9.3 — Economic Indicators & Market Cycles",
"""
## Faktor ekonomi yang memengaruhi saham

**Interest Rates:** memengaruhi biaya pinjaman dan valuasi.

**Inflation:** memengaruhi biaya produksi dan daya beli konsumen.

**GDP Growth:** menggambarkan aktivitas ekonomi.

**Employment Data:** membantu melihat kondisi pasar tenaga kerja.

**Federal Reserve:** kebijakan moneter AS dapat memengaruhi Treasury yields, dolar, dan valuasi saham.

### Earnings Season

Perusahaan melaporkan kinerja keuangan secara berkala.

Investor memperhatikan:
- Actual earnings.
- Revenue.
- Guidance.
- Analyst expectations.

Harga saham dapat turun meskipun laba naik jika hasilnya di bawah ekspektasi pasar.
""",
"Apa yang biasanya dilakukan investor saat earnings season?",
["Mengabaikan laporan perusahaan", "Menganalisis hasil dan guidance perusahaan", "Hanya melihat harga emas", "Menghitung jumlah pemegang saham"],
1,
"Earnings season adalah periode penting untuk mengevaluasi kinerja dan prospek perusahaan.",
"economy"
)
]
},

# =========================================================
# MODULE 10
# =========================================================

{
"title": "📖 MODULE 10 — FINANCIAL GLOSSARY",
"description": "Kamus istilah penting dalam dunia investasi.",
"lessons": [

L(
"10.1 — Stock Market Terms",
"""
## Istilah pasar saham

| Istilah | Arti |
|---|---|
| Ticker | Kode perdagangan saham atau ETF |
| IPO | Penawaran saham perdana |
| ATH | All-Time High |
| ATL | All-Time Low |
| Bid | Harga penawaran pembeli |
| Ask | Harga permintaan penjual |
| Spread | Selisih bid dan ask |
| Volume | Jumlah unit diperdagangkan |
| Liquidity | Kemudahan transaksi |
| Market Cap | Kapitalisasi pasar |
| Float | Saham yang tersedia diperdagangkan |
| Shares Outstanding | Total saham beredar |
| Dilution | Bertambahnya jumlah saham |
| Volatility | Besarnya fluktuasi harga |
| Drawdown | Penurunan dari puncak |

ATH tidak otomatis berarti saham harus dijual.
""",
"Apa arti ATH?",
["Average Trading Hours", "All-Time High", "Annual Total Holdings", "Asset Trading History"],
1,
"ATH adalah harga tertinggi sepanjang sejarah perdagangan.",
"glossary"
),

L(
"10.2 — Financial & Valuation Terms",
"""
## Istilah fundamental dan valuasi

| Istilah | Arti |
|---|---|
| Revenue | Pendapatan |
| Gross Profit | Laba kotor |
| Operating Income | Laba operasional |
| Net Income | Laba bersih |
| EPS | Earnings Per Share |
| P/E | Price-to-Earnings |
| Forward P/E | P/E berdasarkan estimasi laba |
| P/B | Price-to-Book |
| PEG | P/E dibanding pertumbuhan laba |
| ROE | Return on Equity |
| ROA | Return on Assets |
| ROIC | Return on Invested Capital |
| FCF | Free Cash Flow |
| DCF | Discounted Cash Flow |
| CAGR | Compound Annual Growth Rate |
| EBITDA | Earnings Before Interest, Taxes, Depreciation and Amortization |

### Istilah return

- Capital Gain: keuntungan kenaikan harga.
- Dividend Yield: rasio dividen terhadap harga.
- Total Return: perubahan harga dan distribusi.
- Compounding: pertumbuhan hasil yang diinvestasikan kembali.
""",
"Apa kepanjangan CAGR?",
["Capital Asset Growth Rate", "Compound Annual Growth Rate", "Current Annual Gain Ratio", "Corporate Annual Growth Return"],
1,
"CAGR adalah Compound Annual Growth Rate.",
"financialterms"
),

L(
"10.3 — Portfolio & Investment Terms",
"""
## Istilah manajemen portofolio

| Istilah | Arti |
|---|---|
| Portfolio | Kumpulan aset investasi |
| Asset Allocation | Pembagian modal antar kelas aset |
| Diversification | Penyebaran investasi |
| Rebalancing | Mengembalikan alokasi ke target |
| Position Sizing | Menentukan ukuran posisi |
| Risk Tolerance | Kesediaan menerima risiko |
| Time Horizon | Jangka waktu investasi |
| Emergency Fund | Dana darurat |
| DCA | Dollar Cost Averaging |
| Lump Sum | Investasi sekaligus |
| Buy and Hold | Membeli dan memegang jangka panjang |
| DRIP | Dividend Reinvestment Plan |
| Benchmark | Tolok ukur kinerja |
| Correlation | Hubungan pergerakan aset |
| Hedging | Strategi mengurangi risiko tertentu |

Contoh asset allocation:
- 60% saham.
- 30% obligasi.
- 10% kas.

Portofolio perlu disesuaikan dengan tujuan, horizon, dan toleransi risiko.
""",
"Apa istilah untuk membagi modal ke saham, obligasi, dan kas?",
["Asset Allocation", "Market Timing", "Stock Splitting", "Short Selling"],
0,
"Asset allocation adalah pembagian investasi ke berbagai kelas aset.",
"portfolioterms"
)
]
}
]


# =========================================================
# VISUAL ENGINE
# All charts use illustrative sample data.
# =========================================================

def render_visual(lesson):

    kind = lesson["visual"]

    st.markdown(
        f"""
        <div class="visual-panel">
            <div class="visual-title">📊 {lesson['title'].split('—')[-1].strip()}</div>
            <div class="visual-subtitle">
                Interactive learning illustration
            </div>
        """,
        unsafe_allow_html=True
    )

    # -----------------------------------------------------
    # 1. OWNERSHIP
    # -----------------------------------------------------

    if kind == "ownership":

        cols = st.columns(4)
        items = [
            ("🏢", "COMPANY", "Menerbitkan saham"),
            ("📊", "SHARES", "Kepemilikan dibagi"),
            ("👤", "INVESTOR", "Membeli saham"),
            ("💰", "OWNERSHIP", "Memiliki bagian bisnis")
        ]

        for col, item in zip(cols, items):
            with col:
                st.metric(item[1], item[0])
                st.caption(item[2])

        st.bar_chart(
            pd.DataFrame({
                "Investor": [0.1],
                "Other shareholders": [99.9]
            }, index=["Ownership (%)"]),
            y_label="Persentase kepemilikan",
            height=220
        )

    # -----------------------------------------------------
    # 2. BID ASK
    # -----------------------------------------------------

    elif kind == "bidask":

        a, b, c = st.columns(3)
        a.metric("BID", "$99.90")
        b.metric("ASK", "$100.00")
        c.metric("SPREAD", "$0.10")

        st.bar_chart(
            pd.DataFrame({
                "Bid": [99.90],
                "Ask": [100.00]
            }, index=["Illustrative price"]),
            height=240
        )

    # -----------------------------------------------------
    # 3. MARKET CYCLE
    # -----------------------------------------------------

    elif kind == "marketcycle":

        x = np.arange(40)
        prices = np.concatenate([
            np.linspace(100, 130, 10),
            np.linspace(130, 116, 8),
            np.linspace(116, 85, 10),
            np.linspace(85, 108, 12)
        ])

        st.line_chart(
            pd.DataFrame({"Illustrative Market": prices}, index=x),
            height=260
        )

        st.caption("Bull market → Correction → Bear market → Recovery")

    # -----------------------------------------------------
    # 4. FINANCIAL STATEMENTS
    # -----------------------------------------------------

    elif kind == "statements":

        cols = st.columns(3)

        data = [
            ("INCOME", "Revenue & Profit"),
            ("BALANCE", "Assets & Liabilities"),
            ("CASH FLOW", "Cash In & Out")
        ]

        for col, item in zip(cols, data):
            with col:
                st.metric(item[0], "REPORT")
                st.caption(item[1])

        st.bar_chart(
            pd.DataFrame({
                "Value": [1000, 600, 250, 180]
            }, index=["Revenue", "Gross Profit", "Operating Income", "Net Income"]),
            height=250
        )

    # -----------------------------------------------------
    # 5. PROFIT
    # -----------------------------------------------------

    elif kind == "profit":

        st.bar_chart(
            pd.DataFrame({
                "Amount": [200, 20]
            }, index=["Revenue", "Net Income"]),
            height=250
        )

        st.metric("Net Profit Margin", "10%")

    # -----------------------------------------------------
    # 6. RATIOS
    # -----------------------------------------------------

    elif kind == "ratios":

        cols = st.columns(4)

        for col, name, value in zip(
            cols,
            ["P/E", "ROE", "D/E", "FCF"],
            ["20x", "15%", "0.5x", "$500M"]
        ):
            with col:
                st.metric(name, value)

        st.bar_chart(
            pd.DataFrame({
                "Illustrative Ratio": [20, 15, 0.5, 10]
            }, index=["P/E", "ROE", "D/E", "FCF Index"]),
            height=240
        )

    # -----------------------------------------------------
    # 7. CANDLESTICK
    # -----------------------------------------------------

    elif kind == "candlestick":

        candle_data = pd.DataFrame({
            "Open": [100, 104, 102, 108, 110],
            "High": [106, 109, 110, 113, 115],
            "Low": [98, 101, 100, 106, 107],
            "Close": [104, 102, 108, 110, 108]
        }, index=["Day 1", "Day 2", "Day 3", "Day 4", "Day 5"])

        st.dataframe(candle_data, use_container_width=True)

        st.line_chart(
            candle_data[["Open", "Close"]],
            height=230
        )

        st.caption("Contoh data OHLC. Perhatikan hubungan Open, High, Low, dan Close.")

    # -----------------------------------------------------
    # 8. TREND
    # -----------------------------------------------------

    elif kind == "trend":

        x = np.arange(20)

        st.line_chart(
            pd.DataFrame({
                "Uptrend": np.linspace(50, 90, 20),
                "Downtrend": np.linspace(100, 60, 20),
                "Sideways": 75 + np.sin(x) * 3
            }, index=x),
            height=270
        )

        st.caption("Contoh ilustrasi tiga kondisi tren harga.")

    # -----------------------------------------------------
    # 9. TECHNICAL INDICATORS
    # -----------------------------------------------------

    elif kind == "indicators":

        x = np.arange(60)
        price = 100 + np.cumsum(np.sin(x / 4) * 1.3 + 0.25)

        price_series = pd.Series(price)

        sma = price_series.rolling(10).mean()
        ema = price_series.ewm(span=10, adjust=False).mean()

        st.markdown("#### 1. Moving Average — SMA & EMA")

        st.line_chart(
            pd.DataFrame({
                "Price": price_series,
                "SMA 10": sma,
                "EMA 10": ema
            }),
            height=240
        )

        st.markdown("#### 2. Relative Strength Index — RSI")

        rsi = 50 + np.sin(x / 5) * 25

        st.line_chart(
            pd.DataFrame({
                "RSI": rsi,
                "Overbought 70": np.full(60, 70),
                "Oversold 30": np.full(60, 30)
            }),
            height=220
        )

        st.markdown("#### 3. MACD")

        macd = np.sin(x / 6) * 3
        signal = pd.Series(macd).ewm(span=9, adjust=False).mean()

        st.line_chart(
            pd.DataFrame({
                "MACD": macd,
                "Signal": signal
            }),
            height=220
        )

        st.bar_chart(
            pd.DataFrame({
                "Histogram": macd - signal
            }),
            height=150
        )

        st.markdown("#### 4. Bollinger Bands")

        middle = price_series.rolling(10).mean()
        std = price_series.rolling(10).std()

        st.line_chart(
            pd.DataFrame({
                "Price": price_series,
                "Upper Band": middle + 2 * std,
                "Middle Band": middle,
                "Lower Band": middle - 2 * std
            }),
            height=240
        )

    # -----------------------------------------------------
    # 10. VALUATION
    # -----------------------------------------------------

    elif kind == "valuation":

        a, b, c = st.columns(3)
        a.metric("Intrinsic Value", "$100")
        b.metric("Market Price", "$80")
        c.metric("Margin of Safety", "20%")

        st.bar_chart(
            pd.DataFrame({
                "Value": [100, 80]
            }, index=["Intrinsic Value", "Market Price"]),
            height=230
        )

    # -----------------------------------------------------
    # 11. P/E
    # -----------------------------------------------------

    elif kind == "pe":

        cols = st.columns(3)
        cols[0].metric("Share Price", "$150")
        cols[1].metric("EPS", "$5")
        cols[2].metric("P/E", "30x")

        st.bar_chart(
            pd.DataFrame({
                "Value": [150, 5, 30]
            }, index=["Price", "EPS", "P/E"]),
            height=220
        )

    # -----------------------------------------------------
    # 12. DCF
    # -----------------------------------------------------

    elif kind == "dcf":

        cols = st.columns(3)
        cols[0].metric("Future Cash Flow", "$110")
        cols[1].metric("Discount Rate", "10%")
        cols[2].metric("Present Value", "$100")

        st.bar_chart(
            pd.DataFrame({
                "Value": [110, 100]
            }, index=["Future Cash Flow", "Present Value"]),
            height=230
        )

    # -----------------------------------------------------
    # 13. ETF
    # -----------------------------------------------------

    elif kind == "etf":

        st.markdown("#### Contoh komposisi ETF")

        st.bar_chart(
            pd.DataFrame({
                "Allocation": [35, 25, 20, 12, 8]
            }, index=["Company A", "Company B", "Company C", "Company D", "Others"]),
            height=250
        )

        st.caption("Ilustrasi komposisi portofolio ETF, bukan holdings ETF tertentu.")

    # -----------------------------------------------------
    # 14. DIVERSIFICATION
    # -----------------------------------------------------

    elif kind == "diversification":

        st.bar_chart(
            pd.DataFrame({
                "Allocation": [40, 25, 20, 10, 5]
            }, index=["US Stocks", "International", "Bonds", "Cash", "Gold"]),
            height=250
        )

    # -----------------------------------------------------
    # 15. ETF COST
    # -----------------------------------------------------

    elif kind == "etfcost":

        st.metric("Investment", "$10,000")

        cols = st.columns(3)
        cols[0].metric("Expense Ratio", "0.10%")
        cols[1].metric("Annual Cost", "$10")
        cols[2].metric("AUM", "$1B")

        st.bar_chart(
            pd.DataFrame({
                "Annual Cost": [3, 10, 50, 100]
            }, index=["0.03%", "0.10%", "0.50%", "1.00%"]),
            height=230
        )

    # -----------------------------------------------------
    # 16. DIVIDEND
    # -----------------------------------------------------

    elif kind == "dividend":

        cols = st.columns(4)

        for col, title, value in zip(
            cols,
            ["Declaration", "Ex-Date", "Record Date", "Payment"],
            ["Announced", "Eligibility", "Recorded", "Paid"]
        ):
            with col:
                st.metric(title, value)

        st.markdown("**Dividend Yield Calculation**")

        st.metric("Annual Dividend", "$5")
        st.metric("Share Price", "$100")
        st.metric("Dividend Yield", "5%")

    # -----------------------------------------------------
    # 17. PAYOUT
    # -----------------------------------------------------

    elif kind == "payout":

        st.bar_chart(
            pd.DataFrame({
                "Amount": [200, 100, 100]
            }, index=["Net Income", "Dividend", "Retained Earnings"]),
            height=250
        )

        st.metric("Payout Ratio", "50%")

    # -----------------------------------------------------
    # 18. COMPOUNDING
    # -----------------------------------------------------

    elif kind == "compounding":

        years = np.arange(0, 21)

        value = 10000 * (1.08 ** years)

        st.line_chart(
            pd.DataFrame({
                "Investment Value": value
            }, index=years),
            height=260
        )

        st.caption("Ilustrasi modal $10.000 dengan return hipotetis 8% per tahun.")

    # -----------------------------------------------------
    # 19. RISK
    # -----------------------------------------------------

    elif kind == "risk":

        st.bar_chart(
            pd.DataFrame({
                "Risk Exposure": [80, 65, 45, 35]
            }, index=["Market Risk", "Company Risk", "Currency Risk", "Liquidity Risk"]),
            height=250
        )

        st.caption("Angka hanya ilustrasi, bukan pengukuran risiko aktual.")

    # -----------------------------------------------------
    # 20. DRAWDOWN
    # -----------------------------------------------------

    elif kind == "drawdown":

        st.bar_chart(
            pd.DataFrame({
                "Loss": [10, 20, 30, 40, 50],
                "Recovery Needed": [11.1, 25, 42.9, 66.7, 100]
            }, index=["-10%", "-20%", "-30%", "-40%", "-50%"]),
            height=260
        )

    # -----------------------------------------------------
    # 21. ALLOCATION
    # -----------------------------------------------------

    elif kind == "allocation":

        st.bar_chart(
            pd.DataFrame({
                "Target": [60, 30, 10],
                "After Market Move": [75, 20, 5]
            }, index=["Stocks", "Bonds", "Cash"]),
            height=250
        )

    # -----------------------------------------------------
    # 22. EMOTION
    # -----------------------------------------------------

    elif kind == "emotion":

        cols = st.columns(4)

        items = [
            ("😨", "FEAR"),
            ("😐", "UNCERTAINTY"),
            ("🤑", "GREED"),
            ("🏃", "FOMO")
        ]

        for col, item in zip(cols, items):
            with col:
                st.metric(item[1], item[0])

        st.caption("Emosi dapat memengaruhi keputusan beli dan jual.")

    # -----------------------------------------------------
    # 23. BIAS
    # -----------------------------------------------------

    elif kind == "bias":

        st.bar_chart(
            pd.DataFrame({
                "Examples": [1, 1, 1, 1]
            }, index=["Anchoring", "Confirmation", "Recency", "Overconfidence"]),
            height=240
        )

    # -----------------------------------------------------
    # 24. DISCIPLINE
    # -----------------------------------------------------

    elif kind == "discipline":

        cols = st.columns(4)

        items = [
            ("1", "GOALS"),
            ("2", "PLAN"),
            ("3", "JOURNAL"),
            ("4", "REVIEW")
        ]

        for col, item in zip(cols, items):
            with col:
                st.metric(item[1], item[0])

    # -----------------------------------------------------
    # 25. STRATEGY
    # -----------------------------------------------------

    elif kind == "strategy":

        st.bar_chart(
            pd.DataFrame({
                "Method": [500, 500, 500, 500]
            }, index=["Month 1", "Month 2", "Month 3", "Month 4"]),
            height=230
        )

        st.caption("Ilustrasi investasi DCA dengan nominal tetap.")

    # -----------------------------------------------------
    # 26. STRATEGIES
    # -----------------------------------------------------

    elif kind == "strategies":

        cols = st.columns(3)

        cols[0].metric("VALUE", "Valuation")
        cols[1].metric("GROWTH", "Business")
        cols[2].metric("MOMENTUM", "Price Trend")

    # -----------------------------------------------------
    # 27. ECONOMY
    # -----------------------------------------------------

    elif kind == "economy":

        st.bar_chart(
            pd.DataFrame({
                "Economic Indicators": [3.0, 4.0, 2.5, 5.0]
            }, index=["Inflation", "Interest Rate", "GDP Growth", "Employment Index"]),
            height=250
        )

        st.caption("Angka ilustrasi untuk menunjukkan jenis indikator ekonomi.")

    # -----------------------------------------------------
    # 28. GLOSSARY
    # -----------------------------------------------------

    elif kind == "glossary":

        cols = st.columns(4)

        for col, title, value in zip(
            cols,
            ["TICKER", "ATH", "VOLUME", "MARKET CAP"],
            ["Symbol", "All-Time High", "Trading", "Company Value"]
        ):
            with col:
                st.metric(title, value)

    # -----------------------------------------------------
    # 29. FINANCIAL TERMS
    # -----------------------------------------------------

    elif kind == "financialterms":

        st.bar_chart(
            pd.DataFrame({
                "Financial Metrics": [100, 20, 15, 10]
            }, index=["Revenue", "Net Income", "EPS Index", "FCF Index"]),
            height=250
        )

    # -----------------------------------------------------
    # 30. PORTFOLIO TERMS
    # -----------------------------------------------------

    elif kind == "portfolioterms":

        st.bar_chart(
            pd.DataFrame({
                "Allocation": [60, 30, 10]
            }, index=["Stocks", "Bonds", "Cash"]),
            height=240
        )

    st.markdown(
        """
        <div class="visual-note">
        💡 Visual menggunakan angka ilustrasi untuk pembelajaran, bukan data pasar real-time.
        </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# =========================================================
# SESSION STATE
# =========================================================

if "completed_lessons" not in st.session_state:
    st.session_state.completed_lessons = []

if "academy_selected_module" not in st.session_state:
    st.session_state.academy_selected_module = None

if "academy_selected_lesson" not in st.session_state:
    st.session_state.academy_selected_lesson = {}

if "academy_quiz_results" not in st.session_state:
    st.session_state.academy_quiz_results = {}


# =========================================================
# HEADER
# =========================================================

st.markdown("""
<div class="academy-header">
    <div class="academy-title">📚 Beunta Stock Market Academy</div>
    <div class="academy-subtitle">
        Complete Stock Market Education — Beginner to Advanced
    </div>
</div>
""", unsafe_allow_html=True)

if st.button("⬅ Back to Beunta Market AI"):
    st.switch_page("app.py")

st.divider()


# =========================================================
# GLOBAL PROGRESS
# =========================================================

total_lessons = sum(len(c["lessons"]) for c in COURSES)
completed_count = len(st.session_state.completed_lessons)
progress = completed_count / total_lessons if total_lessons else 0

st.markdown(
    '<div class="section-title" style="text-align:center;">🎯 Your Learning Progress</div>',
    unsafe_allow_html=True
)

c1, c2, c3 = st.columns(3)

c1.metric("Modules", len(COURSES))
c2.metric("Completed", f"{completed_count}/{total_lessons}")
c3.metric("Completion", f"{progress * 100:.0f}%")

st.progress(progress)


# =========================================================
# MODULE HOME
# =========================================================

if st.session_state.academy_selected_module is None:

    st.markdown(
        '<div class="section-title" style="text-align:center;">🎓 Choose Your Learning Module</div>',
        unsafe_allow_html=True
    )

    st.caption("Choose any topic and learn at your own pace.")

    st.divider()

    # Five columns per row
    for start in range(0, len(COURSES), 5):

        cols = st.columns(5)

        for offset, col in enumerate(cols):

            module_index = start + offset

            if module_index >= len(COURSES):
                continue

            course = COURSES[module_index]

            total_module = len(course["lessons"])

            done_module = sum(
                1 for i in range(total_module)
                if f"{module_index}_{i}" in st.session_state.completed_lessons
            )

            module_progress = done_module / total_module

            module_name = course["title"].split("—")[-1].strip()

            with col:

                st.markdown(
                    f"""
                    <div style="
                        width:105px;
                        height:105px;
                        border-radius:50%;
                        background:#172554;
                        color:white;
                        display:flex;
                        align-items:center;
                        justify-content:center;
                        text-align:center;
                        padding:10px;
                        margin:auto;
                        font-size:11px;
                        font-weight:800;
                        line-height:1.3;
                        border:1px solid rgba(255,255,255,.2);
                    ">
                        {module_name}
                    </div>
                    <div style="
                        text-align:center;
                        font-size:11px;
                        opacity:.7;
                        margin-top:8px;
                        margin-bottom:8px;
                    ">
                        {done_module}/{total_module} lessons<br>
                        {module_progress * 100:.0f}% completed
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                if st.button(
                    "Open Module",
                    key=f"open_module_{module_index}",
                    use_container_width=True
                ):
                    st.session_state.academy_selected_module = module_index
                    st.rerun()


# =========================================================
# MODULE DETAIL
# =========================================================

else:

    module_index = st.session_state.academy_selected_module
    course = COURSES[module_index]

    if st.button("← All Modules"):
        st.session_state.academy_selected_module = None
        st.rerun()

    st.divider()

    st.title(course["title"])
    st.caption(course["description"])

    total_module = len(course["lessons"])

    done_module = sum(
        1 for i in range(total_module)
        if f"{module_index}_{i}" in st.session_state.completed_lessons
    )

    module_progress = done_module / total_module

    st.progress(module_progress)
    st.caption(f"{done_module}/{total_module} lessons completed")

    st.divider()

    # -----------------------------------------------------
    # LESSON SELECTOR
    # -----------------------------------------------------

    st.subheader("📚 Chapters")

    lesson_names = [
        lesson["title"]
        for lesson in course["lessons"]
    ]

    if module_index not in st.session_state.academy_selected_lesson:
        st.session_state.academy_selected_lesson[module_index] = 0

    selected_index = st.session_state.academy_selected_lesson[module_index]

    selected_lesson = st.selectbox(
        "Choose a lesson",
        lesson_names,
        index=selected_index,
        key=f"lesson_selector_{module_index}"
    )

    lesson_index = lesson_names.index(selected_lesson)

    st.session_state.academy_selected_lesson[module_index] = lesson_index

    lesson = course["lessons"][lesson_index]
    lesson_id = f"{module_index}_{lesson_index}"

    st.divider()

    # -----------------------------------------------------
    # LESSON CONTENT
    # -----------------------------------------------------

    st.markdown(f"## {lesson['title']}")

    # Visual first
    render_visual(lesson)

    # Explanation
    st.markdown(lesson["content"])

    st.divider()

    # -----------------------------------------------------
    # COMPLETION
    # -----------------------------------------------------

    st.subheader("✅ Lesson Completion")

    is_completed = lesson_id in st.session_state.completed_lessons

    completed_checkbox = st.checkbox(
        "Mark this lesson as completed",
        value=is_completed,
        key=f"complete_{lesson_id}"
    )

    if completed_checkbox and not is_completed:
        st.session_state.completed_lessons.append(lesson_id)
        st.rerun()

    elif not completed_checkbox and is_completed:
        st.session_state.completed_lessons.remove(lesson_id)
        st.rerun()

    st.divider()

    # -----------------------------------------------------
    # QUIZ
    # -----------------------------------------------------

    st.subheader("🧠 Knowledge Check")

    st.write(lesson["quiz"])

    quiz_answer = st.radio(
        "Choose your answer:",
        lesson["options"],
        index=None,
        key=f"quiz_{lesson_id}"
    )

    if st.button("Submit Answer", key=f"submit_{lesson_id}"):

        if quiz_answer is None:
            st.warning("Please select an answer first.")

        else:

            answer_index = lesson["options"].index(quiz_answer)

            st.session_state.academy_quiz_results[lesson_id] = answer_index

    if lesson_id in st.session_state.academy_quiz_results:

        submitted_answer = st.session_state.academy_quiz_results[lesson_id]

        if submitted_answer == lesson["answer"]:
            st.success("🎉 Correct! Excellent work.")
        else:
            st.error("Incorrect answer. Please review the lesson.")

        st.info(lesson["explanation"])

        if st.button("Try Again", key=f"retry_{lesson_id}"):
            del st.session_state.academy_quiz_results[lesson_id]
            st.rerun()

    st.divider()

    # -----------------------------------------------------
    # NAVIGATION
    # -----------------------------------------------------

    previous_col, next_col = st.columns(2)

    with previous_col:

        if lesson_index > 0:

            if st.button("← Previous Lesson", use_container_width=True):

                st.session_state.academy_selected_lesson[module_index] = lesson_index - 1
                st.rerun()

    with next_col:

        if lesson_index < len(lesson_names) - 1:

            if st.button("Next Lesson →", use_container_width=True):

                st.session_state.academy_selected_lesson[module_index] = lesson_index + 1
                st.rerun()

        else:

            st.success("🎉 You have reached the final lesson of this module!")


# =========================================================
# FOOTER
# =========================================================

st.divider()

st.markdown("""
<div style="text-align:center; opacity:.65; padding:15px;">
    <b>Beunta Market AI — Stock Market Academy</b><br>
    Learn • Analyze • Understand • Invest<br>
    <small>Educational purposes only. Not financial advice.</small>
</div>
""", unsafe_allow_html=True)
