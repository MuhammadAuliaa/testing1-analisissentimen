from flask import Flask, render_template, jsonify, request
import time
import random
from datetime import datetime, timedelta

app = Flask(__name__)

# ─── DUMMY DATA ───────────────────────────────────────────────────────────────

TWITTER_DATA = [
    {"id": 1, "user": "BudiSantoso92", "platform": "Twitter", "avatar": "BS", "text": "Produknya bagus banget, pengiriman cepat! Sangat puas 😍 #belionline", "sentiment": "Positif", "date": "2024-06-01", "likes": 45},
    {"id": 2, "user": "SitiAminah_ID", "platform": "Twitter", "avatar": "SA", "text": "Kecewa banget sama pelayanan CS-nya, lambat respon dan tidak membantu sama sekali 😡", "sentiment": "Negatif", "date": "2024-06-02", "likes": 12},
    {"id": 3, "user": "RahmatHidayat", "platform": "Twitter", "avatar": "RH", "text": "Lumayan sih, biasa aja. Tidak ada yang istimewa dari produk ini.", "sentiment": "Netral", "date": "2024-06-03", "likes": 8},
    {"id": 4, "user": "AndiWijaya21", "platform": "Twitter", "avatar": "AW", "text": "Mantap jiwa! Kualitas premium harga terjangkau. Recommended banget!", "sentiment": "Positif", "date": "2024-06-04", "likes": 98},
    {"id": 5, "user": "DewiLestari_Jkt", "platform": "Twitter", "avatar": "DL", "text": "Barang rusak sampai, packaging tidak aman. Minta refund tapi diabaikan!", "sentiment": "Negatif", "date": "2024-06-05", "likes": 34},
    {"id": 6, "user": "FarhanMaulana", "platform": "Twitter", "avatar": "FM", "text": "Oke lah buat harga segini. Tidak buruk, tidak juga wow.", "sentiment": "Netral", "date": "2024-06-06", "likes": 5},
    {"id": 7, "user": "YuliaPermata", "platform": "Twitter", "avatar": "YP", "text": "Sudah order ke-5 kali, selalu puas! Packing rapi, kurir ramah 🥰", "sentiment": "Positif", "date": "2024-06-07", "likes": 76},
    {"id": 8, "user": "HendroBasuki", "platform": "Twitter", "avatar": "HB", "text": "Warna berbeda dari foto, tapi bahan oke. Agak kecewa tapi masih bisa diterima.", "sentiment": "Netral", "date": "2024-06-08", "likes": 21},
    {"id": 9, "user": "NurAzizah99", "platform": "Twitter", "avatar": "NA", "text": "Top notch! Seller responsif, produk original, fast respon 24 jam!", "sentiment": "Positif", "date": "2024-06-09", "likes": 55},
    {"id": 10, "user": "AgusSetiawan_", "platform": "Twitter", "avatar": "AS", "text": "Penipuan! Barang tidak pernah sampai padahal sudah bayar 2 minggu lalu!", "sentiment": "Negatif", "date": "2024-06-10", "likes": 203},
    {"id": 11, "user": "RinaKusuma07", "platform": "Twitter", "avatar": "RK", "text": "Pelayanan memuaskan, harga bersahabat. Akan belanja lagi di sini 💪", "sentiment": "Positif", "date": "2024-06-11", "likes": 43},
    {"id": 12, "user": "TonySuryadi", "platform": "Twitter", "avatar": "TS", "text": "Standar saja, tidak ada yang membuatku terkesan maupun kecewa.", "sentiment": "Netral", "date": "2024-06-12", "likes": 3},
    {"id": 13, "user": "MegaWulandari", "platform": "Twitter", "avatar": "MW", "text": "Keren abis! Best purchase tahun ini. Teman-teman wajib coba!", "sentiment": "Positif", "date": "2024-06-13", "likes": 88},
    {"id": 14, "user": "IrfanHakim_", "platform": "Twitter", "avatar": "IH", "text": "Pesanan salah kirim, komplain tapi tidak ditanggapi berhari-hari. Kesal!", "sentiment": "Negatif", "date": "2024-06-14", "likes": 67},
    {"id": 15, "user": "LisaNatalia22", "platform": "Twitter", "avatar": "LN", "text": "Produk sesuai deskripsi. Pengiriman 3 hari, lumayan cepat.", "sentiment": "Netral", "date": "2024-06-15", "likes": 14},
    {"id": 16, "user": "BambangPraja", "platform": "Twitter", "avatar": "BP", "text": "Sangat rekomendasi! Kualitas bahan juara, jahitan rapi, tidak mengecewakan!", "sentiment": "Positif", "date": "2024-06-16", "likes": 132},
    {"id": 17, "user": "EkaPutri_ID", "platform": "Twitter", "avatar": "EP", "text": "Sudah tunggu lama tapi barang tidak datang. CS tidak bisa dihubungi!", "sentiment": "Negatif", "date": "2024-06-17", "likes": 91},
    {"id": 18, "user": "WahyuNugroho", "platform": "Twitter", "avatar": "WN", "text": "Cukup oke untuk kebutuhan sehari-hari. Tidak ada masalah berarti.", "sentiment": "Netral", "date": "2024-06-18", "likes": 7},
    {"id": 19, "user": "CintyaDewi_", "platform": "Twitter", "avatar": "CD", "text": "Wow amazing! Kualitas melebihi ekspektasi. Seller terpercaya 100%! ⭐⭐⭐⭐⭐", "sentiment": "Positif", "date": "2024-06-19", "likes": 156},
    {"id": 20, "user": "DandyPratama", "platform": "Twitter", "avatar": "DP", "text": "Beli mahal tapi cepat rusak. Sangat menyesal beli produk ini!", "sentiment": "Negatif", "date": "2024-06-20", "likes": 48},
]

INSTAGRAM_DATA = [
    {"id": 1, "user": "beautybydwi", "platform": "Instagram", "avatar": "BD", "text": "Love banget sama produk ini! Kulitku jadi glowing dan lembab seharian 🌸 #skincare", "sentiment": "Positif", "date": "2024-06-01", "likes": 342},
    {"id": 2, "user": "fashionista_id", "platform": "Instagram", "avatar": "FI", "text": "Kecewa!! Baju tidak sesuai ukuran, foto berbeda jauh sama aslinya. Tidak rekomen!", "sentiment": "Negatif", "date": "2024-06-02", "likes": 87},
    {"id": 3, "user": "lifestyle.jakarta", "platform": "Instagram", "avatar": "LJ", "text": "Produknya standar. Tidak ada yang spesial, harga juga lumayan.", "sentiment": "Netral", "date": "2024-06-03", "likes": 23},
    {"id": 4, "user": "cook.indonesia", "platform": "Instagram", "avatar": "CI", "text": "Alat masak ini juara! Masakan jadi lebih enak dan mudah dibuat. Recommended!", "sentiment": "Positif", "date": "2024-06-04", "likes": 512},
    {"id": 5, "user": "techreview.id", "platform": "Instagram", "avatar": "TR", "text": "Gadget cepat panas dan baterai boros. Tidak sesuai dengan spesifikasi yang ditawarkan.", "sentiment": "Negatif", "date": "2024-06-05", "likes": 198},
    {"id": 6, "user": "dailyvlog.ina", "platform": "Instagram", "avatar": "DV", "text": "Biasa aja sih, mirip produk lain yang ada di pasaran. Tidak ada keunggulan khusus.", "sentiment": "Netral", "date": "2024-06-06", "likes": 45},
    {"id": 7, "user": "homestyle.id", "platform": "Instagram", "avatar": "HI", "text": "Produk rumah tangga terbaik yang pernah aku beli! Multifungsi dan tahan lama 🏠", "sentiment": "Positif", "date": "2024-06-07", "likes": 287},
    {"id": 8, "user": "sporty.indonesia", "platform": "Instagram", "avatar": "SI", "text": "Sepatu cepat rusak padahal baru dipakai 2 minggu. Sangat mengecewakan kualitasnya.", "sentiment": "Negatif", "date": "2024-06-08", "likes": 156},
    {"id": 9, "user": "travelblog.id", "platform": "Instagram", "avatar": "TB", "text": "Tas ini cukup oke buat traveling. Kapasitas lumayan, bahan tahan hujan.", "sentiment": "Netral", "date": "2024-06-09", "likes": 67},
    {"id": 10, "user": "beauty.indah", "platform": "Instagram", "avatar": "BI", "text": "Skincare ini magic banget! Kulit glowing dalam seminggu. Wajib punya! ✨", "sentiment": "Positif", "date": "2024-06-10", "likes": 934},
    {"id": 11, "user": "foodie.jakarta", "platform": "Instagram", "avatar": "FJ", "text": "Makanan basi pas sampai! Pengemasan sangat buruk. Minta refund tapi susah.", "sentiment": "Negatif", "date": "2024-06-11", "likes": 312},
    {"id": 12, "user": "momlife.id", "platform": "Instagram", "avatar": "ML", "text": "Produk baby ini aman dipakai. Materialnya lembut, tidak ada reaksi alergi.", "sentiment": "Netral", "date": "2024-06-12", "likes": 89},
    {"id": 13, "user": "fitnessjunkie", "platform": "Instagram", "avatar": "FJ", "text": "Supplement ini mantap! Performa workout meningkat drastis. No side effects! 💪", "sentiment": "Positif", "date": "2024-06-13", "likes": 445},
    {"id": 14, "user": "electronik.id", "platform": "Instagram", "avatar": "EI", "text": "Speaker mati setelah 1 bulan. Garansi tidak dilayani dengan baik. Rugi beli sini!", "sentiment": "Negatif", "date": "2024-06-14", "likes": 234},
    {"id": 15, "user": "bacaan.id", "platform": "Instagram", "avatar": "BI", "text": "Buku kondisi baik, pengiriman aman. Harga sesuai dengan kualitasnya.", "sentiment": "Netral", "date": "2024-06-15", "likes": 34},
    {"id": 16, "user": "plantlover.id", "platform": "Instagram", "avatar": "PL", "text": "Pot tanaman cantik banget! Kualitas premium, cocok buat dekorasi rumah 🌿", "sentiment": "Positif", "date": "2024-06-16", "likes": 678},
    {"id": 17, "user": "kuliner.nusantara", "platform": "Instagram", "avatar": "KN", "text": "Pesan 3 kali selalu ada yang salah. Manajemen sangat buruk, tidak profesional!", "sentiment": "Negatif", "date": "2024-06-17", "likes": 145},
    {"id": 18, "user": "homeoffice.id", "platform": "Instagram", "avatar": "HO", "text": "Kursi ergonomis cukup nyaman. Tidak ada yang special tapi fungsinya oke.", "sentiment": "Netral", "date": "2024-06-18", "likes": 56},
    {"id": 19, "user": "official.review", "platform": "Instagram", "avatar": "OR", "text": "Produk original terjamin! Harga fair, kualitas premium. Toko ini terpercaya! ⭐", "sentiment": "Positif", "date": "2024-06-19", "likes": 823},
    {"id": 20, "user": "gadget.hunter", "platform": "Instagram", "avatar": "GH", "text": "Barang tidak berfungsi langsung dari dus. Seller susah dihubungi. Penipuan!", "sentiment": "Negatif", "date": "2024-06-20", "likes": 567},
]

FACEBOOK_DATA = [
    {"id": 1, "user": "Ahmad Fauzi", "platform": "Facebook", "avatar": "AF", "text": "Sangat puas dengan pelayanannya! Toko ini profesional dan produknya original. Highly recommended!", "sentiment": "Positif", "date": "2024-06-01", "likes": 28},
    {"id": 2, "user": "Sri Mulyani", "platform": "Facebook", "avatar": "SM", "text": "Barang tidak kunjung datang padahal sudah 2 minggu. CS tidak pernah angkat telepon!", "sentiment": "Negatif", "date": "2024-06-02", "likes": 45},
    {"id": 3, "user": "Teguh Raharjo", "platform": "Facebook", "avatar": "TR", "text": "Produknya ya begitulah. Sesuai ekspektasi, tidak lebih tidak kurang.", "sentiment": "Netral", "date": "2024-06-03", "likes": 7},
    {"id": 4, "user": "Endang Sulistyo", "platform": "Facebook", "avatar": "ES", "text": "Luar biasa! Kualitas jahitan baju ini sangat bagus, bahan nyaman dipakai. Beli lagi pasti!", "sentiment": "Positif", "date": "2024-06-04", "likes": 63},
    {"id": 5, "user": "Bambang Sutrisno", "platform": "Facebook", "avatar": "BS", "text": "Tertipu! Gambar di iklan sangat berbeda dengan barang aslinya. Minta dikembalikan uangnya!", "sentiment": "Negatif", "date": "2024-06-05", "likes": 112},
    {"id": 6, "user": "Wulan Sari", "platform": "Facebook", "avatar": "WS", "text": "Oke sih produknya, pengiriman juga tidak terlalu lama. Biasa aja.", "sentiment": "Netral", "date": "2024-06-06", "likes": 12},
    {"id": 7, "user": "Dimas Prasetyo", "platform": "Facebook", "avatar": "DP", "text": "Recommended banget! Harga kompetitif, kualitas tidak mengecewakan. Seller fast respon!", "sentiment": "Positif", "date": "2024-06-07", "likes": 89},
    {"id": 8, "user": "Fitri Handayani", "platform": "Facebook", "avatar": "FH", "text": "Sangat mengecewakan! Produk mudah rusak, bahan tidak sesuai deskripsi. Jangan beli!", "sentiment": "Negatif", "date": "2024-06-08", "likes": 78},
    {"id": 9, "user": "Hari Purwanto", "platform": "Facebook", "avatar": "HP", "text": "Lumayan untuk dipakai sehari-hari. Tidak istimewa tapi cukup fungsional.", "sentiment": "Netral", "date": "2024-06-09", "likes": 9},
    {"id": 10, "user": "Novita Sari", "platform": "Facebook", "avatar": "NS", "text": "Produk terbaik! Sudah beli berkali-kali dan selalu memuaskan. Toko favorit saya!", "sentiment": "Positif", "date": "2024-06-10", "likes": 145},
    {"id": 11, "user": "Rudi Hermawan", "platform": "Facebook", "avatar": "RH", "text": "Beli 3 item, 2 rusak saat sampai. Komplain tapi tidak ada solusi dari seller!", "sentiment": "Negatif", "date": "2024-06-11", "likes": 98},
    {"id": 12, "user": "Dwi Astuti", "platform": "Facebook", "avatar": "DA", "text": "Kualitas standar sesuai dengan harganya. Pengiriman tepat waktu, packing aman.", "sentiment": "Netral", "date": "2024-06-12", "likes": 21},
    {"id": 13, "user": "Faisal Rahman", "platform": "Facebook", "avatar": "FR", "text": "Sangat puas! Produk original, seller jujur, pengiriman super cepat. Top seller!", "sentiment": "Positif", "date": "2024-06-13", "likes": 187},
    {"id": 14, "user": "Lastri Wahyu", "platform": "Facebook", "avatar": "LW", "text": "Produk sudah cacat dari awal, seller tidak mau tanggung jawab. Sangat kecewa!", "sentiment": "Negatif", "date": "2024-06-14", "likes": 134},
    {"id": 15, "user": "Hendra Gunawan", "platform": "Facebook", "avatar": "HG", "text": "Cukup oke, tidak ada keluhan. Sesuai dengan deskripsi yang tercantum di toko.", "sentiment": "Netral", "date": "2024-06-15", "likes": 15},
    {"id": 16, "user": "Maya Indah", "platform": "Facebook", "avatar": "MI", "text": "Wow, kaget sama kualitasnya! Jauh melebihi ekspektasi. Pasti akan order lagi! 🌟", "sentiment": "Positif", "date": "2024-06-16", "likes": 234},
    {"id": 17, "user": "Yanto Kusuma", "platform": "Facebook", "avatar": "YK", "text": "Penipuan online! Barang palsu dijual dengan harga asli. Waspada pembeli!", "sentiment": "Negatif", "date": "2024-06-17", "likes": 445},
    {"id": 18, "user": "Lina Marlina", "platform": "Facebook", "avatar": "LM", "text": "Barang diterima dalam kondisi baik. Pengiriman 4 hari, cukup standar.", "sentiment": "Netral", "date": "2024-06-18", "likes": 18},
    {"id": 19, "user": "Ridwan Arif", "platform": "Facebook", "avatar": "RA", "text": "Seller terbaik! Respon cepat, produk melebihi ekspektasi, harga fair. 5 bintang!", "sentiment": "Positif", "date": "2024-06-19", "likes": 312},
    {"id": 20, "user": "Suci Rahayu", "platform": "Facebook", "avatar": "SR", "text": "Beli mahal tapi kualitas jelek. Tidak ada garansi, CS tidak membantu. Kapok!", "sentiment": "Negatif", "date": "2024-06-20", "likes": 189},
]

ALL_DATA = TWITTER_DATA + INSTAGRAM_DATA + FACEBOOK_DATA

# ─── ROUTES ───────────────────────────────────────────────────────────────────

@app.route('/')
def dashboard():
    return render_template('dashboard.html')

@app.route('/scraping')
def scraping():
    return render_template('scraping.html')

@app.route('/preprocessing')
def preprocessing():
    return render_template('preprocessing.html')

@app.route('/pelatihan')
def pelatihan():
    return render_template('pelatihan.html')

# ─── API ENDPOINTS ────────────────────────────────────────────────────────────

@app.route('/api/dashboard-stats')
def dashboard_stats():
    pos = sum(1 for d in ALL_DATA if d['sentiment'] == 'Positif')
    neg = sum(1 for d in ALL_DATA if d['sentiment'] == 'Negatif')
    net = sum(1 for d in ALL_DATA if d['sentiment'] == 'Netral')
    total = len(ALL_DATA)
    return jsonify({
        "total": total,
        "positif": pos,
        "negatif": neg,
        "netral": net,
        "pct_pos": round(pos/total*100),
        "pct_neg": round(neg/total*100),
        "pct_net": round(net/total*100),
    })

@app.route('/api/weekly-chart')
def weekly_chart():
    days = ['Sen', 'Sel', 'Rab', 'Kam', 'Jum', 'Sab', 'Min']
    pos  = [random.randint(180, 350) for _ in days]
    neg  = [random.randint(60, 140)  for _ in days]
    net  = [random.randint(80, 200)  for _ in days]
    return jsonify({"labels": days, "positif": pos, "negatif": neg, "netral": net})

@app.route('/api/recent-activity')
def recent_activity():
    sample = random.sample(ALL_DATA, 5)
    return jsonify(sample)

@app.route('/api/scrape', methods=['POST'])
def scrape():
    data = request.json
    platform = data.get('platform', 'Twitter')
    keyword  = data.get('keyword', '')
    
    # simulate scraping — pick 20 items from matching platform
    pool = [d for d in ALL_DATA if d['platform'] == platform]
    if not pool:
        pool = ALL_DATA
    results = random.sample(pool, min(20, len(pool)))
    return jsonify({"status": "success", "count": len(results), "data": results, "keyword": keyword, "platform": platform})

@app.route('/api/preprocessing-run', methods=['POST'])
def preprocessing_run():
    time.sleep(0.5)
    steps = [
        {"step": "Case Folding",      "status": "selesai",    "count": 60,    "unit": "data"},
        {"step": "Cleansing",         "status": "selesai",    "count": 1452,  "unit": "simbol"},
        {"step": "Stopword Removal",  "status": "selesai",    "count": 42901, "unit": "kata"},
        {"step": "Stemming",          "status": "selesai",    "count": 60,    "unit": "dokumen"},
    ]
    raw    = [d['text'] for d in random.sample(ALL_DATA, 5)]
    clean  = [
        "sangat suka barang pengiriman cepat",
        "nyesel beli kirim cepat mantap",
        "kecewa barang rusak admin respon",
        "harga murah kualitas bukan murahan recommended seller",
        "packing rapi kurir ramah barang sesuai deskripsi",
    ]
    return jsonify({"steps": steps, "raw": raw, "clean": clean, "elapsed": "12.4 Detik", "emoji": 1452, "url": 284, "stopword": 42901})

@app.route('/api/train', methods=['POST'])
def train():
    time.sleep(1)
    return jsonify({
        "accuracy": 92.4, "precision": 91.8, "recall": 90.5, "f1": 91.1,
        "report": [
            {"cls": "Positif",     "precision": 0.94, "recall": 0.92, "f1": 0.93},
            {"cls": "Negatif",     "precision": 0.89, "recall": 0.88, "f1": 0.88},
            {"cls": "Netral",      "precision": 0.91, "recall": 0.90, "f1": 0.90},
            {"cls": "Weighted Avg","precision": 0.92, "recall": 0.91, "f1": 0.91},
        ],
        "matrix": [[452, 12, 24], [18, 389, 31], [22, 15, 411]]
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
