
import streamlit as st

# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Stock Market Academy | Beunta Market AI",
    page_icon="📚",
    layout="wide"
)

# =========================================================
# CUSTOM DESIGN
# =========================================================

st.markdown("""
<style>

.block-container {
    padding-top: 1.2rem;
    padding-bottom: 3rem;
}

.academy-header {
    text-align: center;
    padding: 15px 5px 25px;
}

.academy-title {
    font-size: 36px;
    font-weight: 900;
    letter-spacing: -1px;
}

.academy-subtitle {
    font-size: 14px;
    opacity: 0.7;
}

.lesson-box {
    padding: 18px;
    border-radius: 12px;
    border: 1px solid rgba(128,128,128,0.25);
    margin-bottom: 15px;
}

.lesson-number {
    font-size: 13px;
    opacity: 0.65;
    font-weight: 700;
}

.lesson-heading {
    font-size: 23px;
    font-weight: 800;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# LEARNING DATABASE
# =========================================================

COURSES = [

{
"title": "📘 MODULE 1 — STOCK MARKET FUNDAMENTALS",
"description": "Memahami dasar pasar saham dan cara kerja investasi.",
"lessons": [

{
"title": "1.1 — What Is a Stock?",
"content": r"""
## Apa itu saham?

Saham adalah bukti kepemilikan sebagian dari sebuah perusahaan. Ketika membeli saham, investor memiliki bagian kepemilikan perusahaan sesuai jumlah saham yang dimiliki.

Contoh sederhana:

Misalnya sebuah perusahaan menerbitkan 1.000.000 lembar saham. Kamu membeli 1.000 lembar.

Persentase kepemilikan:

\[
\frac{1.000}{1.000.000}\times100\%=0,1\%
\]

Artinya kamu memiliki 0,1% dari saham perusahaan tersebut.

### Bagaimana investor mendapatkan keuntungan?

**1. Capital Gain**

Keuntungan dari kenaikan harga saham.

Contoh:
- Harga beli: $100
- Harga jual: $130
- Keuntungan: $30 per saham
- Return: 30%

**2. Dividend**

Pembagian sebagian keuntungan perusahaan kepada pemegang saham.

Contoh:
- Memiliki 100 saham.
- Dividen: $2 per saham.
- Total dividen: $200 sebelum pajak.

### Mengapa harga saham berubah?

Harga saham bergerak karena interaksi antara pembeli dan penjual.

Faktor yang memengaruhi:
- Kinerja keuangan perusahaan.
- Pertumbuhan pendapatan dan laba.
- Ekspektasi investor.
- Kondisi ekonomi.
- Suku bunga.
- Persaingan industri.
- Berita dan sentimen pasar.

### Hal penting

Membeli saham bukan sekadar menebak harga akan naik. Investor perlu memahami bisnis yang dimiliki dan harga yang dibayarkan.
""",
"quiz": "Apa dua sumber utama keuntungan dari investasi saham?",
"options": [
"Capital gain dan dividend",
"Inflasi dan pajak",
"Utang dan bunga",
"Volume dan volatilitas"
],
"answer": 0,
"explanation": "Capital gain berasal dari kenaikan harga saham, sedangkan dividend merupakan pembagian keuntungan perusahaan."
},

{
"title": "1.2 — How the Stock Market Works",
"content": r"""
## Bagaimana pasar saham bekerja?

Pasar saham adalah tempat saham diperdagangkan antara investor melalui bursa efek.

Contoh bursa saham:

| Negara | Bursa |
|---|---|
| Amerika Serikat | NYSE |
| Amerika Serikat | NASDAQ |
| Indonesia | Bursa Efek Indonesia (BEI) |
| Jepang | Tokyo Stock Exchange |
| Inggris | London Stock Exchange |

### IPO — Initial Public Offering

IPO adalah proses pertama kali perusahaan menawarkan saham kepada publik.

Setelah IPO, saham perusahaan dapat diperdagangkan di pasar sekunder.

### Bid dan Ask

- **Bid:** harga yang bersedia dibayar pembeli.
- **Ask:** harga yang diminta penjual.
- **Spread:** selisih antara ask dan bid.

Contoh:

| Komponen | Harga |
|---|---:|
| Bid | $99.90 |
| Ask | $100.00 |
| Spread | $0.10 |

### Market Order

Instruksi untuk membeli atau menjual dengan harga terbaik yang tersedia saat order dieksekusi.

### Limit Order

Instruksi membeli atau menjual pada harga tertentu atau lebih baik.

Contoh:
Harga saham sekarang $100. Kamu memasang limit buy $95. Order hanya dapat dieksekusi pada harga $95 atau lebih rendah.

### Market Capitalization

Market cap adalah nilai pasar seluruh saham perusahaan.

\[
Market\ Cap = Harga\ Saham \times Shares\ Outstanding
\]

Contoh:
- Harga saham: $50
- Saham beredar: 100 juta
- Market cap: $5 miliar.

Market cap bukan nilai kas perusahaan dan bukan pula nilai aset bersihnya.
""",
"quiz": "Apa arti Bid dalam perdagangan saham?",
"options": [
"Harga yang diminta penjual",
"Harga yang bersedia dibayar pembeli",
"Nilai seluruh aset perusahaan",
"Harga penutupan saham"
],
"answer": 1,
"explanation": "Bid adalah harga yang ditawarkan pembeli untuk memperoleh saham."
},

{
"title": "1.3 — Types of Stocks & Market Cycles",
"content": r"""
## Jenis-jenis saham

### Berdasarkan karakteristik perusahaan

**Growth Stocks**

Perusahaan yang diharapkan memiliki pertumbuhan pendapatan atau laba tinggi.

Contoh karakteristik:
- Ekspansi bisnis agresif.
- Investasi besar untuk pertumbuhan.
- Valuasi sering kali tinggi.
- Dividen mungkin kecil atau tidak dibagikan.

**Value Stocks**

Saham yang diperdagangkan pada valuasi yang dianggap rendah dibandingkan fundamentalnya.

Investor biasanya memeriksa:
- P/E.
- P/B.
- Arus kas.
- Utang.
- Prospek bisnis.

**Dividend Stocks**

Perusahaan yang rutin membagikan dividen.

**Blue Chip Stocks**

Perusahaan besar yang umumnya memiliki bisnis mapan dan rekam jejak panjang.

### Berdasarkan ukuran market cap

- Large Cap: perusahaan berkapitalisasi besar.
- Mid Cap: perusahaan berkapitalisasi menengah.
- Small Cap: perusahaan berkapitalisasi kecil.

Batas kategori dapat berbeda antarindeks dan penyedia data.

## Siklus pasar

**Bull Market**

Pasar mengalami tren kenaikan dalam periode tertentu.

**Bear Market**

Pasar mengalami penurunan berkepanjangan. Dalam penggunaan umum, penurunan indeks 20% dari puncak sering dijadikan definisi teknis bear market.

**Correction**

Penurunan sekitar 10% dari puncak terakhir.

**Recovery**

Tahap ketika pasar mulai pulih setelah penurunan.

### Pelajaran penting

Pasar tidak selalu naik. Investor harus mempunyai strategi menghadapi kenaikan, penurunan, dan kondisi sideways.
""",
"quiz": "Penurunan indeks sekitar 20% dari puncak biasanya disebut apa?",
"options": [
"Bull market",
"Recovery",
"Bear market",
"IPO"
],
"answer": 2,
"explanation": "Bear market secara umum didefinisikan sebagai penurunan sekitar 20% atau lebih dari puncak terakhir."
}

]
},

{
"title": "📊 MODULE 2 — FUNDAMENTAL ANALYSIS",
"description": "Menganalisis kualitas bisnis dan kesehatan keuangan perusahaan.",
"lessons": [

{
"title": "2.1 — Understanding Financial Statements",
"content": r"""
## Tiga laporan keuangan utama

Analisis fundamental dimulai dari membaca laporan keuangan perusahaan.

### 1. Income Statement

Laporan laba rugi menunjukkan pendapatan, biaya, dan keuntungan perusahaan selama periode tertentu.

Contoh sederhana:

| Komponen | Nilai |
|---|---:|
| Revenue | $1.000 juta |
| Cost of Revenue | $400 juta |
| Gross Profit | $600 juta |
| Operating Expenses | $350 juta |
| Operating Income | $250 juta |
| Net Income | $180 juta |

Gross Profit:

\[
Revenue - Cost\ of\ Revenue
\]

Net Income adalah laba setelah memperhitungkan seluruh beban dan pajak.

### 2. Balance Sheet

Neraca menunjukkan posisi keuangan perusahaan pada tanggal tertentu.

Persamaan dasar:

\[
Assets = Liabilities + Equity
\]

- Assets: aset perusahaan.
- Liabilities: kewajiban atau utang.
- Equity: ekuitas pemegang saham.

### 3. Cash Flow Statement

Laporan arus kas menjelaskan pergerakan uang tunai.

Tiga kategori:

- Operating Cash Flow: kas dari aktivitas operasional.
- Investing Cash Flow: kas dari investasi dan pembelian aset.
- Financing Cash Flow: kas dari utang, saham, dan dividen.

### Mengapa ketiganya harus dibaca bersama?

Perusahaan bisa melaporkan laba positif tetapi memiliki arus kas operasional yang lemah.

Investor perlu melihat apakah laba benar-benar didukung oleh kas yang dihasilkan bisnis.
""",
"quiz": "Laporan keuangan mana yang menunjukkan posisi aset dan utang perusahaan?",
"options": [
"Income Statement",
"Balance Sheet",
"Cash Flow Statement",
"Dividend Statement"
],
"answer": 1,
"explanation": "Balance Sheet menunjukkan aset, liabilitas, dan ekuitas pada tanggal tertentu."
},

{
"title": "2.2 — Revenue, Earnings & Profitability",
"content": r"""
## Memahami pertumbuhan perusahaan

### Revenue

Revenue adalah total pendapatan dari penjualan barang atau jasa sebelum dikurangi biaya.

### Net Income

Net Income adalah keuntungan bersih setelah biaya, bunga, dan pajak.

### Earnings Per Share (EPS)

EPS menunjukkan laba bersih yang tersedia untuk setiap lembar saham biasa.

\[
EPS = \frac{Net\ Income - Preferred\ Dividends}{Weighted\ Average\ Shares}
\]

Contoh:
- Net income: $100 juta.
- Preferred dividend: $0.
- Weighted average shares: 50 juta.

EPS = $2 per saham.

### Growth Rate

Rumus pertumbuhan:

\[
Growth = \frac{Nilai\ Baru-Nilai\ Lama}{Nilai\ Lama}\times100\%
\]

Contoh:
Revenue tahun lalu $100 juta.
Revenue tahun ini $120 juta.

Pertumbuhan revenue = 20%.

### Profit Margin

Gross Margin:

\[
\frac{Gross\ Profit}{Revenue}\times100\%
\]

Operating Margin:

\[
\frac{Operating\ Income}{Revenue}\times100\%
\]

Net Profit Margin:

\[
\frac{Net\ Income}{Revenue}\times100\%
\]

Contoh:
Revenue $1 miliar dan Net Income $100 juta.

Net Profit Margin = 10%.

### Apa yang harus diperhatikan?

- Apakah revenue terus bertumbuh?
- Apakah EPS meningkat?
- Apakah margin stabil?
- Apakah pertumbuhan berasal dari bisnis utama?
- Apakah jumlah saham beredar meningkat karena dilusi?

Pertumbuhan revenue tinggi belum tentu berarti perusahaan semakin menguntungkan.
""",
"quiz": "Jika revenue $200 juta dan net income $20 juta, berapa Net Profit Margin?",
"options": [
"2%",
"5%",
"10%",
"20%"
],
"answer": 2,
"explanation": "20 juta dibagi 200 juta dikali 100% menghasilkan 10%."
},

{
"title": "2.3 — Financial Ratios & Business Quality",
"content": r"""
## Rasio penting dalam fundamental analysis

### Price to Earnings (P/E)

\[
P/E = \frac{Share\ Price}{EPS}
\]

Contoh:
- Harga saham: $100.
- EPS: $5.
- P/E: 20 kali.

Artinya investor membayar $20 untuk setiap $1 laba tahunan per saham.

P/E tinggi tidak otomatis berarti saham mahal. Pertumbuhan dan kualitas bisnis juga harus dinilai.

### Price to Book (P/B)

\[
P/B = \frac{Market\ Price\ per\ Share}{Book\ Value\ per\ Share}
\]

Bermanfaat untuk sektor tertentu seperti perbankan dan perusahaan yang memiliki aset neraca signifikan.

### Return on Equity (ROE)

\[
ROE = \frac{Net\ Income}{Average\ Shareholders'\ Equity}\times100\%
\]

Mengukur laba yang dihasilkan dibandingkan modal pemegang saham.

### Return on Assets (ROA)

\[
ROA = \frac{Net\ Income}{Average\ Total\ Assets}\times100\%
\]

Mengukur kemampuan aset menghasilkan laba.

### Debt to Equity

\[
D/E = \frac{Total\ Debt}{Total\ Equity}
\]

Mengukur utang relatif terhadap ekuitas.

Rasio ini harus dibandingkan dengan perusahaan sejenis karena kebutuhan utang berbeda antarindustri.

### Free Cash Flow (FCF)

Secara sederhana:

\[
FCF = Operating\ Cash\ Flow - Capital\ Expenditures
\]

FCF menunjukkan kas yang tersisa setelah kebutuhan belanja modal.

### Checklist kualitas bisnis

1. Revenue bertumbuh secara sehat.
2. Profit margin masuk akal.
3. Arus kas operasional kuat.
4. Utang dapat dikelola.
5. ROE atau ROIC kompetitif.
6. Bisnis memiliki keunggulan kompetitif.
7. Manajemen mengalokasikan modal dengan baik.

Jangan menggunakan satu rasio saja untuk mengambil keputusan.
""",
"quiz": "Rasio apa yang mengukur laba bersih dibandingkan ekuitas?",
"options": [
"P/E",
"ROE",
"P/B",
"D/E"
],
"answer": 1,
"explanation": "ROE mengukur laba bersih relatif terhadap rata-rata ekuitas pemegang saham."
}

]
},

{
"title": "📈 MODULE 3 — TECHNICAL ANALYSIS",
"description": "Membaca grafik harga, tren, volume, dan indikator teknikal.",
"lessons": [

{
"title": "3.1 — Candlestick & Price Charts",
"content": r"""
## Memahami candlestick

Candlestick menggambarkan pergerakan harga dalam satu periode.

Empat informasi utama:

- Open: harga pembukaan.
- High: harga tertinggi.
- Low: harga terendah.
- Close: harga penutupan.

### Bullish Candle

Harga penutupan lebih tinggi daripada harga pembukaan.

### Bearish Candle

Harga penutupan lebih rendah daripada harga pembukaan.

### Body dan Wick

- Body: jarak antara open dan close.
- Upper wick: area di atas body menuju high.
- Lower wick: area di bawah body menuju low.

### Timeframe

Contoh timeframe:
- 1 minute.
- 5 minutes.
- 1 hour.
- Daily.
- Weekly.
- Monthly.

Investor jangka panjang biasanya lebih memperhatikan daily, weekly, dan monthly chart dibandingkan pergerakan menit demi menit.

### Pola candlestick

Beberapa pola yang sering dipelajari:
- Doji.
- Hammer.
- Shooting Star.
- Bullish Engulfing.
- Bearish Engulfing.

Pola candlestick bukan jaminan harga akan berbalik. Konfirmasi dari tren, volume, dan level harga tetap penting.
""",
"quiz": "Apa yang dimaksud dengan Close pada candlestick?",
"options": [
"Harga tertinggi",
"Harga terendah",
"Harga penutupan",
"Harga pembukaan"
],
"answer": 2,
"explanation": "Close adalah harga terakhir pada periode candlestick tersebut."
},

{
"title": "3.2 — Trend, Support & Resistance",
"content": r"""
## Memahami arah tren

### Uptrend

Serangkaian:
- Higher High (HH).
- Higher Low (HL).

Artinya puncak dan dasar harga cenderung semakin tinggi.

### Downtrend

Serangkaian:
- Lower High (LH).
- Lower Low (LL).

Artinya puncak dan dasar harga cenderung semakin rendah.

### Sideways

Harga bergerak dalam rentang tertentu tanpa tren yang jelas.

## Support

Area harga yang secara historis menarik minat pembeli sehingga penurunan berpotensi tertahan.

## Resistance

Area harga yang secara historis menarik minat penjual sehingga kenaikan berpotensi tertahan.

### Breakout

Harga bergerak melewati resistance.

### Breakdown

Harga bergerak menembus support ke bawah.

### Pullback

Harga kembali menguji area yang sebelumnya ditembus.

### Cara menggunakan support dan resistance

1. Periksa beberapa titik harga historis.
2. Gunakan area, bukan selalu satu angka pasti.
3. Perhatikan volume.
4. Tunggu konfirmasi.
5. Tentukan risiko jika analisis salah.

Support dapat berubah menjadi resistance setelah ditembus, dan sebaliknya.

Tidak ada level yang pasti menahan harga.
""",
"quiz": "Pola Higher High dan Higher Low biasanya menunjukkan apa?",
"options": [
"Uptrend",
"Downtrend",
"Sideways",
"Market crash"
],
"answer": 0,
"explanation": "Higher High dan Higher Low merupakan struktur umum tren naik."
},

{
"title": "3.3 — Technical Indicators",
"content": r"""
## Moving Average

Moving Average menghitung rata-rata harga selama periode tertentu.

### Simple Moving Average (SMA)

\[
SMA = \frac{P_1+P_2+\dots+P_n}{n}
\]

Contoh:
Harga penutupan lima hari: 10, 11, 12, 13, 14.

SMA 5 = 12.

### Exponential Moving Average (EMA)

EMA memberikan bobot lebih besar pada harga terbaru sehingga lebih responsif dibandingkan SMA.

### Relative Strength Index (RSI)

RSI mengukur momentum harga dalam skala 0 sampai 100.

Interpretasi populer:
- Di atas 70: sering disebut overbought.
- Di bawah 30: sering disebut oversold.

Namun RSI tinggi tidak otomatis berarti harga harus turun. RSI rendah juga tidak otomatis berarti harga harus naik.

### MACD

MACD menggunakan perbedaan dua EMA untuk membantu membaca momentum.

Komponen:
- MACD Line.
- Signal Line.
- Histogram.

### Bollinger Bands

Menggunakan moving average dan standar deviasi untuk menggambarkan volatilitas.

### Volume

Volume menunjukkan jumlah saham yang diperdagangkan.

Kenaikan harga dengan volume yang meningkat dapat menjadi konfirmasi minat beli, tetapi tetap perlu melihat konteks pasar.

### Catatan penting

Indikator adalah alat bantu, bukan mesin prediksi yang selalu benar. Terlalu banyak indikator justru dapat membuat keputusan membingungkan.
""",
"quiz": "RSI secara umum menggunakan skala berapa?",
"options": [
"0–10",
"0–50",
"0–100",
"0–1.000"
],
"answer": 2,
"explanation": "RSI memiliki skala 0 sampai 100."
}

]
},

{
"title": "💰 MODULE 4 — STOCK VALUATION",
"description": "Menghitung nilai wajar dan memahami mahal atau murahnya saham.",
"lessons": [

{
"title": "4.1 — Intrinsic Value & Margin of Safety",
"content": r"""
## Apa itu valuation?

Valuation adalah proses memperkirakan nilai ekonomi suatu perusahaan atau saham.

Harga pasar dan nilai intrinsik adalah dua hal berbeda.

- Market Price: harga yang sedang diperdagangkan.
- Intrinsic Value: estimasi nilai berdasarkan asumsi fundamental.

### Margin of Safety

Margin of Safety adalah selisih antara estimasi nilai intrinsik dan harga pembelian.

\[
MOS = \frac{Intrinsic\ Value-Market\ Price}{Intrinsic\ Value}\times100\%
\]

Contoh:
- Estimasi intrinsic value: $150.
- Harga pasar: $120.

MOS = 20%.

Artinya harga pasar 20% lebih rendah daripada estimasi nilai intrinsik.

### Mengapa Margin of Safety penting?

Estimasi nilai intrinsik tidak pernah sepenuhnya pasti.

Kesalahan dapat muncul karena:
- Proyeksi pertumbuhan terlalu optimistis.
- Margin keuntungan berubah.
- Suku bunga meningkat.
- Kompetisi memburuk.
- Perusahaan menghadapi risiko baru.

Margin of Safety memberikan ruang untuk kesalahan estimasi.

### Ingat

Saham yang turun 50% belum tentu murah. Saham yang naik 50% juga belum tentu mahal.

Harga harus dibandingkan dengan nilai bisnisnya.
""",
"quiz": "Jika intrinsic value $100 dan harga pasar $80, berapa Margin of Safety?",
"options": [
"10%",
"20%",
"25%",
"50%"
],
"answer": 1,
"explanation": "(100 - 80) / 100 = 20%."
},

{
"title": "4.2 — P/E, PEG & Relative Valuation",
"content": r"""
## Price to Earnings Ratio

\[
P/E = \frac{Price\ per\ Share}{EPS}
\]

Contoh:
- Harga saham $150.
- EPS $5.
- P/E = 30 kali.

P/E dapat digunakan untuk membandingkan perusahaan sejenis.

Namun, P/E tidak boleh dibandingkan sembarangan antara industri berbeda.

### Trailing P/E

Menggunakan laba historis, biasanya berdasarkan 12 bulan terakhir.

### Forward P/E

Menggunakan estimasi laba masa depan.

Forward P/E bergantung pada proyeksi analis yang bisa berubah.

### PEG Ratio

\[
PEG = \frac{P/E}{Expected\ Earnings\ Growth}
\]

Contoh:
- P/E = 30.
- Expected earnings growth = 15%.

PEG = 2.

Pastikan angka pertumbuhan dimasukkan sebagai persentase numerik, misalnya 15, bukan 0,15, sesuai konvensi rumus PEG tersebut.

### Relative Valuation

Bandingkan:
- P/E.
- P/B.
- EV/EBITDA.
- P/S.
- PEG.

Gunakan perusahaan sejenis dari industri yang sama.

### Kesalahan umum

P/E rendah tidak otomatis murah. Bisa jadi pasar memperkirakan laba akan turun.

P/E tinggi tidak otomatis mahal. Bisa jadi perusahaan memiliki prospek pertumbuhan dan kualitas bisnis yang tinggi.
""",
"quiz": "Forward P/E menggunakan data apa?",
"options": [
"Laba historis saja",
"Estimasi laba masa depan",
"Jumlah utang",
"Nilai aset tetap"
],
"answer": 1,
"explanation": "Forward P/E menggunakan proyeksi laba masa depan, bukan hanya laba historis."
},

{
"title": "4.3 — Discounted Cash Flow (DCF)",
"content": r"""
## Apa itu DCF?

Discounted Cash Flow adalah metode valuasi yang memperkirakan nilai perusahaan berdasarkan arus kas masa depan yang didiskontokan ke nilai saat ini.

Prinsipnya: uang yang diterima di masa depan memiliki nilai sekarang yang berbeda.

### Rumus dasar

\[
PV = \frac{CF_t}{(1+r)^t}
\]

Keterangan:
- PV: present value.
- CF: cash flow.
- r: discount rate.
- t: periode waktu.

### Contoh sederhana

Perusahaan diperkirakan menghasilkan arus kas $110 satu tahun mendatang.

Discount rate = 10%.

\[
PV = \frac{110}{1.10}=100
\]

Nilai saat ini dari arus kas $110 tersebut adalah $100.

### Komponen DCF

1. Proyeksi Free Cash Flow.
2. Discount Rate.
3. Terminal Value.
4. Present Value.
5. Penyesuaian utang dan kas untuk mendapatkan equity value.

### Mengapa DCF sensitif?

Perubahan kecil pada asumsi pertumbuhan atau discount rate dapat menghasilkan perbedaan besar pada valuasi.

Karena itu:
- Buat skenario konservatif.
- Buat skenario dasar.
- Buat skenario optimistis.
- Uji sensitivitas asumsi.

### Keterbatasan DCF

DCF bukan angka pasti. Hasilnya sangat tergantung pada kualitas proyeksi dan asumsi.
""",
"quiz": "Jika cash flow tahun depan $110 dan discount rate 10%, berapa present value-nya?",
"options": [
"$90",
"$100",
"$110",
"$121"
],
"answer": 1,
"explanation": "110 / 1,10 = 100."
}

]
},

{
"title": "🌎 MODULE 5 — ETFs & INDEX INVESTING",
"description": "Mengenal ETF, indeks, diversifikasi, dan biaya investasi.",
"lessons": [

{
"title": "5.1 — What Is an ETF?",
"content": r"""
## Apa itu ETF?

ETF atau Exchange Traded Fund adalah dana investasi yang unitnya diperdagangkan di bursa seperti saham.

Satu ETF dapat berisi banyak aset sekaligus.

Contoh kategori:

- Broad Market ETF.
- S&P 500 ETF.
- Nasdaq-100 ETF.
- Dividend ETF.
- Bond ETF.
- Sector ETF.
- International ETF.
- Commodity ETF.

### Contoh ETF populer

| Ticker | Fokus |
|---|---|
| VOO | S&P 500 |
| SPYM | S&P 500 |
| QQQM | Nasdaq-100 |
| VXUS | Saham internasional di luar AS |
| SCHD | Saham dividen AS |
| SGOV | Treasury AS jangka sangat pendek |
| GLDM | Emas |

Nama dan komposisi ETF dapat berubah. Periksa fund factsheet sebelum berinvestasi.

### ETF vs Individual Stocks

Individual stock:
- Memiliki eksposur ke satu perusahaan.
- Risiko perusahaan lebih terkonsentrasi.

ETF:
- Memiliki kumpulan aset.
- Dapat memberikan diversifikasi.
- Tetap memiliki risiko pasar dan risiko konsentrasi tertentu.

### ETF tidak selalu terdiversifikasi luas

ETF sektor teknologi, misalnya, tetap bisa sangat terkonsentrasi pada satu sektor.

Periksa holdings sebelum membeli.
""",
"quiz": "Apa keuntungan utama broad market ETF?",
"options": [
"Selalu menghasilkan keuntungan",
"Memberikan eksposur ke banyak perusahaan",
"Tidak memiliki risiko pasar",
"Selalu membayar dividen tinggi"
],
"answer": 1,
"explanation": "Broad market ETF memberikan eksposur ke banyak perusahaan dalam satu produk."
},

{
"title": "5.2 — Index Investing & Diversification",
"content": r"""
## Apa itu indeks saham?

Indeks adalah ukuran kinerja sekumpulan saham yang mengikuti aturan tertentu.

Contoh:

- S&P 500.
- Nasdaq-100.
- Dow Jones Industrial Average.
- IHSG.

Indeks bukan selalu produk investasi yang bisa dibeli langsung. Investor biasanya menggunakan ETF atau reksa dana indeks untuk memperoleh eksposur.

### Diversifikasi

Diversifikasi berarti menyebarkan investasi ke beberapa aset agar risiko tidak bergantung pada satu perusahaan atau sektor.

Contoh diversifikasi:
- Saham AS.
- Saham internasional.
- Obligasi.
- Kas.
- Emas.

### Korelasi

Korelasi menggambarkan hubungan pergerakan dua aset.

- Korelasi positif: cenderung bergerak searah.
- Korelasi negatif: cenderung bergerak berlawanan.
- Korelasi mendekati nol: hubungan linear relatif rendah.

Diversifikasi lebih efektif jika aset tidak selalu bergerak bersama.

### Overlapping Holdings

Dua ETF bisa memiliki saham yang sama.

Contoh:
ETF S&P 500 dan ETF Nasdaq-100 sama-sama dapat memiliki saham perusahaan teknologi besar.

Memiliki banyak ETF belum tentu berarti portofolio semakin terdiversifikasi.
""",
"quiz": "Apa tujuan utama diversifikasi?",
"options": [
"Menghilangkan seluruh risiko",
"Menyebarkan risiko investasi",
"Menjamin return 20%",
"Menghindari semua koreksi pasar"
],
"answer": 1,
"explanation": "Diversifikasi menyebarkan eksposur sehingga risiko tidak terkonsentrasi pada satu aset."
},

{
"title": "5.3 — Expense Ratio, AUM & ETF Selection",
"content": r"""
## Expense Ratio

Expense Ratio adalah biaya operasional tahunan dana yang dinyatakan sebagai persentase aset.

Contoh:
- Investasi: $10.000.
- Expense ratio: 0,03%.

Perkiraan biaya tahunan:

\[
10.000 \times 0,0003 = \$3
\]

Biaya ini tercermin dalam kinerja dana, bukan biasanya ditagihkan sebagai transaksi terpisah.

### Assets Under Management (AUM)

AUM menunjukkan total aset yang dikelola ETF.

AUM besar dapat menunjukkan skala dana yang besar, tetapi bukan jaminan kualitas atau keuntungan.

### Tracking Error

Mengukur seberapa jauh kinerja ETF menyimpang dari indeks acuannya.

### Bid-Ask Spread

Selisih harga beli dan jual di pasar. Spread yang lebih kecil umumnya membantu menekan biaya transaksi.

### Checklist memilih ETF

1. Tujuan investasi.
2. Indeks atau aset yang diikuti.
3. Expense ratio.
4. AUM.
5. Likuiditas.
6. Bid-ask spread.
7. Holdings.
8. Tracking difference.
9. Domisili dan struktur dana.
10. Risiko mata uang.

### Jangan hanya memilih ETF berdasarkan harga per unit

ETF seharga $50 tidak otomatis lebih murah daripada ETF seharga $500.

Yang lebih penting adalah aset, biaya, valuasi, dan eksposurnya.
""",
"quiz": "Expense ratio 0,10% pada investasi $10.000 setara biaya tahunan kira-kira berapa?",
"options": [
"$1",
"$10",
"$100",
"$1.000"
],
"answer": 1,
"explanation": "$10.000 × 0,001 = $10 per tahun."
}

]
},

{
"title": "💵 MODULE 6 — DIVIDEND INVESTING",
"description": "Memahami dividen, dividend yield, payout ratio, dan reinvestasi.",
"lessons": [

{
"title": "6.1 — Dividend Fundamentals",
"content": r"""
## Apa itu dividend?

Dividend adalah distribusi sebagian keuntungan atau kas perusahaan kepada pemegang saham.

Tidak semua perusahaan membayar dividen.

### Dividend Per Share (DPS)

Jumlah dividen yang dibayarkan untuk setiap saham.

Contoh:
- Memiliki 100 saham.
- Dividen $0,50 per saham.
- Total dividen = $50 sebelum pajak.

### Dividend Yield

\[
Dividend\ Yield = \frac{Annual\ Dividend\ per\ Share}{Share\ Price}\times100\%
\]

Contoh:
- Harga saham $100.
- Dividen tahunan $4.
- Dividend yield = 4%.

### Ex-Dividend Date

Tanggal penting yang menentukan apakah pembelian saham memenuhi syarat menerima dividen berikutnya sesuai aturan penyelesaian transaksi yang berlaku.

### Record Date

Tanggal perusahaan mencatat pemegang saham yang berhak menerima dividen.

### Payment Date

Tanggal pembayaran dividen dilakukan.

### Perlu diingat

Dividen bukan keuntungan gratis. Harga saham dapat menyesuaikan ketika memasuki ex-dividend date.
""",
"quiz": "Jika dividen tahunan $5 dan harga saham $100, berapa dividend yield?",
"options": [
"2%",
"5%",
"10%",
"20%"
],
"answer": 1,
"explanation": "5 / 100 × 100% = 5%."
},

{
"title": "6.2 — Payout Ratio & Dividend Growth",
"content": r"""
## Dividend Payout Ratio

Payout ratio menunjukkan persentase laba yang dibagikan sebagai dividen.

\[
Payout\ Ratio = \frac{Dividends}{Net\ Income}\times100\%
\]

Contoh:
- Net income: $100 juta.
- Dividends: $40 juta.
- Payout ratio: 40%.

### Mengapa payout ratio penting?

Payout ratio yang terlalu tinggi dapat membatasi ruang perusahaan untuk:
- Ekspansi.
- Membayar utang.
- Menghadapi kondisi ekonomi buruk.
- Meningkatkan dividen di masa depan.

Namun rasio yang wajar berbeda antarindustri.

### Dividend Growth

Dividend growth adalah pertumbuhan jumlah dividen dari waktu ke waktu.

Rumus CAGR:

\[
CAGR = \left(\frac{Ending\ Value}{Beginning\ Value}\right)^{1/n}-1
\]

Contoh:
Dividen tumbuh dari $1 menjadi $1,50 selama lima tahun.

CAGR menunjukkan laju pertumbuhan tahunan rata-rata selama periode tersebut.

### Dividend Trap

Dividend trap terjadi ketika yield terlihat sangat tinggi akibat harga saham jatuh, sementara kemampuan perusahaan membayar dividen justru melemah.

### Periksa sebelum membeli

- Free cash flow.
- Payout ratio.
- Utang.
- Stabilitas bisnis.
- Riwayat dividen.
- Prospek laba.
""",
"quiz": "Perusahaan memiliki net income $200 juta dan membayar dividen $100 juta. Berapa payout ratio?",
"options": [
"25%",
"40%",
"50%",
"100%"
],
"answer": 2,
"explanation": "100 juta / 200 juta × 100% = 50%."
},

{
"title": "6.3 — Dividend Reinvestment & Total Return",
"content": r"""
## Apa itu DRIP?

Dividend Reinvestment Plan (DRIP) adalah mekanisme menggunakan dividen untuk membeli kembali saham atau unit dana.

### Contoh compounding

Misalnya:
- Modal awal: $10.000.
- Return total tahunan hipotetis: 8%.
- Seluruh hasil diinvestasikan kembali.
- Periode: 10 tahun.

\[
FV = PV(1+r)^n
\]

\[
FV = 10.000(1,08)^{10}
\]

Nilai akhir sekitar $21.589.

Angka tersebut adalah ilustrasi matematis, bukan prediksi return.

### Total Return

Total return memperhitungkan:
- Perubahan harga aset.
- Dividen atau distribusi.
- Reinvestasi distribusi jika digunakan dalam perhitungan.

### Dividend Yield vs Total Return

Saham dengan yield 7% belum tentu lebih baik daripada saham dengan yield 2%.

Jika harga saham pertama turun 15%, hasil totalnya dapat lebih buruk.

### Pajak dividen

Pajak bergantung pada:
- Negara domisili pajak investor.
- Domisili dana atau perusahaan.
- Perjanjian pajak.
- Jenis akun investasi.

Selalu periksa perlakuan pajak yang berlaku untuk situasimu.
""",
"quiz": "Apa arti DRIP?",
"options": [
"Menjual saham setiap bulan",
"Menggunakan dividen untuk membeli kembali saham",
"Menghitung utang perusahaan",
"Menghindari seluruh pajak"
],
"answer": 1,
"explanation": "DRIP adalah reinvestasi dividen untuk menambah kepemilikan investasi."
}

]
},

{
"title": "🛡️ MODULE 7 — RISK MANAGEMENT",
"description": "Mengelola risiko, volatilitas, drawdown, dan ukuran posisi.",
"lessons": [

{
"title": "7.1 — Investment Risk & Volatility",
"content": r"""
## Apa itu risiko investasi?

Risiko adalah kemungkinan hasil aktual berbeda dari yang diharapkan, termasuk kehilangan sebagian atau seluruh modal.

Jenis risiko:

**Market Risk**
Risiko penurunan pasar secara umum.

**Company Risk**
Risiko yang berasal dari bisnis perusahaan.

**Liquidity Risk**
Risiko kesulitan menjual aset dengan cepat pada harga wajar.

**Currency Risk**
Risiko perubahan nilai tukar.

**Interest Rate Risk**
Risiko perubahan suku bunga terhadap nilai investasi.

**Concentration Risk**
Risiko akibat terlalu banyak modal pada satu aset atau sektor.

### Volatility

Volatilitas menggambarkan besarnya fluktuasi harga.

Volatilitas tinggi berarti harga dapat bergerak lebih besar dalam periode tertentu.

### Standard Deviation

Salah satu ukuran statistik untuk mengukur penyebaran return terhadap rata-ratanya.

Volatilitas bukan satu-satunya ukuran risiko. Risiko permanen kehilangan modal juga harus diperhatikan.
""",
"quiz": "Risiko akibat terlalu banyak modal pada satu saham disebut apa?",
"options": [
"Currency risk",
"Concentration risk",
"Interest rate risk",
"Liquidity premium"
],
"answer": 1,
"explanation": "Concentration risk muncul saat portofolio terlalu bergantung pada aset atau sektor tertentu."
},

{
"title": "7.2 — Drawdown & Position Sizing",
"content": r"""
## Maximum Drawdown

Maximum drawdown mengukur penurunan terbesar dari puncak nilai portofolio ke titik terendah berikutnya dalam suatu periode.

\[
Drawdown = \frac{Current\ Value-Peak\ Value}{Peak\ Value}\times100\%
\]

Contoh:
- Portfolio peak: $100.000.
- Nilai terendah: $70.000.
- Drawdown: -30%.

### Mengapa drawdown penting?

Kerugian besar membutuhkan keuntungan lebih besar untuk kembali ke modal awal.

| Kerugian | Keuntungan untuk pulih |
|---:|---:|
| -10% | +11,1% |
| -20% | +25% |
| -30% | +42,9% |
| -40% | +66,7% |
| -50% | +100% |

### Position Sizing

Position sizing adalah menentukan berapa besar modal yang dialokasikan pada suatu investasi.

Contoh:
Portfolio $50.000.
Alokasi 5% untuk satu saham.

Nilai posisi = $2.500.

### Prinsip pengelolaan posisi

- Hindari konsentrasi berlebihan.
- Sesuaikan posisi dengan risiko bisnis.
- Pertimbangkan korelasi antaraset.
- Jangan menggunakan uang kebutuhan sehari-hari.
- Tentukan batas risiko sebelum membeli.
""",
"quiz": "Jika portofolio turun 50%, berapa return yang diperlukan untuk kembali ke nilai awal?",
"options": [
"25%",
"50%",
"75%",
"100%"
],
"answer": 3,
"explanation": "Portofolio $100 menjadi $50. Untuk kembali ke $100 diperlukan kenaikan 100% dari $50."
},

{
"title": "7.3 — Asset Allocation & Rebalancing",
"content": r"""
## Asset Allocation

Asset allocation adalah pembagian modal ke berbagai kelas aset.

Contoh kelas aset:
- Saham.
- Obligasi.
- Kas.
- Emas.
- Properti.

### Mengapa alokasi penting?

Tujuan dan jangka waktu investasi berbeda-beda.

Investor yang membutuhkan uang dalam waktu dekat biasanya memiliki kebutuhan likuiditas berbeda dari investor yang berinvestasi untuk 20 tahun.

### Rebalancing

Rebalancing adalah mengembalikan alokasi portofolio ke target yang telah ditentukan.

Contoh target:
- Saham: 60%.
- Obligasi: 30%.
- Kas: 10%.

Setelah kenaikan pasar, saham menjadi 75%.

Investor dapat mempertimbangkan rebalancing untuk mengembalikan alokasi sesuai rencana.

### Metode rebalancing

1. Berdasarkan kalender, misalnya tahunan.
2. Berdasarkan batas penyimpangan alokasi.
3. Menggunakan kontribusi baru untuk menyeimbangkan portofolio.

### Emergency Fund

Dana darurat sebaiknya dipisahkan dari investasi berisiko dan ditempatkan pada instrumen yang sesuai kebutuhan likuiditas.

Jangan memaksa menjual saham saat pasar turun hanya untuk membayar kebutuhan mendesak.
""",
"quiz": "Apa tujuan rebalancing?",
"options": [
"Menggandakan return",
"Mengembalikan alokasi ke target",
"Menghilangkan pajak",
"Menghindari semua kerugian"
],
"answer": 1,
"explanation": "Rebalancing membantu mengendalikan alokasi aset agar kembali sesuai rencana."
}

]
},

{
"title": "🧠 MODULE 8 — INVESTOR PSYCHOLOGY",
"description": "Memahami emosi dan bias perilaku saat mengambil keputusan investasi.",
"lessons": [

{
"title": "8.1 — Fear, Greed & FOMO",
"content": r"""
## Psikologi pasar

Harga saham tidak hanya dipengaruhi fundamental, tetapi juga perilaku investor.

### Fear

Ketakutan dapat mendorong investor menjual aset karena khawatir harga akan terus turun.

### Greed

Keserakahan dapat mendorong investor mengambil risiko berlebihan saat pasar sedang naik.

### FOMO

Fear of Missing Out adalah rasa takut tertinggal peluang.

Contoh:
Saham naik 30% dalam beberapa hari. Investor membeli hanya karena melihat orang lain mendapatkan keuntungan.

### Herd Mentality

Mengikuti keputusan mayoritas tanpa melakukan analisis sendiri.

### Cara mengendalikan emosi

1. Buat rencana investasi sebelum membeli.
2. Tentukan alasan kepemilikan.
3. Tetapkan batas alokasi.
4. Hindari keputusan impulsif.
5. Evaluasi berdasarkan data.
6. Jangan menganggap setiap penurunan sebagai peluang otomatis.
""",
"quiz": "Membeli saham hanya karena semua orang membicarakannya disebut apa?",
"options": [
"Value investing",
"FOMO",
"Rebalancing",
"Dividend growth"
],
"answer": 1,
"explanation": "FOMO adalah rasa takut tertinggal peluang yang sering mendorong keputusan impulsif."
},

{
"title": "8.2 — Behavioral Biases",
"content": r"""
## Bias perilaku investor

### Loss Aversion

Kerugian sering terasa lebih menyakitkan dibandingkan kesenangan dari keuntungan dengan jumlah yang sama.

Akibatnya, investor bisa:
- Terlalu cepat menjual saham yang untung.
- Menahan saham rugi tanpa alasan fundamental.
- Menghindari keputusan yang sebenarnya perlu diambil.

### Confirmation Bias

Hanya mencari informasi yang mendukung pendapat sendiri.

Contoh:
Investor menyukai suatu perusahaan lalu hanya membaca berita positif.

### Anchoring Bias

Terlalu terpaku pada satu angka, misalnya harga beli atau ATH.

Harga beli pribadi tidak menentukan nilai wajar perusahaan.

### Recency Bias

Menganggap kondisi terbaru akan terus berlangsung.

Contoh:
Setelah pasar naik selama beberapa bulan, investor menganggap pasar tidak mungkin turun.

### Overconfidence

Terlalu yakin terhadap kemampuan memprediksi pasar.

### Cara mengurangi bias

- Tulis alasan membeli.
- Cari bukti yang bertentangan.
- Gunakan skenario alternatif.
- Evaluasi hasil secara objektif.
- Pisahkan opini dari data.
""",
"quiz": "Terlalu terpaku pada harga beli sendiri merupakan contoh bias apa?",
"options": [
"Anchoring bias",
"FOMO",
"Rebalancing",
"Compound interest"
],
"answer": 0,
"explanation": "Anchoring bias adalah kecenderungan terlalu terpaku pada angka atau informasi awal."
},

{
"title": "8.3 — Building Investor Discipline",
"content": r"""
## Membangun disiplin investasi

Investor yang disiplin tidak harus selalu benar dalam memprediksi pasar.

Yang penting adalah memiliki proses pengambilan keputusan yang konsisten.

### Investment Policy Statement (IPS)

IPS adalah dokumen yang menjelaskan aturan investasi pribadi.

Isi IPS dapat mencakup:
- Tujuan investasi.
- Jangka waktu.
- Target alokasi.
- Batas risiko.
- Kebutuhan likuiditas.
- Aturan rebalancing.
- Kondisi untuk menjual investasi.

### Investment Journal

Catat setiap keputusan:

| Pertanyaan | Contoh |
|---|---|
| Mengapa membeli? | Pertumbuhan laba |
| Berapa harga beli? | $100 |
| Risiko utama? | Kompetisi |
| Horizon? | 5 tahun |
| Kapan evaluasi? | Setiap kuartal |

### Review berkala

Evaluasi:
- Apakah fundamental berubah?
- Apakah valuasi berubah?
- Apakah tujuan investasi berubah?
- Apakah risiko portofolio masih sesuai?

Jangan mengubah strategi hanya karena pergerakan harga harian.
""",
"quiz": "Apa fungsi utama Investment Policy Statement?",
"options": [
"Menjamin keuntungan",
"Membuat aturan dan tujuan investasi",
"Memprediksi harga harian",
"Menghilangkan volatilitas"
],
"answer": 1,
"explanation": "IPS membantu investor memiliki pedoman yang konsisten."
}

]
},

{
"title": "🚀 MODULE 9 — INVESTMENT STRATEGIES",
"description": "Mengenal berbagai pendekatan investasi dan cara menggunakannya.",
"lessons": [

{
"title": "9.1 — Buy and Hold, DCA & Lump Sum",
"content": r"""
## Buy and Hold

Strategi membeli aset berkualitas dan memegangnya dalam jangka panjang selama alasan investasi tetap berlaku.

Kelebihan:
- Tidak membutuhkan transaksi terus-menerus.
- Dapat mengikuti pertumbuhan bisnis.
- Mengurangi keputusan impulsif.

Risiko:
- Fundamental perusahaan bisa memburuk.
- Valuasi awal terlalu tinggi.
- Perusahaan bisa kehilangan daya saing.

## Dollar Cost Averaging (DCA)

DCA adalah menginvestasikan jumlah uang tetap secara berkala.

Contoh:
Investasi $500 setiap bulan tanpa bergantung pada harga saat itu.

Kelebihan:
- Membentuk disiplin.
- Mengurangi ketergantungan pada satu titik pembelian.

Kekurangan:
- Tidak menjamin harga beli lebih murah.
- Jika pasar terus naik, sebagian modal mungkin terlambat diinvestasikan.

## Lump Sum

Menginvestasikan modal sekaligus.

Kelebihan:
- Seluruh modal langsung mendapatkan eksposur pasar.

Risiko:
- Risiko timing lebih besar jika pembelian dilakukan sebelum penurunan.

### Memilih strategi

Pertimbangkan:
- Jangka waktu.
- Kondisi pasar.
- Dana darurat.
- Toleransi risiko.
- Kebutuhan likuiditas.

Tidak ada satu metode yang selalu unggul pada setiap kondisi.
""",
"quiz": "Apa arti DCA?",
"options": [
"Membeli semua aset sekaligus",
"Menginvestasikan jumlah tetap secara berkala",
"Menjual aset setiap bulan",
"Menghitung nilai perusahaan"
],
"answer": 1,
"explanation": "DCA adalah investasi berkala dengan nominal yang telah ditentukan."
},

{
"title": "9.2 — Value, Growth & Momentum Investing",
"content": r"""
## Value Investing

Mencari perusahaan yang harga pasarnya dianggap lebih rendah daripada estimasi nilai intrinsiknya.

Fokus:
- Fundamental.
- Valuasi.
- Margin of Safety.
- Kualitas bisnis.

## Growth Investing

Berfokus pada perusahaan yang memiliki potensi pertumbuhan pendapatan dan laba tinggi.

Fokus:
- Pertumbuhan revenue.
- Pertumbuhan EPS.
- Ukuran pasar.
- Keunggulan kompetitif.
- Kemampuan ekspansi.

Risiko: ekspektasi pertumbuhan yang terlalu tinggi dapat membuat valuasi rentan.

## Momentum Investing

Menggunakan kekuatan tren harga sebagai dasar strategi.

Fokus:
- Relative strength.
- Tren harga.
- Volume.
- Breakout.
- Manajemen risiko.

Momentum dapat berbalik dengan cepat.

### Perbandingan

| Strategi | Fokus utama |
|---|---|
| Value | Harga relatif terhadap nilai |
| Growth | Pertumbuhan bisnis |
| Momentum | Tren pergerakan harga |
| Dividend | Pendapatan distribusi |
| Index | Eksposur ke indeks pasar |

Strategi dapat digabungkan, tetapi harus memiliki aturan yang jelas.
""",
"quiz": "Strategi yang berfokus pada tren dan kekuatan pergerakan harga disebut apa?",
"options": [
"Value investing",
"Momentum investing",
"Dividend investing",
"Index investing"
],
"answer": 1,
"explanation": "Momentum investing memanfaatkan tren dan kekuatan pergerakan harga."
},

{
"title": "9.3 — Economic Indicators & Market Cycles",
"content": r"""
## Faktor ekonomi yang memengaruhi saham

### Interest Rates

Suku bunga memengaruhi biaya pinjaman, valuasi, dan pilihan investasi.

Kenaikan suku bunga dapat menekan valuasi aset tertentu, terutama ketika ekspektasi arus kasnya berada jauh di masa depan.

### Inflation

Inflasi adalah kenaikan tingkat harga barang dan jasa secara umum.

Inflasi dapat memengaruhi:
- Biaya produksi.
- Daya beli konsumen.
- Margin keuntungan.
- Kebijakan bank sentral.

### GDP Growth

GDP mengukur nilai barang dan jasa yang diproduksi suatu negara.

Pertumbuhan GDP dapat memberikan gambaran aktivitas ekonomi, tetapi tidak langsung menentukan kinerja setiap perusahaan.

### Employment Data

Data tenaga kerja membantu menggambarkan kondisi pasar tenaga kerja dan ekonomi.

### Federal Reserve

The Fed menetapkan kebijakan moneter Amerika Serikat.

Keputusan dan komunikasi The Fed dapat memengaruhi:
- Treasury yields.
- Nilai dolar.
- Biaya pinjaman.
- Valuasi saham.

### Earnings Season

Perusahaan publik secara berkala melaporkan kinerja keuangan.

Investor memperhatikan:
- Actual earnings.
- Revenue.
- Guidance.
- Analyst expectations.

Harga saham dapat turun meskipun laba naik jika hasilnya di bawah ekspektasi pasar.
""",
"quiz": "Apa yang biasanya dilakukan investor saat earnings season?",
"options": [
"Mengabaikan laporan perusahaan",
"Menganalisis hasil dan guidance perusahaan",
"Hanya melihat harga emas",
"Menghitung jumlah pemegang saham"
],
"answer": 1,
"explanation": "Earnings season adalah periode penting untuk mengevaluasi kinerja dan prospek perusahaan."
}

]
},

{
"title": "📖 MODULE 10 — FINANCIAL GLOSSARY",
"description": "Kamus istilah penting yang sering digunakan dalam dunia investasi.",
"lessons": [

{
"title": "10.1 — Stock Market Terms",
"content": r"""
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
| Volume | Jumlah unit yang diperdagangkan |
| Liquidity | Kemudahan transaksi tanpa dampak harga besar |
| Market Cap | Kapitalisasi pasar |
| Float | Saham yang tersedia untuk diperdagangkan |
| Shares Outstanding | Total saham beredar |
| Dilution | Bertambahnya jumlah saham sehingga kepemilikan relatif terdilusi |
| Volatility | Besarnya fluktuasi harga |
| Drawdown | Penurunan dari puncak nilai sebelumnya |
| Correction | Penurunan pasar yang cukup berarti |
| Bear Market | Pasar dalam tren penurunan besar |
| Bull Market | Pasar dalam tren kenaikan |

### Contoh penggunaan

Jika saham membuat ATH baru, artinya harga mencapai level tertinggi sepanjang sejarah perdagangan yang tercatat.

ATH tidak otomatis berarti saham harus dijual.
""",
"quiz": "Apa arti ATH?",
"options": [
"Average Trading Hours",
"All-Time High",
"Annual Total Holdings",
"Asset Trading History"
],
"answer": 1,
"explanation": "ATH adalah harga tertinggi sepanjang sejarah perdagangan."
},

{
"title": "10.2 — Financial & Valuation Terms",
"content": r"""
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
| Intrinsic Value | Estimasi nilai intrinsik |
| Margin of Safety | Selisih nilai intrinsik dengan harga pasar |
| Payout Ratio | Persentase laba yang dibagikan sebagai dividen |

### Istilah ETF

| Istilah | Arti |
|---|---|
| ETF | Exchange Traded Fund |
| Index | Indeks pasar |
| AUM | Assets Under Management |
| Expense Ratio | Biaya operasional dana |
| NAV | Net Asset Value |
| Tracking Error | Penyimpangan terhadap indeks acuan |
| Holdings | Aset yang dimiliki ETF |
| Rebalancing | Penyesuaian kembali alokasi |

### Istilah return

| Istilah | Arti |
|---|---|
| Capital Gain | Keuntungan kenaikan harga |
| Dividend Yield | Rasio dividen terhadap harga |
| Total Return | Gabungan perubahan harga dan distribusi |
| Compounding | Pertumbuhan hasil yang diinvestasikan kembali |
| Real Return | Return setelah memperhitungkan inflasi |
| Nominal Return | Return sebelum penyesuaian inflasi |
""",
"quiz": "Apa kepanjangan CAGR?",
"options": [
"Capital Asset Growth Rate",
"Compound Annual Growth Rate",
"Current Annual Gain Ratio",
"Corporate Annual Growth Return"
],
"answer": 1,
"explanation": "CAGR adalah Compound Annual Growth Rate."
},

{
"title": "10.3 — Portfolio & Investment Terms",
"content": r"""
## Istilah manajemen portofolio

| Istilah | Arti |
|---|---|
| Portfolio | Kumpulan aset investasi |
| Asset Allocation | Pembagian modal antar kelas aset |
| Diversification | Penyebaran investasi |
| Rebalancing | Mengembalikan alokasi ke target |
| Position Sizing | Menentukan ukuran posisi |
| Risk Tolerance | Kemampuan dan kesediaan menerima risiko |
| Time Horizon | Jangka waktu investasi |
| Emergency Fund | Dana darurat |
| DCA | Dollar Cost Averaging |
| Lump Sum | Investasi sekaligus |
| Buy and Hold | Membeli dan memegang jangka panjang |
| DRIP | Dividend Reinvestment Plan |
| Benchmark | Tolok ukur kinerja |
| Correlation | Hubungan pergerakan dua aset |
| Hedging | Strategi mengurangi risiko tertentu |

### Contoh penerapan

Investor memiliki:
- 60% saham.
- 30% obligasi.
- 10% kas.

Ini adalah contoh asset allocation.

Jika kenaikan saham membuat alokasi berubah menjadi 75%, investor dapat mengevaluasi apakah perlu melakukan rebalancing.

### Catatan

Istilah investasi sering digunakan secara berbeda oleh penyedia data. Selalu periksa definisi dan metode perhitungan sebelum membandingkan angka.
""",
"quiz": "Apa istilah untuk membagi modal ke saham, obligasi, dan kas?",
"options": [
"Asset Allocation",
"Market Timing",
"Stock Splitting",
"Short Selling"
],
"answer": 0,
"explanation": "Asset allocation adalah pembagian investasi ke berbagai kelas aset."
}

]
}

]


# =========================================================
# VISUAL LEARNING SYSTEM — 30 LESSONS
# =========================================================

from html import escape

VISUAL_GUIDES = {
    "1.1 — What Is a Stock?": {
        "title": "How Stock Ownership Works",
        "subtitle": "Ketika membeli saham, kamu memiliki sebagian kecil perusahaan.",
        "steps": [
            ("🏢 COMPANY", "Perusahaan menerbitkan saham."),
            ("📊 SHARES", "Kepemilikan dibagi menjadi lembar saham."),
            ("👤 INVESTOR", "Investor membeli sebagian saham."),
            ("💰 RETURN", "Potensi keuntungan dari capital gain dan dividen.")
        ],
        "takeaway": "Membeli saham berarti membeli sebagian kepemilikan bisnis."
    },
    "1.2 — How the Stock Market Works": {
        "title": "How Stock Trading Works",
        "subtitle": "Transaksi terjadi ketika penawaran pembeli dan penjual bertemu.",
        "steps": [
            ("👤 BUYER", "Mengajukan harga Bid."),
            ("⚖️ ORDER BOOK", "Sistem mencocokkan order."),
            ("👤 SELLER", "Mengajukan harga Ask."),
            ("🤝 TRADE", "Transaksi terjadi ketika harga cocok.")
        ],
        "takeaway": "Bid adalah penawaran pembeli. Ask adalah permintaan penjual."
    },
    "1.3 — Types of Stocks & Market Cycles": {
        "title": "Stock Categories & Market Cycles",
        "subtitle": "Saham memiliki karakteristik berbeda dan pasar bergerak dalam siklus.",
        "steps": [
            ("📈 GROWTH", "Fokus pada pertumbuhan bisnis."),
            ("💎 VALUE", "Fokus pada harga dibanding nilai."),
            ("💵 DIVIDEND", "Fokus pada distribusi dividen."),
            ("🔄 MARKET CYCLE", "Bull, correction, bear, dan recovery.")
        ],
        "takeaway": "Jenis saham dan kondisi pasar perlu disesuaikan dengan strategi."
    },
    "2.1 — Understanding Financial Statements": {
        "title": "The Three Financial Statements",
        "subtitle": "Tiga laporan ini membantu melihat kondisi perusahaan dari sisi berbeda.",
        "steps": [
            ("📊 INCOME STATEMENT", "Pendapatan, biaya, dan laba."),
            ("🏦 BALANCE SHEET", "Aset, utang, dan ekuitas."),
            ("💵 CASH FLOW", "Uang masuk dan keluar."),
            ("🔍 ANALYSIS", "Baca ketiganya secara bersamaan.")
        ],
        "takeaway": "Perusahaan yang mencatat laba belum tentu menghasilkan kas yang kuat."
    },
    "2.2 — Revenue, Earnings & Profitability": {
        "title": "From Revenue to Net Income",
        "subtitle": "Lihat bagaimana pendapatan berubah menjadi laba bersih.",
        "steps": [
            ("REVENUE", "Total pendapatan penjualan."),
            ("GROSS PROFIT", "Revenue dikurangi cost of revenue."),
            ("OPERATING INCOME", "Laba setelah biaya operasional."),
            ("NET INCOME", "Laba setelah seluruh beban dan pajak.")
        ],
        "takeaway": "Pertumbuhan pendapatan perlu diikuti kemampuan menghasilkan laba."
    },
    "2.3 — Financial Ratios & Business Quality": {
        "title": "Understanding Financial Ratios",
        "subtitle": "Setiap rasio menjawab pertanyaan yang berbeda tentang bisnis.",
        "steps": [
            ("P/E", "Berapa harga yang dibayar dibanding laba?"),
            ("ROE", "Seberapa efektif ekuitas menghasilkan laba?"),
            ("D/E", "Seberapa besar utang dibanding ekuitas?"),
            ("FCF", "Berapa kas tersisa setelah belanja modal?")
        ],
        "takeaway": "Jangan menilai perusahaan hanya menggunakan satu rasio."
    },
    "3.1 — Candlestick & Price Charts": {
        "title": "Anatomy of a Candlestick",
        "subtitle": "Candlestick menunjukkan empat informasi harga dalam satu periode.",
        "candle": True,
        "steps": [
            ("OPEN", "Harga saat periode dimulai."),
            ("HIGH", "Harga tertinggi selama periode."),
            ("LOW", "Harga terendah selama periode."),
            ("CLOSE", "Harga saat periode berakhir.")
        ],
        "takeaway": "Body menunjukkan jarak Open dan Close. Wick menunjukkan rentang High dan Low."
    },
    "3.2 — Trend, Support & Resistance": {
        "title": "Reading Market Trends",
        "subtitle": "Struktur harga membantu mengidentifikasi arah tren.",
        "steps": [
            ("📈 UPTREND", "Higher High dan Higher Low."),
            ("📉 DOWNTREND", "Lower High dan Lower Low."),
            ("↔️ SIDEWAYS", "Harga bergerak dalam rentang."),
            ("🚀 BREAKOUT", "Harga menembus resistance.")
        ],
        "takeaway": "Support dan resistance adalah area, bukan jaminan harga akan berbalik."
    },
    "3.3 — Technical Indicators": {
        "title": "Technical Indicator Dashboard",
        "subtitle": "Indikator membantu membaca tren, momentum, dan volatilitas.",
        "steps": [
            ("SMA / EMA", "Mengukur rata-rata harga."),
            ("RSI", "Mengukur momentum harga."),
            ("MACD", "Membantu membaca perubahan momentum."),
            ("BOLLINGER", "Menggambarkan volatilitas harga.")
        ],
        "takeaway": "Indikator adalah alat bantu analisis, bukan alat prediksi yang selalu benar."
    },
    "4.1 — Intrinsic Value & Margin of Safety": {
        "title": "Market Price vs Intrinsic Value",
        "subtitle": "Harga pasar tidak selalu sama dengan estimasi nilai bisnis.",
        "steps": [
            ("💎 INTRINSIC VALUE", "Estimasi nilai wajar saham."),
            ("📉 MARKET PRICE", "Harga saham di pasar."),
            ("🛡️ MARGIN OF SAFETY", "Jarak antara nilai intrinsik dan harga."),
            ("🎯 DECISION", "Evaluasi apakah harga memberi ruang keamanan.")
        ],
        "takeaway": "Saham murah harus dinilai berdasarkan fundamental, bukan sekadar harga yang turun."
    },
    "4.2 — P/E, PEG & Relative Valuation": {
        "title": "How Relative Valuation Works",
        "subtitle": "Bandingkan valuasi perusahaan dengan bisnis sejenis.",
        "steps": [
            ("P/E", "Harga saham dibanding laba per saham."),
            ("FORWARD P/E", "Harga dibanding estimasi laba."),
            ("PEG", "P/E dibanding pertumbuhan laba."),
            ("COMPARISON", "Bandingkan dengan perusahaan sejenis.")
        ],
        "takeaway": "P/E rendah tidak otomatis murah dan P/E tinggi tidak otomatis mahal."
    },
    "4.3 — Discounted Cash Flow (DCF)": {
        "title": "How DCF Valuation Works",
        "subtitle": "Arus kas masa depan dihitung kembali ke nilai saat ini.",
        "steps": [
            ("1. FORECAST", "Proyeksikan arus kas masa depan."),
            ("2. DISCOUNT", "Gunakan discount rate."),
            ("3. PRESENT VALUE", "Hitung nilai sekarang."),
            ("4. VALUATION", "Estimasi nilai perusahaan.")
        ],
        "takeaway": "Hasil DCF sangat bergantung pada asumsi pertumbuhan dan discount rate."
    },
    "5.1 — What Is an ETF?": {
        "title": "Inside an ETF",
        "subtitle": "Satu ETF dapat memberikan eksposur ke banyak aset.",
        "steps": [
            ("👤 INVESTOR", "Membeli unit ETF."),
            ("📦 ETF FUND", "Dana mengelola kumpulan aset."),
            ("🏢 HOLDINGS", "ETF memiliki saham atau obligasi."),
            ("📊 EXPOSURE", "Investor memperoleh eksposur ke aset tersebut.")
        ],
        "takeaway": "ETF mempermudah diversifikasi, tetapi tetap memiliki risiko investasi."
    },
    "5.2 — Index Investing & Diversification": {
        "title": "Index Investing & Diversification",
        "subtitle": "Indeks mengukur sekumpulan aset, sedangkan ETF dapat mengikuti indeks tersebut.",
        "steps": [
            ("📋 INDEX", "Mengukur kinerja kumpulan saham."),
            ("📦 INDEX ETF", "Mengikuti aturan indeks."),
            ("🌎 DIVERSIFICATION", "Eksposur ke banyak perusahaan."),
            ("⚖️ CORRELATION", "Memahami hubungan pergerakan aset.")
        ],
        "takeaway": "Memiliki banyak ETF belum tentu terdiversifikasi jika holdings-nya saling tumpang tindih."
    },
    "5.3 — Expense Ratio, AUM & ETF Selection": {
        "title": "How to Evaluate an ETF",
        "subtitle": "Jangan hanya melihat harga per unit ETF.",
        "steps": [
            ("💸 EXPENSE RATIO", "Biaya operasional tahunan."),
            ("🏦 AUM", "Total aset yang dikelola."),
            ("🔄 TRACKING", "Seberapa dekat kinerja dengan indeks."),
            ("📊 LIQUIDITY", "Kemudahan membeli dan menjual.")
        ],
        "takeaway": "Periksa biaya, holdings, likuiditas, dan indeks acuan."
    },
    "6.1 — Dividend Fundamentals": {
        "title": "How Dividend Payments Work",
        "subtitle": "Perusahaan dapat membagikan sebagian keuntungan atau kas kepada pemegang saham.",
        "steps": [
            ("🏢 COMPANY", "Perusahaan menetapkan dividen."),
            ("📅 EX-DIVIDEND", "Tanggal penting untuk hak dividen."),
            ("📋 RECORD DATE", "Perusahaan mencatat pemegang saham."),
            ("💵 PAYMENT", "Dividen dibayarkan.")
        ],
        "takeaway": "Dividend yield dihitung dari dividen tahunan dibagi harga saham."
    },
    "6.2 — Payout Ratio & Dividend Growth": {
        "title": "Understanding Dividend Sustainability",
        "subtitle": "Dividen harus dinilai berdasarkan kemampuan perusahaan membayarnya.",
        "steps": [
            ("NET INCOME", "Laba bersih perusahaan."),
            ("DIVIDENDS", "Jumlah laba yang dibagikan."),
            ("PAYOUT RATIO", "Persentase laba yang dibagikan."),
            ("SUSTAINABILITY", "Evaluasi kemampuan membayar dividen.")
        ],
        "takeaway": "Yield tinggi tidak selalu berarti dividen aman."
    },
    "6.3 — Dividend Reinvestment & Total Return": {
        "title": "How Compounding Works",
        "subtitle": "Hasil investasi yang diinvestasikan kembali dapat menghasilkan pertumbuhan berlipat.",
        "steps": [
            ("💰 INITIAL CAPITAL", "Modal awal investasi."),
            ("📈 RETURN", "Harga naik dan/atau menerima distribusi."),
            ("🔄 REINVEST", "Hasil diinvestasikan kembali."),
            ("🌱 COMPOUNDING", "Pertumbuhan berasal dari modal dan hasil sebelumnya.")
        ],
        "takeaway": "Total return mencakup perubahan harga dan distribusi investasi."
    },
    "7.1 — Investment Risk & Volatility": {
        "title": "Understanding Investment Risk",
        "subtitle": "Risiko investasi memiliki beberapa sumber.",
        "steps": [
            ("🌎 MARKET RISK", "Risiko pasar secara umum."),
            ("🏢 COMPANY RISK", "Risiko dari bisnis perusahaan."),
            ("💱 CURRENCY RISK", "Risiko perubahan nilai tukar."),
            ("💧 LIQUIDITY RISK", "Risiko sulit menjual pada harga wajar.")
        ],
        "takeaway": "Volatilitas bukan satu-satunya ukuran risiko."
    },
    "7.2 — Drawdown & Position Sizing": {
        "title": "The Impact of Portfolio Drawdown",
        "subtitle": "Semakin besar kerugian, semakin besar return yang dibutuhkan untuk pulih.",
        "steps": [
            ("PEAK", "Portofolio mencapai $100.000."),
            ("DECLINE", "Portofolio turun menjadi $70.000."),
            ("DRAWDOWN", "Penurunan sebesar 30%."),
            ("RECOVERY", "Dibutuhkan kenaikan sekitar 42,9% untuk kembali.")
        ],
        "takeaway": "Mengendalikan ukuran posisi dapat membantu menghindari kerugian yang terlalu besar."
    },
    "7.3 — Asset Allocation & Rebalancing": {
        "title": "Portfolio Allocation & Rebalancing",
        "subtitle": "Alokasi aset perlu disesuaikan dengan tujuan dan risiko.",
        "steps": [
            ("📈 STOCKS", "Contoh target 60%."),
            ("🏦 BONDS", "Contoh target 30%."),
            ("💵 CASH", "Contoh target 10%."),
            ("⚖️ REBALANCE", "Kembalikan alokasi ke target.")
        ],
        "takeaway": "Rebalancing membantu menjaga risiko portofolio sesuai rencana."
    },
    "8.1 — Fear, Greed & FOMO": {
        "title": "The Emotional Market Cycle",
        "subtitle": "Emosi dapat memengaruhi keputusan membeli dan menjual.",
        "steps": [
            ("😨 FEAR", "Takut mengalami kerugian."),
            ("😐 UNCERTAINTY", "Ragu menghadapi pergerakan pasar."),
            ("🤑 GREED", "Ingin keuntungan lebih besar."),
            ("🏃 FOMO", "Membeli karena takut tertinggal.")
        ],
        "takeaway": "Keputusan investasi sebaiknya berdasarkan rencana, bukan emosi sesaat."
    },
    "8.2 — Behavioral Biases": {
        "title": "Common Investor Biases",
        "subtitle": "Bias dapat membuat investor salah menilai informasi.",
        "steps": [
            ("⚓ ANCHORING", "Terlalu terpaku pada harga awal."),
            ("🔍 CONFIRMATION", "Hanya mencari informasi pendukung."),
            ("🕒 RECENCY", "Menganggap tren terbaru akan berlanjut."),
            ("💪 OVERCONFIDENCE", "Terlalu yakin pada kemampuan sendiri.")
        ],
        "takeaway": "Cari bukti yang mendukung maupun yang bertentangan dengan keputusanmu."
    },
    "8.3 — Building Investor Discipline": {
        "title": "Build an Investment Process",
        "subtitle": "Disiplin berasal dari proses yang konsisten.",
        "steps": [
            ("🎯 GOALS", "Tentukan tujuan dan jangka waktu."),
            ("📜 IPS", "Buat aturan investasi."),
            ("📝 JOURNAL", "Catat alasan setiap keputusan."),
            ("🔍 REVIEW", "Evaluasi secara berkala.")
        ],
        "takeaway": "Investor tidak harus selalu benar, tetapi perlu memiliki proses yang jelas."
    },
    "9.1 — Buy and Hold, DCA & Lump Sum": {
        "title": "Three Investment Approaches",
        "subtitle": "Tiga strategi memiliki cara masuk pasar yang berbeda.",
        "steps": [
            ("🕰️ BUY & HOLD", "Membeli dan memegang jangka panjang."),
            ("📅 DCA", "Investasi nominal tetap secara berkala."),
            ("💰 LUMP SUM", "Menginvestasikan modal sekaligus."),
            ("⚖️ CHOICE", "Sesuaikan dengan kondisi dan toleransi risiko.")
        ],
        "takeaway": "Tidak ada strategi yang selalu unggul dalam setiap kondisi pasar."
    },
    "9.2 — Value, Growth & Momentum Investing": {
        "title": "Compare Investment Strategies",
        "subtitle": "Setiap strategi menggunakan dasar analisis yang berbeda.",
        "steps": [
            ("💎 VALUE", "Mencari harga relatif terhadap nilai."),
            ("🚀 GROWTH", "Mencari pertumbuhan bisnis."),
            ("📈 MOMENTUM", "Mengikuti kekuatan tren harga."),
            ("💵 DIVIDEND", "Berfokus pada distribusi pendapatan.")
        ],
        "takeaway": "Pilih strategi berdasarkan tujuan dan aturan yang dapat dijalankan."
    },
    "9.3 — Economic Indicators & Market Cycles": {
        "title": "How the Economy Affects Stocks",
        "subtitle": "Data ekonomi dapat memengaruhi bisnis dan ekspektasi investor.",
        "steps": [
            ("🏦 INTEREST RATE", "Memengaruhi biaya pinjaman dan valuasi."),
            ("🛒 INFLATION", "Memengaruhi biaya dan daya beli."),
            ("📊 GDP & JOBS", "Menggambarkan aktivitas ekonomi."),
            ("🏢 EARNINGS", "Menunjukkan kinerja perusahaan.")
        ],
        "takeaway": "Harga saham bereaksi terhadap data dan ekspektasi, bukan data saja."
    },
    "10.1 — Stock Market Terms": {
        "title": "Essential Stock Market Vocabulary",
        "subtitle": "Istilah dasar yang sering ditemukan di platform saham.",
        "steps": [
            ("TICKER", "Kode saham atau ETF."),
            ("ATH", "Harga tertinggi sepanjang sejarah."),
            ("VOLUME", "Jumlah unit yang diperdagangkan."),
            ("MARKET CAP", "Nilai pasar seluruh saham beredar.")
        ],
        "takeaway": "Pahami istilah sebelum menggunakan data untuk mengambil keputusan."
    },
    "10.2 — Financial & Valuation Terms": {
        "title": "Essential Financial Vocabulary",
        "subtitle": "Istilah keuangan membantu membaca laporan dan valuasi.",
        "steps": [
            ("EPS", "Laba per saham."),
            ("P/E", "Harga dibanding laba per saham."),
            ("ROE", "Laba dibanding ekuitas."),
            ("FCF", "Kas setelah belanja modal.")
        ],
        "takeaway": "Setiap metrik memiliki definisi dan keterbatasan masing-masing."
    },
    "10.3 — Portfolio & Investment Terms": {
        "title": "Portfolio Management Vocabulary",
        "subtitle": "Istilah penting untuk mengelola kumpulan investasi.",
        "steps": [
            ("PORTFOLIO", "Kumpulan aset investasi."),
            ("ALLOCATION", "Pembagian modal antar aset."),
            ("DIVERSIFICATION", "Menyebarkan eksposur risiko."),
            ("REBALANCING", "Mengembalikan alokasi ke target.")
        ],
        "takeaway": "Portofolio yang baik harus sesuai tujuan, horizon, dan toleransi risiko."
    }
}


def render_lesson_visual(lesson):

    guide = VISUAL_GUIDES.get(lesson["title"])

    if not guide:
        return

    st.markdown("""
    <style>
    .visual-panel {
        border: 1px solid rgba(128,128,128,0.3);
        border-radius: 14px;
        padding: 18px;
        margin: 12px 0 22px 0;
        background: rgba(128,128,128,0.045);
    }
    .visual-title {
        font-size: 21px;
        font-weight: 850;
        margin-bottom: 4px;
    }
    .visual-subtitle {
        font-size: 13px;
        opacity: 0.72;
        margin-bottom: 18px;
    }
    .visual-step {
        background: rgba(80,120,200,0.10);
        border: 1px solid rgba(128,128,128,0.22);
        border-radius: 10px;
        padding: 13px 9px;
        min-height: 105px;
        text-align: center;
        margin-bottom: 8px;
    }
    .visual-step-title {
        font-size: 13px;
        font-weight: 850;
        margin-bottom: 7px;
    }
    .visual-step-desc {
        font-size: 12px;
        line-height: 1.5;
        opacity: 0.85;
    }
    .visual-takeaway {
        border-left: 4px solid #3B82F6;
        padding: 10px 13px;
        margin-top: 12px;
        background: rgba(59,130,246,0.08);
        border-radius: 5px;
        font-size: 13px;
    }
    .candle-label {
        font-size: 13px;
        font-weight: 700;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown(
        f"""
        <div class="visual-panel">
            <div class="visual-title">📊 {escape(guide['title'])}</div>
            <div class="visual-subtitle">{escape(guide['subtitle'])}</div>
        """,
        unsafe_allow_html=True
    )

    if guide.get("candle"):

        st.markdown("""
        <div style="display:flex;justify-content:center;align-items:center;
                    gap:30px;flex-wrap:wrap;padding:10px 0 20px;">

            <div style="text-align:center;">
                <div style="font-weight:800;margin-bottom:8px;">🟢 BULLISH</div>
                <svg width="130" height="210" viewBox="0 0 130 210">
                    <line x1="65" y1="15" x2="65" y2="195"
                          stroke="#16A34A" stroke-width="4"/>
                    <rect x="42" y="65" width="46" height="85"
                          fill="#16A34A" rx="2"/>
                    <text x="72" y="13" font-size="11" fill="currentColor">HIGH</text>
                    <text x="72" y="62" font-size="11" fill="currentColor">CLOSE</text>
                    <text x="72" y="164" font-size="11" fill="currentColor">OPEN</text>
                    <text x="72" y="205" font-size="11" fill="currentColor">LOW</text>
                </svg>
                <div style="font-size:12px;opacity:.75;">Close lebih tinggi dari Open</div>
            </div>

            <div style="text-align:center;">
                <div style="font-weight:800;margin-bottom:8px;">🔴 BEARISH</div>
                <svg width="130" height="210" viewBox="0 0 130 210">
                    <line x1="65" y1="15" x2="65" y2="195"
                          stroke="#DC2626" stroke-width="4"/>
                    <rect x="42" y="65" width="46" height="85"
                          fill="#DC2626" rx="2"/>
                    <text x="72" y="13" font-size="11" fill="currentColor">HIGH</text>
                    <text x="72" y="62" font-size="11" fill="currentColor">OPEN</text>
                    <text x="72" y="164" font-size="11" fill="currentColor">CLOSE</text>
                    <text x="72" y="205" font-size="11" fill="currentColor">LOW</text>
                </svg>
                <div style="font-size:12px;opacity:.75;">Close lebih rendah dari Open</div>
            </div>

        </div>
        """, unsafe_allow_html=True)

    cols = st.columns(4)

    for index, item in enumerate(guide["steps"]):

        with cols[index]:

            st.markdown(
                f"""
                <div class="visual-step">
                    <div class="visual-step-title">{escape(item[0])}</div>
                    <div class="visual-step-desc">{escape(item[1])}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.markdown(
        f"""
        <div class="visual-takeaway">
            <b>💡 KEY TAKEAWAY</b><br>
            {escape(guide['takeaway'])}
        </div>
        </div>
        """,
        unsafe_allow_html=True
    )
# =========================================================
# VISUAL LEARNING ENGINE — 30 LESSONS
# =========================================================

VISUAL_LESSONS = {

    # MODULE 1
    (0, 0): {
        "title": "How Stock Ownership Works",
        "subtitle": "Saat membeli saham, kamu memiliki sebagian kecil perusahaan.",
        "steps": ["Company", "Shares", "Investor", "Ownership"],
        "description": "Perusahaan menerbitkan saham. Investor membeli saham dan memperoleh bagian kepemilikan."
    },
    (0, 1): {
        "title": "How the Stock Market Works",
        "subtitle": "Transaksi terjadi ketika harga pembeli dan penjual cocok.",
        "steps": ["Buyer", "Bid / Ask", "Exchange", "Seller"],
        "description": "Bursa mempertemukan order pembeli dan penjual hingga transaksi dapat terjadi."
    },
    (0, 2): {
        "title": "Stock Types & Market Cycles",
        "subtitle": "Saham dan pasar memiliki karakteristik serta siklus berbeda.",
        "steps": ["Bull Market", "Correction", "Bear Market", "Recovery"],
        "description": "Pasar dapat bergerak naik, terkoreksi, turun, kemudian pulih kembali."
    },

    # MODULE 2
    (1, 0): {
        "title": "The Three Financial Statements",
        "subtitle": "Tiga laporan utama untuk memahami kesehatan perusahaan.",
        "steps": ["Income Statement", "Balance Sheet", "Cash Flow", "Business Health"],
        "description": "Laporan laba rugi menunjukkan profit, neraca menunjukkan posisi keuangan, dan arus kas menunjukkan pergerakan uang."
    },
    (1, 1): {
        "title": "Revenue to Net Income",
        "subtitle": "Bagaimana pendapatan berubah menjadi laba bersih.",
        "steps": ["Revenue $1,000", "Gross Profit $600", "Operating Income $250", "Net Income $180"],
        "description": "Setiap tahap memperhitungkan biaya yang berbeda sampai menghasilkan laba bersih."
    },
    (1, 2): {
        "title": "Financial Ratios",
        "subtitle": "Rasio membantu mengukur kualitas dan kesehatan bisnis.",
        "steps": ["P/E: Valuation", "ROE: Profitability", "D/E: Debt", "FCF: Cash"],
        "description": "Jangan menilai perusahaan menggunakan satu rasio saja. Gabungkan valuasi, profitabilitas, utang, dan arus kas."
    },

    # MODULE 3
    (2, 0): {
        "title": "Candlestick Anatomy",
        "subtitle": "Satu candle menunjukkan Open, High, Low, dan Close.",
        "steps": ["HIGH", "OPEN", "CLOSE", "LOW"],
        "description": "Body menunjukkan jarak open dan close. Wick menunjukkan harga tertinggi dan terendah."
    },
    (2, 1): {
        "title": "Trend, Support & Resistance",
        "subtitle": "Mengenali arah tren dan area penting pada grafik.",
        "steps": ["Support", "Uptrend", "Resistance", "Breakout"],
        "description": "Support merupakan area yang berpotensi menahan penurunan. Resistance merupakan area yang berpotensi menahan kenaikan."
    },
    (2, 2): {
        "title": "Technical Indicators",
        "subtitle": "Indikator membantu membaca tren, momentum, dan volatilitas.",
        "steps": ["Moving Average", "RSI", "MACD", "Bollinger Bands"],
        "description": "Setiap indikator memiliki fungsi berbeda dan tidak menjamin prediksi harga yang benar."
    },

    # MODULE 4
    (3, 0): {
        "title": "Intrinsic Value & Margin of Safety",
        "subtitle": "Bandingkan estimasi nilai bisnis dengan harga pasar.",
        "steps": ["Intrinsic Value $150", "Market Price $120", "Difference $30", "MOS 20%"],
        "description": "Margin of Safety memberi ruang terhadap kesalahan estimasi nilai intrinsik."
    },
    (3, 1): {
        "title": "Understanding P/E & PEG",
        "subtitle": "Menghubungkan harga saham dengan laba dan pertumbuhan.",
        "steps": ["Share Price $150", "EPS $5", "P/E 30x", "Growth 15%"],
        "description": "P/E mengukur harga relatif terhadap laba. PEG menghubungkan P/E dengan estimasi pertumbuhan laba."
    },
    (3, 2): {
        "title": "Discounted Cash Flow",
        "subtitle": "Uang masa depan dihitung kembali ke nilai saat ini.",
        "steps": ["Future Cash Flow $110", "Discount Rate 10%", "Present Value", "$100"],
        "description": "DCF mendiskontokan arus kas masa depan menggunakan discount rate."
    },

    # MODULE 5
    (4, 0): {
        "title": "How an ETF Works",
        "subtitle": "Satu ETF dapat memberikan eksposur ke banyak aset.",
        "steps": ["Investor", "ETF Fund", "Stock A", "Stock B / C"],
        "description": "ETF mengumpulkan aset dalam satu produk yang unitnya dapat diperdagangkan di bursa."
    },
    (4, 1): {
        "title": "Index Investing & Diversification",
        "subtitle": "Diversifikasi menyebarkan investasi ke beberapa aset.",
        "steps": ["US Stocks", "International", "Bonds", "Cash"],
        "description": "Portofolio yang memiliki beberapa kelas aset dapat mengurangi ketergantungan pada satu jenis investasi."
    },
    (4, 2): {
        "title": "ETF Cost & Selection",
        "subtitle": "Biaya kecil tetap berpengaruh dalam jangka panjang.",
        "steps": ["Expense Ratio", "AUM", "Liquidity", "Tracking Error"],
        "description": "Periksa biaya, ukuran dana, likuiditas, dan seberapa dekat kinerja ETF dengan indeks acuannya."
    },

    # MODULE 6
    (5, 0): {
        "title": "Dividend Payment Process",
        "subtitle": "Memahami proses pembayaran dividen.",
        "steps": ["Declaration", "Ex-Dividend", "Record Date", "Payment Date"],
        "description": "Perusahaan mengumumkan dividen, menentukan tanggal penting, lalu membayarkannya kepada investor yang memenuhi syarat."
    },
    (5, 1): {
        "title": "Dividend Payout Ratio",
        "subtitle": "Berapa bagian laba perusahaan yang dibagikan?",
        "steps": ["Net Income $200M", "Dividend $100M", "Retained $100M", "Payout 50%"],
        "description": "Payout ratio membantu menilai kemampuan dan kebijakan perusahaan dalam membayar dividen."
    },
    (5, 2): {
        "title": "Dividend Reinvestment & Compounding",
        "subtitle": "Dividen dapat digunakan untuk menambah kepemilikan investasi.",
        "steps": ["Own Shares", "Receive Dividend", "Reinvest", "More Shares"],
        "description": "Reinvestasi dapat menghasilkan compounding karena hasil investasi kembali menghasilkan potensi return."
    },

    # MODULE 7
    (6, 0): {
        "title": "Types of Investment Risk",
        "subtitle": "Investasi memiliki berbagai sumber risiko.",
        "steps": ["Market Risk", "Company Risk", "Currency Risk", "Liquidity Risk"],
        "description": "Memahami sumber risiko membantu investor menentukan alokasi dan strategi yang sesuai."
    },
    (6, 1): {
        "title": "Drawdown & Position Sizing",
        "subtitle": "Kerugian besar membutuhkan return lebih besar untuk pulih.",
        "steps": ["Portfolio $100K", "Decline 10%", "Value $90K", "Recovery +11.1%"],
        "description": "Drawdown mengukur penurunan dari puncak. Position sizing membantu mengontrol besarnya eksposur."
    },
    (6, 2): {
        "title": "Asset Allocation",
        "subtitle": "Contoh pembagian portofolio investasi.",
        "steps": ["Stocks 60%", "Bonds 30%", "Cash 10%", "Rebalance"],
        "description": "Rebalancing mengembalikan alokasi portofolio ke target yang telah ditentukan."
    },

    # MODULE 8
    (7, 0): {
        "title": "Fear, Greed & FOMO",
        "subtitle": "Emosi dapat memengaruhi keputusan investasi.",
        "steps": ["Market Rises", "Greed", "FOMO Buying", "Market Falls"],
        "description": "Mengejar harga karena takut tertinggal dapat membuat investor membeli tanpa analisis."
    },
    (7, 1): {
        "title": "Behavioral Biases",
        "subtitle": "Kenali kesalahan berpikir yang sering dialami investor.",
        "steps": ["Loss Aversion", "Confirmation Bias", "Anchoring", "Overconfidence"],
        "description": "Mengenali bias membantu investor mengambil keputusan yang lebih objektif."
    },
    (7, 2): {
        "title": "Building Investor Discipline",
        "subtitle": "Keputusan investasi membutuhkan aturan yang konsisten.",
        "steps": ["Investment Plan", "Research", "Investment Journal", "Review"],
        "description": "Rencana dan jurnal investasi membantu mengevaluasi keputusan berdasarkan alasan dan data."
    },

    # MODULE 9
    (8, 0): {
        "title": "DCA vs Lump Sum",
        "subtitle": "Dua pendekatan berbeda dalam menginvestasikan modal.",
        "steps": ["DCA Monthly", "Fixed Amount", "Lump Sum", "One-Time Investment"],
        "description": "DCA menginvestasikan dana secara berkala, sedangkan lump sum menginvestasikan modal sekaligus."
    },
    (8, 1): {
        "title": "Value, Growth & Momentum",
        "subtitle": "Tiga pendekatan untuk memilih investasi.",
        "steps": ["Value: Price", "Growth: Business", "Momentum: Trend", "Risk Control"],
        "description": "Setiap strategi memiliki fokus dan risiko yang berbeda."
    },
    (8, 2): {
        "title": "Economic Indicators",
        "subtitle": "Kondisi ekonomi dapat memengaruhi pasar saham.",
        "steps": ["Inflation", "Interest Rates", "GDP & Jobs", "Company Earnings"],
        "description": "Investor perlu melihat hubungan ekonomi, kebijakan bank sentral, dan kinerja perusahaan."
    },

    # MODULE 10
    (9, 0): {
        "title": "Stock Market Vocabulary",
        "subtitle": "Istilah dasar yang sering muncul saat membaca pasar saham.",
        "steps": ["Ticker", "Bid / Ask", "Volume", "Market Cap"],
        "description": "Istilah ini membantu investor memahami informasi perdagangan saham."
    },
    (9, 1): {
        "title": "Financial & Valuation Vocabulary",
        "subtitle": "Istilah untuk memahami laporan dan valuasi perusahaan.",
        "steps": ["Revenue", "Net Income", "EPS", "P/E Ratio"],
        "description": "Memahami istilah keuangan merupakan langkah awal membaca kualitas dan valuasi perusahaan."
    },
    (9, 2): {
        "title": "Portfolio Vocabulary",
        "subtitle": "Istilah penting dalam pengelolaan portofolio.",
        "steps": ["Portfolio", "Allocation", "Diversification", "Rebalancing"],
        "description": "Istilah ini menjelaskan bagaimana aset disusun, disebarkan, dan disesuaikan."
    }
}


def render_lesson_visual(module_index, lesson_index):

    visual = VISUAL_LESSONS.get((module_index, lesson_index))

    if not visual:
        return

    st.markdown("""
    <style>
    .visual-panel {
        border: 1px solid rgba(128,128,128,0.3);
        border-radius: 16px;
        padding: 22px;
        margin: 12px 0 24px 0;
        background: rgba(100,120,160,0.06);
    }

    .visual-heading {
        font-size: 21px;
        font-weight: 800;
        text-align: center;
        margin-bottom: 5px;
    }

    .visual-subheading {
        text-align: center;
        opacity: 0.7;
        font-size: 13px;
        margin-bottom: 22px;
    }

    .visual-flow {
        display: flex;
        align-items: stretch;
        justify-content: center;
        gap: 9px;
        flex-wrap: wrap;
    }

    .visual-step {
        flex: 1 1 130px;
        min-height: 85px;
        border-radius: 12px;
        border: 1px solid rgba(100,140,220,0.45);
        background: rgba(50,100,190,0.12);
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        text-align: center;
        padding: 12px 8px;
        font-size: 14px;
        font-weight: 750;
        overflow-wrap: anywhere;
    }

    .visual-step-number {
        font-size: 11px;
        opacity: 0.6;
        margin-bottom: 5px;
    }

    .visual-arrow {
        display: flex;
        align-items: center;
        font-size: 22px;
        font-weight: 900;
        opacity: 0.65;
    }

    .visual-explanation {
        font-size: 13px;
        line-height: 1.65;
        margin-top: 18px;
        padding: 12px 15px;
        border-radius: 9px;
        background: rgba(100,120,160,0.10);
    }

    @media(max-width:600px) {
        .visual-step {
            flex-basis: 40%;
        }
        .visual-arrow {
            display: none;
        }
    }
    </style>
    """, unsafe_allow_html=True)

    steps_html = ""

    for i, step in enumerate(visual["steps"]):

        steps_html += f"""
        <div class="visual-step">
            <div class="visual-step-number">STEP {i + 1}</div>
            <div>{step}</div>
        </div>
        """

        if i < len(visual["steps"]) - 1:
            steps_html += '<div class="visual-arrow">→</div>'

    st.markdown(
        f"""
        <div class="visual-panel">
            <div class="visual-heading">
                📊 {visual["title"]}
            </div>

            <div class="visual-subheading">
                {visual["subtitle"]}
            </div>

            <div class="visual-flow">
                {steps_html}
            </div>

            <div class="visual-explanation">
                💡 <b>Simple Explanation:</b><br>
                {visual["description"]}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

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
# COMPACT LEARNING PROGRESS
# =========================================================

if "completed_lessons" not in st.session_state:
    st.session_state.completed_lessons = []

total_lessons = sum(len(course["lessons"]) for course in COURSES)
completed_count = len(st.session_state.completed_lessons)

progress = completed_count / total_lessons if total_lessons else 0

# =========================================================
# LEARNING PROGRESS DESIGN
# =========================================================

st.markdown("""
<style>

/* Progress Header */
.progress-header {
    font-size: 22px;
    font-weight: 800;
    text-align: center;
    margin-top: -25px;
    margin-bottom: 14px;
}

/* Metric Container */
div[data-testid="stMetric"] {
    padding: 5px 10px;
    text-align: center;
}

/* Metric Labels */
div[data-testid="stMetricLabel"] {
    font-size: 16px !important;
    font-weight: 700 !important;
    justify-content: center;
}

/* Metric Values */
div[data-testid="stMetricValue"] {
    font-size: 30px !important;
    font-weight: 800 !important;
    justify-content: center;
}

/* Progress Bar */
div[data-testid="stProgressBar"] {
    margin-top: -5px;
    margin-bottom: 5px;
}

/* Academy Section */
.academy-section-title {
    font-size: 20px;
    font-weight: 800;
    margin-top: 12px;
    margin-bottom: 2px;
}

.academy-section-subtitle {
    font-size: 12px;
    opacity: 0.65;
    margin-bottom: 8px;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# PROGRESS TITLE
# =========================================================

st.markdown(
    '<div class="progress-header">🎯 Your Learning Progress</div>',
    unsafe_allow_html=True
)

# =========================================================
# PROGRESS METRICS
# =========================================================

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="Modules",
        value=len(COURSES)
    )

with col2:
    st.metric(
        label="Completed",
        value=f"{completed_count}/{total_lessons}"
    )

with col3:
    st.metric(
        label="Completion",
        value=f"{progress * 100:.0f}%"
    )

# =========================================================
# PROGRESS BAR
# =========================================================

st.progress(progress)


# =========================================================
# MODULE SELECTION & LEARNING CENTER
# =========================================================

if "academy_selected_module" not in st.session_state:
    st.session_state.academy_selected_module = None

if "academy_selected_lesson" not in st.session_state:
    st.session_state.academy_selected_lesson = {}

if "completed_lessons" not in st.session_state:
    st.session_state.completed_lessons = []


# =========================================================
# MINIMAL CIRCLE DESIGN
# =========================================================

st.markdown("""
<style>

.module-grid {
    display: grid;
    grid-template-columns: repeat(5, minmax(0, 1fr));
    gap: 22px 12px;
    max-width: 900px;
    margin: 25px auto;
}

.module-circle {
    width: 120px;
    height: 120px;
    border-radius: 50%;
    background: #172554;
    color: white;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 12px;
    box-sizing: border-box;
    font-size: 12px;
    font-weight: 700;
    line-height: 1.35;
    margin: auto;
    border: 1px solid rgba(255,255,255,0.15);
}

.module-info {
    text-align: center;
    font-size: 12px;
    opacity: 0.7;
    margin-top: 7px;
}

div[data-testid="stHorizontalBlock"] {
    gap: 12px;
}

@media (max-width: 700px) {
    .module-grid {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# MODULE HOME PAGE
# =========================================================

if st.session_state.academy_selected_module is None:

    st.markdown(
        "<h3 style='text-align:center;'>🎓 Choose Your Learning Module</h3>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='text-align:center; opacity:0.7;'>Choose any topic and learn at your own pace.</p>",
        unsafe_allow_html=True
    )

    st.divider()

    # Five columns, equal-sized circles
    for start in range(0, len(COURSES), 5):

        cols = st.columns(5)

        for col_index, col in enumerate(cols):

            module_index = start + col_index

            if module_index >= len(COURSES):
                continue

            course = COURSES[module_index]

            total_lessons = len(course["lessons"])

            completed_lessons = sum(
                1 for lesson_index in range(total_lessons)
                if f"{module_index}_{lesson_index}"
                in st.session_state.completed_lessons
            )

            progress = (
                completed_lessons / total_lessons
                if total_lessons else 0
            )

            # Remove module emoji and numbering for cleaner circle text
            module_name = course["title"].split("—")[-1].strip()

            with col:

                st.markdown(
                    f"""
                    <div class="module-circle">
                        {module_name}
                    </div>
                    <div class="module-info">
                        {completed_lessons}/{total_lessons} lessons<br>
                        {progress * 100:.0f}% completed
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                if st.button(
                    "Open",
                    key=f"open_module_{module_index}",
                    use_container_width=True
                ):

                    st.session_state.academy_selected_module = module_index
                    st.rerun()


# =========================================================
# MODULE DETAIL PAGE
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

    # MODULE PROGRESS

    total_module_lessons = len(course["lessons"])

    completed_module_lessons = sum(
        1 for lesson_index in range(total_module_lessons)
        if f"{module_index}_{lesson_index}"
        in st.session_state.completed_lessons
    )

    module_progress = (
        completed_module_lessons / total_module_lessons
        if total_module_lessons else 0
    )

    st.progress(module_progress)

    st.caption(
        f"{completed_module_lessons}/{total_module_lessons} lessons completed"
    )

    st.divider()

    # LESSON SELECTION

    st.subheader("📚 Chapters")

    lesson_names = [
        lesson["title"]
        for lesson in course["lessons"]
    ]

    if module_index not in st.session_state.academy_selected_lesson:
        st.session_state.academy_selected_lesson[module_index] = 0

    lesson_index = st.session_state.academy_selected_lesson[module_index]

    selected_lesson = st.selectbox(
        "Choose a chapter",
        lesson_names,
        index=lesson_index,
        key=f"lesson_selector_{module_index}"
    )

    lesson_index = lesson_names.index(selected_lesson)

    st.session_state.academy_selected_lesson[module_index] = lesson_index

    lesson = course["lessons"][lesson_index]

    lesson_id = f"{module_index}_{lesson_index}"

    st.divider()

    # =========================================================
    # LESSON CONTENT WITH VISUAL LEARNING
    # =========================================================

    st.markdown(f"### {lesson['title']}")

    # Educational diagram for every lesson
    render_lesson_visual(module_index, lesson_index)

    # Original lesson explanation
    st.markdown(lesson["content"])

    st.divider()

    # COMPLETION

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

    # QUIZ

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

            if answer_index == lesson["answer"]:
                st.success("🎉 Correct! Excellent work.")
            else:
                st.error("Incorrect answer. Please review the lesson.")

            st.info(lesson["explanation"])

    st.divider()

    # CHAPTER NAVIGATION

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
<div style="text-align:center; opacity:0.65; padding:15px;">
    <b>Beunta Market AI — Stock Market Academy</b><br>
    Learn • Analyze • Understand • Invest<br>
    <small>Educational purposes only. Not financial advice.</small>
</div>
""", unsafe_allow_html=True)
