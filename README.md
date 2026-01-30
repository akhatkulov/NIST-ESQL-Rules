# NIST SIEM ESQL Qoidalari va Dashboard

Ushbu loyiha NIST 800-53 xavfsizlik nazorati asosida tahdidlarni aniqlash uchun mo'ljallangan mukammal SIEM (Security Information and Event Management) yechimidir. Loyiha Elasticsearch ESQL tilidagi qoidalar to'plami va natijalarni vizualizatsiya qilish uchun professional Flask dashboardni o'z ichiga oladi.

## 🚀 Loyiha Tarkibi

- **`/rules`**: NIST oilalari (AC, AU, SC, SI va h.k.) bo'yicha turkumlangan 60 dan ortiq ESQL qoidalari.
- **`/json-viewer`**: Qoidalar holatini kuzatish, "hit"larni ko'rish va xom loglarni (raw logs) tahlil qilish uchun dashboard.
- **`/test`**: ESQL qoidalarini Elasticsearch'da bajarish va natijaviy JSON fayllarni generatsiya qilish uchun avtomatlashtirilgan skriptlar.

---

## 🛠️ O'rnatish va Sozlash

### 1. Talablar
- Python 3.10+
- Elasticsearch 8.11+ (ESQL yoqilgan bo'lishi kerak)
- Elasticsearch klasteriga kirish (qo'llab-quvvatlanadigan indekslar: `updive-win-*`, `updive-audit-*`, `updive-nginx-*`)

### 2. Muhitni sozlash (.env)
Asosiy papkada `.env` faylini yarating va quyidagi ma'lumotlarni kiriting:
```env
# Elasticsearch Ulanishi
ES_HOST=http://sizning-elastic-ip:port
ES_USER=elastic
ES_PASSWORD=sizning_parolingiz
ES_VERIFY_CERTS=False

# Flask Dashboard Sozlamalari
FLASK_PORT=5000
FLASK_DEBUG=True
```

### 3. Kutubxonalarni o'rnatish
```bash
pip install flask elasticsearch python-dotenv
```

---

## 📊 Dashboard (Viewer)

Dashboard xavfsizlik tahlilchilari uchun Wazuh uslubidagi interfeysni taqdim etadi.

### Imkoniyatlari:
- **Rule Health Monitor**: Barcha NIST qoidalarining real vaqt rejimidagi holati (Muvaffaqiyatli yoki Xato).
- **Threat Analytics**: Chart.js grafiklari orqali kategoriyalar bo'yicha va eng ko'p aniqlangan tahdidlar tahlili.
- **Live Log Explorer**: Barcha indekslar bo'yicha erkin ESQL qidiruv interfeysi (`FROM updive-*`).
- **Full Log Inspector**: Har qanday alert uchun Elasticsearch'dagi **asl xom JSON** hujjatini ko'rish imkoniyati.
- **Rule Inspector**: Qoida mantiqini tushunish uchun bevosita dashboarddan uning ESQL kodini ko'rish.

**Dashboardni ishga tushirish:**
```bash
cd json-viewer
python app.py
```
Manzil: `http://localhost:5000`

---

## 🛡️ NIST Qoidalari Qamrovi

Qoidalar NIST 800-53 nazorat vositalariga moslashtirilgan:

| Oila | Turkum | Aniqlash misollari |
| :--- | :--- | :--- |
| **AC** | Access Control | Imtiyozlarni oshirish (Privilege Escalation), Brute Force, Hisob o'zgarishlari |
| **IA** | Identification & Auth | Kerberoasting, Ochiq matnli protokollar, O'g'irlangan ma'lumotlar |
| **SC** | System & Comm | Cryptomining, DNS Tunneling, Web skanerlar, Kuchsiz TLS |
| **SI** | System Integrity | RCE, SQL Injection, Process Hollowing, WMI Persistence |
| **IR** | Incident Response | Faollikning keskin oshishi (Activity Spikes), Masofaviy bajarish anomaliyalari |

---

## 🧪 Ma'lumotlarni Tayyorlash (Testlash)

Dashboardda natijalarni ko'rish uchun avval qoidalarni ishga tushirib, JSON fayllarni (`rule_results.json` va `errors.json`) yaratish kerak.

### JSON Generatsiya qilish:
Tizim `/rules` papkasidagi barcha `.esql` fayllarini aylanib chiqish uchun `test/req_esql.py` skriptidan foydalanadi.

1. **Qoidalarni ishga tushirish**:
   ```bash
   cd test
   python req_esql.py
   ```
2. **Natija**:
   - `test/rule_results.json`: Muvaffaqiyatli bajarilgan qoidalar natijasi (soni va namuna ma'lumotlar).
   - `test/errors.json`: Xatolik bergan qoidalar haqida ma'lumot (masalan, maydon topilmagan holatlar).

---

## 🔍 Threat Hunting (Jonli Qidiruv)

**Live Log Explorer** yordamida tezkor qidiruvlarni amalga oshiring. 
**Muhim**: Barcha so'rovlar ESQL sintaksisiga mos bo'lishi va `FROM` kalit so'zi bilan boshlanishi kerak.

**So'rov namunalari:**
- Barcha login xatolarini topish: `FROM updive-* | WHERE event.outcome == "failure" | LIMIT 10`
- Ma'lum bir IP ni kuzatish: `FROM updive-* | WHERE source.ip == "192.168.1.50" | LIMIT 5`
- Shubhali buyruqlarni aniqlash: `FROM updive-* | WHERE process.command_line LIKE "*powershell -e*" | LIMIT 10`

---

## 📜 Litsenziya
Ushbu loyiha ichki xavfsizlik monitoringi va NIST muvofiqlik auditi uchun mo'ljallangan.
