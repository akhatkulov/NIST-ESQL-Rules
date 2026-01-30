# NIST ESQL Detection Rules for UpDive SIEM (Enterprise Ultimate Edition)

Ushbu to'plam NIST SP 800-53 (Rev 5) standartiga muvofiq tayyorlangan, Elastic Security (ESQL) uchun jami 68 ta professional darajadagi qoidalarni o'z ichiga oladi. Barcha oilalar "Ultimate" darajaga ko'tarildi.

## Amaldagi Qoidalar (Implemented Rules)

### 💎 Tizim va Ma'lumotlar Yaxlitligi (Ultimate SI Pack)
| Fayl Yo'li | NIST ID | Kavf Turi |
| :--- | :--- | :--- |
| `SI/SI-4-AMSI-Bypass-Detection.esql` | SI-4 | AMSI Bypass (Antivirusni aylanib o'tish) |
| `SI/SI-4-Suspicious-DLL-Sideloading.esql` | SI-4 | DLL Sideloading / Hijacking |
| `SI/SI-4-WMI-Persistence-Detection.esql` | SI-4 | WMI Event Subscription (Persistence) |
| `SI/SI-4-Process-Hollowing-Detection.esql` | SI-4 | Process Hollowing / Masquerading |
| `SI/SI-4-Office-Malware-Execution.esql` | SI-4 | Office Macro Malware Execution |
| `SI/Win-Process-Injection-Sysmon.esql` | SI-4 | Process Injection (Code Injection) |
| `SI/Win-Registry-Persistence-Change.esql` | SI-4 | Registry Persistence (Run keys) |
| `SI/SI-4-Suspicious-PS-Reflection.esql` | SI-4(12) | PowerShell Reflection |
| `SI/SI-4-Suspicious-LOLBins.esql` | SI-4 | LOLBins (Certutil/Bitsadmin) |
| `SI/SI-4-Ransomware-Activity.esql` | SI-4 | Ransomware Activity (Encryption) |
| `SI/SI-4-Web-Shell-Detection.esql` | SI-4 | Web Shell exploitation |
| `SI/SI-4-Persistence-Scheduled-Task.esql` | SI-4 | Scheduled Task persistence |
| `SI/SI-7-System-Binary-Change.esql` | SI-7 | FIM (Windows binaries) |
| `SI/SI-3-Security-Service-Disabled.esql` | SI-3 | AV/EDR xizmati o'chirilishi |
| `SI/Linux-Kernel-Module-Load.esql` | SI-4 | LKM Rootkit (modprobe/insmod) |
| `SI/Linux-SSH-Key-Modification.esql` | SI-4 | SSH Backdoor (authorized_keys) |
| `SI/Linux-GTFOBins-Abuse.esql` | SI-4 | PrivEsc via GTFOBins |
| `SI/SI-4-Linux-Sudoers-Manipulation.esql` | SI-4 | Linux Sudoers manipulyatsiyasi |
| `SI/SI-10-SQL-Injection-Attempt.esql` | SI-10 | SQL Injection (Advanced) |
| `SI/SI-10-XSS-Attempt.esql` | SI-10 | Cross-Site Scripting (XSS) |
| `SI/SI-10-Path-Traversal-LFI.esql` | SI-10 | Path Traversal / LFI |
| `SI/SI-10-RCE-Command-Injection.esql` | SI-10 | RCE (Log4Shell, Bash) |

### 📡 Tarmoq va Aloqa Himoyasi (Ultimate SC Pack)
| Fayl Yo'li | NIST ID | Kavf Turi |
| :--- | :--- | :--- |
| `SC/SC-8-1-DNS-Tunneling.esql` | SC-8(1) | DNS Tunneling (Data exfiltration) |
| `SC/SC-7-Large-Data-Exfiltration.esql` | SC-7 | Katta hajmdagi ma'lumot sizishi |
| `SC/SC-7-Cryptomining-Detection.esql` | SC-7 | Cryptomining tarmoq faolligi |
| `SC/SC-8-Weak-TLS-Version-Usage.esql` | SC-8 | Eskirgan TLS (SSLv3/1.0/1.1) ishlatilishi |
| `SC/SC-7-DMZ-to-Internal-Zone-Violation.esql` | SC-7 | Tarmoq zonalari buzilishi (DMZ -> Internal) |
| `SC/SC-7-Non-Standard-Protocol-Usage.esql` | SC-7 | Standart bo'lmagan portlarda protokollar |
| `SC/SC-7-Internal-Port-Scanning.esql` | SC-7 | Tarmoq ichida port skanerlash |
| `SC/SC-7-Web-Scanner-Detection.esql` | SC-7 | Web skanerlar (Sqlmap/Nikto) faolligi |
| `SC/SC-7-3-Unauthorized-Network-Bridge.esql` | SC-7(3) | 443 porti orqali shubhali tunellash |
| `SC/SC-5-DNS-Query-Flood.esql` | SC-5 | DNS DoS / Flood hujumi |

### 🚑 Hodisalarga Javob Berish (Ultimate IR Pack)
| Fayl Yo'li | NIST ID | Kavf Turi |
| :--- | :--- | :--- |
| `IR/IR-4-RDP-Lateral-Movement.esql` | IR-4 | RDP orqali lateral movement |
| `IR/IR-4-SMB-Lateral-Movement.esql` | IR-4 | SMB/Psexec/WMI lateral movement |
| `IR/IR-4-Remote-Execution-WinRM.esql` | IR-4 | WinRM (PS Remoting) harakatlari |
| `IR/IR-4-Linux-Remote-Logon-Anomalies.esql` | IR-4 | Linux SSH/Telnet kirishlari |
| `IR/IR-4-Host-Activity-Spike-Anomaly.esql` | IR-4 | Host faolligining keskin ortishi |

### 🔐 Identifikatsiya va Autentifikatsiya (Ultimate IA Pack)
| Fayl Yo'li | NIST ID | Kavf Turi |
| :--- | :--- | :--- |
| `IA/IA-2-Kerberoasting-Detection.esql` | IA-2 | Kerberoasting (Ticket theft) |
| `IA/IA-2-AS-REP-Roasting-Detection.esql` | IA-2 | AS-REP Roasting attack |
| `IA/IA-2-1-MFA-Bypass.esql` | IA-2(1) | MFA bypass urinishlari |
| `IA/IA-2-Service-Account-Interactive-Logon.esql` | IA-2 | Servis akkauntlar interaktiv kirishi |
| `IA/IA-2-Default-Account-Usage.esql` | IA-2 | Guest/Administrator kirishi |
| `IA/IA-5-1-Stolen-Credential-Usage.esql" | IA-5(1) | Impossible Travel (Geo-anomaliya) |
| `IA/IA-5-Password-Policy-Tampering.esql" | IA-5 | Parollar manipulyatsiyasi |
| `IA/IA-8-4-Cleartext-Auth-Protocols.esql` | IA-8(4) | Shifrlanmagan (Telnet/FTP) kirish |

### 🛠️ Konfiguratsiyani Boshqarish (Ultimate CM Pack)
| Fayl Yo'li | NIST ID | Kavf Turi |
| :--- | :--- | :--- |
| `CM/CM-3-New-Service-Installation.esql` | CM-3 | Yangi servis o'rnatilishi (Persistence) |
| `CM/CM-11-User-Installed-Software.esql` | CM-11 | Ruxsatsiz dastur o'rnatilishi |
| `CM/CM-8-New-Hardware-Component-Detection.esql` | CM-8 | Yangi apparat/USB ulanishi |
| `CM/CM-5-Unauthorized-Admin-Tool-Usage.esql` | CM-5 | Admin asboblari manipulyatsiyasi |
| `CM/CM-3-f-Unauthorized-Port-Binding.esql` | CM-3(f) | Ruxsatsiz listening portlar |

### 🕵️ Audit va Hisobdorlik (Ultimate AU Pack)
| Fayl Yo'li | NIST ID | Kavf Turi |
| :--- | :--- | :--- |
| `AU/AU-6-1-Audit-Log-Cleared.esql` | AU-6(1) | Loglarni o'chirish harakanlari |
| `AU/AU-10-Audit-Policy-Change.esql` | AU-10 | Audit siyosati manipulyatsiyasi |
| `AU/AU-9-2-Linux-Audit-Config-Tampering.esql` | AU-9(2) | Linux audit qoidalari o'zgarishi |
| `AU/AU-6-3-Event-Log-Service-Interruption.esql` | AU-6(3) | Event Log xizmati to'xtatilishi |
| `AU/AU-12-Unauthorized-Audit-Access.esql` | AU-12 | Audit fayllariga ruxsatsiz o'qish |

### 🌳 Active Directory & Kirish Nazorati (Ultimate AC Pack)
| Fayl Yo'li | NIST ID | Kavf Turi |
| :--- | :--- | :--- |
| `AC/AD-DCSync-Attack-Detection.esql` | AC-6 | DCSync (AD hash dumping) |
| `AC/AD-SID-History-Modification.esql` | AC-6 | SID History Injection |
| `AC/AD-Kerberos-Delegation-Change.esql` | AC-6 | Kerberos Delegation o'zgarishi |
| `AC/AD-AdminSDHolder-Tampering.esql` | AC-6 | AdminSDHolder persistence |
| `AC/AC-6-LSASS-Memory-Dump.esql` | AC-6 | Credential Dumping (Mimikatz) |
| `AC/AD-GPO-Modification-Detection.esql` | AC-16 | GPO manipulyatsiyasi |
| `AC/AC-Sensitive-Group-Monitoring.esql` | AC-2 | Nozik AD guruhlar nazorati |
| `AC/AC-2-j-Brute-Force-Success.esql` | AC-2(j) | Brute Force & Password Spraying |
| `AC/AC-2-Privileged-Account-Creation.esql` | AC-2 | Yangi Admin yaratilishi |
| `AC/AC-6-10-Privilege-Escalation-PrintSpooler.esql` | AC-6(10) | PrintNightmare exploit |

---
*Last Updated: 2026-01-30*
*System: UpDive SIEM / Enterprise Ultimate Edition*
