# Logstash Indeks Nomlanishi va Hisoboti

Ushbu hujjat UpDive tizimidagi Logstash konfiguratsiyalari tomonidan yaratiladigan indekslar va ularning tuzilishi haqida to'liq ma'lumot beradi.

## 1. Umumiy Indekslash Logikasi

Logstash-da indeks nomlari dinamik tarzda belgilanadi. Asosiy qaror qabul qilish mexanizmi `99-output.conf` faylida joylashgan bo'lib, u quyidagi ustuvorlikka ega:

1.  **Target Index**: Agar filtrlar davomida `[@metadata][target_index]` o'rnatilgan bo'lsa (masalan, Nginx uchun), aynan shu nom ishlatiladi.
2.  **Dinamik Tur**: Aks holda `updive-%{[@metadata][updive_type]}-%{+YYYY.MM.dd}` shabloni qo'llaniladi.

---

## 2. Indekslar Ro'yxati

### A. Tizim va Agent Indekslari
Ushbu indekslar `05-routing.conf` orqali aniqlangan agent turlariga asoslanadi.

| Indeks Shabloni | Manba Agent | Tavsif |
| :--- | :--- | :--- |
| `updive-file-*` | Filebeat / updive-file | Umumiy Linux loglari, syslog va boshqalar |
| `updive-win-*` | Winlogbeat / updive-win | Windows Event Loglari (Security, System) |
| `updive-audit-*` | Auditbeat / updive-audit | Xavfsizlik auditi va fayl yaxlitligi |
| `updive-metric-*` | Metricbeat / updive-metric | Tizim resurslari (CPU, RAM, Disk) |
| `updive-packet-*` | Packetbeat / updive-packet | Tarmoq trafigi tahlili |
| `updive-heart-*` | Heartbeat / updive-heart | Xizmatlarning mavjudligi (Uptime) |

### B. Maxsus Ilova Indekslari (Nginx)
`10-filter-updive-file.conf` filtri orqali alohida ajratilgan:

*   **Nginx Kirish**: `filebeat-nginx-access-YYYY.MM.dd`
*   **Nginx Xatolar**: `filebeat-nginx-error-YYYY.MM.dd`

---

## 3. Texnik Sozlamalar

*   **Versiya**: ECS (Elastic Common Schema) v8.11.0 muvofiqligi.
*   **Data Streams**: O'chirilgan (`data_stream => false`), an'anaviy indekslardan foydalaniladi.
*   **ILM**: Hozirda o'chirilgan (`ilm_enabled => false`).
*   **Timestamp**: Indeks nomlari oxiriga har doim UTC vaqti bo'yicha sana qo'shiladi (`YYYY.MM.dd`).

---

## 4. Metadata Maydonlari

Indeks nomlanishida ishtirok etuvchi asosiy metadata maydonlari:

*   `[@metadata][updive_type]`: Agent turini aniqlaydi.
*   `[@metadata][agent_token]`: Mijoz identifikatsiyasi uchun ishlatiladi.
*   `[@metadata][target_index]`: Maxsus indeks nomi kerak bo'lganda o'rnatiladi.

---
*Sana: 2026-01-27*
*Tizim: UpDive SIEM / Logstash Pipeline*
