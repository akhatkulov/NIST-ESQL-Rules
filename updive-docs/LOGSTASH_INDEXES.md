# Logstash Indeks Nomlanishi va Hisoboti

Ushbu hujjat UpDive tizimidagi Logstash konfiguratsiyalari tomonidan yaratiladigan indekslar va ularning tuzilishi haqida to'liq ma'lumot beradi.

## 1. Umumiy Indekslash Logikasi

Logstash-da indeks nomlari dinamik tarzda belgilanadi. Asosiy qaror qabul qilish mexanizmi `99-output.conf` faylida joylashgan bo'lib, u quyidagi ustuvorlikka ega:

1. **Target Index**: Agar filtrlar davomida `[@metadata][target_index]` o'rnatilgan bo'lsa (masalan, Nginx uchun), aynan shu nom ishlatiladi.
2. **Dinamik Tur**: Aks holda `updive-%{[@metadata][updive_type]}-%{+YYYY.MM.dd}` shabloni qo'llaniladi.

---

## 2. Indekslar Ro'yxati

### A. Tizim va Agent Indekslari

Ushbu indekslar `05-routing.conf` orqali aniqlangan agent turlariga asoslanadi. Nomlarida agent versiyasi ham aks etadi.

| Indeks Shabloni | Manba Agent | Tavsif |
| :--- | :--- | :--- |
| `winlogbeat-%{[agent][version]}-*` | Winlogbeat | Windows Event Loglari (Security, System, etc.) |
| `auditbeat-%{[agent][version]}-*` | Auditbeat | Xavfsizlik auditi va fayl yaxlitligi |
| `metricbeat-%{[agent][version]}-*` | Metricbeat | Tizim resurslari (CPU, RAM, Disk) |
| `packetbeat-%{[agent][version]}-*` | Packetbeat | Tarmoq trafigi tahlili |
| `heartbeat-%{[agent][version]}-*` | Heartbeat | Xizmatlarning mavjudligi (Uptime) |
| `filebeat-other-*` | Filebeat | Nginx'dan tashqari barcha boshqa Filebeat loglari |

### B. Maxsus Ilova Indekslari (Nginx)

`10-filter-updive-file.conf` filtri orqali alohida ajratilgan:

* **Nginx Access**: `filebeat-nginx-access-YYYY.MM.dd`
* **Nginx Error**: `filebeat-nginx-error-YYYY.MM.dd`

---

## 3. Texnik Sozlamalar

* **Versiya**: ECS (Elastic Common Schema) v8.11.0 muvofiqligi.
* **Data Streams**: O'chirilgan (`data_stream => false`), an'anaviy kundalik indekslardan foydalaniladi.
* **ILM**: O'chirilgan (`ilm_enabled => false`). Index template'lar qo'lda moslashtiriladi.
* **Timestamp**: Indeks nomlari oxiriga har doim UTC vaqti bo'yicha sana qo'shiladi (`YYYY.MM.dd`).
* **Output Placeholders**: Elasticsearch hosts, user va password ma'lumotlari uchun `${ES_HOSTS}`, `${ES_USER}`, `${ES_PASSWORD}` o'zgaruvchilaridan foydalaniladi.

---

## 4. Metadata Maydonlari

Indeks nomlanishida ishtirok etuvchi asosiy metadata maydonlari:

* `[@metadata][updive_type]`: Agent turini aniqlaydi.
* `[@metadata][agent_token]`: Mijoz identifikatsiyasi uchun ishlatiladi.
* `[@metadata][target_index]`: Maxsus indeks nomi kerak bo'lganda o'rnatiladi.

---
*Sana: 2026-01-30*
*Tizim: UpDive SIEM / Logstash Pipeline*
