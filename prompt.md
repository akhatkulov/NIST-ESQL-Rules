# Logstash ECS Transformation Prompt

Ushbu prompt Logstash konfiguratsiyasini ECS (Elastic Common Schema) standartiga moslashtirish uchun foydalaniladi.

---

**Topshiriq:**
Mening Logstash konfiguratsiyamni quyidagi talablar asosida yangilab ber. Maqsad - Windows Event Log (Winlogbeat) va boshqa loglardagi eski maydonlarni (legacy fields) ECS standartidagi maydonlarga o'tkazish (copy or rename).

**Mapping o'zgarishlari ro'yxati:**

1.  **User va Target:**
    *   `winlog.event_data.TargetUserName` -> `user.target.name`
    *   `winlog.event_data.SubjectUserName` -> `user.name`
    *   `winlog.event_data.AccountName` -> `user.name` (agar bo'sh bo'lmasa)

2.  **Groups:**
    *   `winlog.event_data.TargetUserName` (4728, 4732, 4756 kodlari uchun) -> `group.name`

3.  **Process Monitoring:**
    *   `winlog.event_data.ParentProcessName` -> `process.parent.name`
    *   `winlog.event_data.ProcessName` -> `process.name`
    *   `winlog.event_data.CommandLine` -> `process.command_line`
    *   `winlog.event_data.ParentCommandLine` -> `process.parent.command_line`

4.  **Network Fields:**
    *   `winlog.event_data.DestPort` -> `destination.port`
    *   `winlog.event_data.DestAddress` -> `destination.ip`
    *   `winlog.event_data.SourcePort` -> `source.port`
    *   `winlog.event_data.SourceAddress` -> `source.ip`

5.  **Logon/Kerberos:**
    *   `winlog.event_data.LogonType` -> `winlog.logon.type`
    *   `winlog.event_data.AuthenticationPackageName` -> `winlog.logon.authentication_package`

6.  **Registry:**
    *   `winlog.event_data.TargetObject` -> `registry.path`

**Logstash Filter qismi uchun misol kod:**
```ruby
filter {
  if [winlog][event_data][TargetUserName] {
    mutate {
      copy => { "[winlog][event_data][TargetUserName]" => "user.target.name" }
    }
    # Guruhlar uchun maxsus (Security log hodisalari bo'yicha)
    if [event][code] in ["4728", "4732", "4756"] {
       mutate {
         copy => { "[winlog][event_data][TargetUserName]" => "group.name" }
       }
    }
  }
  
  # Process maydonlarini standartlashtirish
  if [winlog][event_data][ProcessName] {
    mutate {
      copy => { "[winlog][event_data][ProcessName]" => "process.name" }
    }
  }
}
```

**Talablar:**
1.  Barcha yangi maydonlar mavjud indekslardagi ma'lumotlar bilan muvofiq bo'lishi kerak.
2.  `mutate { copy => ... }` ishlatish tavsiya etiladi, chunki eski maydonlar ham saqlab qolinishi kerak (qidiruv osonligi uchun).
3.  PowerShell `script_block_text` (4104) uchun `powershell.file.script_block_text` maydonini shakllantirib ber.
