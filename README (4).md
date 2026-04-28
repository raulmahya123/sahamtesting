# 🏦 BANDAR DETECTOR – Saham Indonesia

Aplikasi Streamlit untuk mendeteksi akumulasi & distribusi bandar di saham IDX.

## 🚀 Cara Jalankan

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Jalankan aplikasi
streamlit run app.py
```

---

## 📊 Indikator yang Digunakan

| Indikator | Fungsi |
|-----------|--------|
| **CMF** (Chaikin Money Flow) | Deteksi aliran uang bandar. CMF > +0.05 = akumulasi, < -0.05 = distribusi |
| **OBV** (On-Balance Volume) | Konfirmasi arah tekanan beli/jual |
| **Volume Ratio** | Volume hari ini vs MA20. >1.5× = anomali, >2× = bandar bergerak |
| **VWAP** | Harga rata-rata berbobot volume – benchmark bandar vs ritel |
| **RSI** | Overbought/oversold, konfirmasi momentum |
| **Bollinger Bands** | Volatilitas & breakout detection |
| **MA 5/20/50** | Trend jangka pendek, menengah, panjang |

---

## 🔍 Cara Baca Sinyal

### 🟢 AKUMULASI (Bandar Beli)
- CMF positif (>+0.05) + OBV naik + Volume meledak saat harga naik
- Harga masih di bawah atau di sekitar VWAP → bandar diam-diam kumpulin saham
- **Strategi**: Ikut akumulasi, pasang buy bertahap

### 🔴 DISTRIBUSI (Bandar Jual / Buang Barang)
- CMF negatif (<-0.05) + OBV turun + Volume tinggi saat harga turun/stagnan
- Harga jauh di atas VWAP, RSI overbought
- **Strategi**: Kurangi posisi, hindari beli di area ini

### 🟡 NETRAL
- Volume normal, CMF mendekati 0
- Tunggu konfirmasi arah

---

## ⚠️ Disclaimer

> Aplikasi ini hanya untuk tujuan **edukasi dan analisis teknikal**. 
> **Bukan rekomendasi beli/jual.** Selalu lakukan riset mandiri (DYOR) 
> dan konsultasikan dengan analis keuangan berlisensi sebelum berinvestasi.
