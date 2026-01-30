# Detection Engineering Scope Document: NIST SP 800-53 (Rev 5)

## Overview

This document defines a comprehensive detection implementation strategy for **Elastic Security** using **ESQL**. It covers critical NIST SP 800-53 families: **AU** (Audit), **SI** (System Integrity), **AC** (Access Control), **IR** (Incident Response), **SC** (Communications Protection), **CM** (Configuration Management), and **IA** (Identification & Authentication).

---

| NIST Control ID | Rule Title | Log Source & Event IDs | Key Fields (ESQL Target) | Detection Logic (Pseudocode/ESQL Concept) | False Positive Scenarios | Blind Spots |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **AU-6(1)** | `AU_Audit_Log_Cleared` | `winlog.channel: Security`, `1102`, `linux.auditd` | `event.code`, `user.id` | `FROM logs-* \| WHERE event.code == "1102" OR (event.action == "cleared-log") \| STATS count() BY user.name, host.name` | Scheduled maintenance or log rotation scripts. | Direct disk wiping of `.evtx` files bypassing service. |
| **SI-4(12)** | `SI_Suspicious_PowerShell_Reflection` | `PS/Ops`, `4104` | `powershell.file.script_block_text` | `FROM logs-* \| WHERE powershell.file.script_block_text LIKE "*System.Reflection.Assembly*" \| STATS count() BY user.name` | Advanced IT automation/deployment agents. | Obfuscated script blocks (XOR/Base64) evading string match. |
| **AC-6(10)** | `AC_Privilege_Escalation_PrintSpooler` | `Security`, `4688` | `process.parent.name`, `process.name` | `FROM logs-* \| WHERE process.parent.name == "spoolsv.exe" AND process.name != "conhost.exe"` | Legitimate print driver updates or installations. | Code injection into existing processes (no child spawn). |
| **IA-2(1)** | `IA_MFA_Bypass_Anomalous_Logon` | `Okta/AzureAD`, `user.session.start` | `okta.debug_context.debug_data.mfa_type` | `FROM logs-* \| WHERE event.dataset == "okta.system" AND okta.debug_context.debug_data.mfa_type IS NULL \| STATS count() BY user.name, source.ip` | Internal apps not requiring MFA or legacy auth protocols. | Session hijacking where MFA was already completed. |
| **SC-7(3)** | `SC_Unauthorized_Network_Bridge` | `Netflow`, `WinEventLog:System`, `7045` | `network.protocol`, `destination.port` | `FROM logs-* \| WHERE destination.port == 443 AND network.protocol != "https" \| STATS count() BY source.ip, process.name` | Custom enterprise applications using port 443 for non-web traffic. | Encrypted tunnels (VPN over HTTPS) that mimic standard TLS. |
| **CM-3(f)** | `CM_Unauthorized_Port_Binding` | `linux.auditd`, `Sysmon: 3` | `process.name`, `destination.port` | `FROM logs-* \| WHERE destination.port IN (22, 23, 3389) AND user.name != "root" \| STATS count() BY process.name, host.name` | Developers testing services on standard ports locally. | Port knocking or non-standard listeners not captured by Sysmon. |
| **AC-2(j)** | `AC_Brute_Force_then_Success` | `Security: 4624, 4625` | `source.ip`, `user.name` | `FROM logs-* \| STATS fails = COUNT_IF(event.code == "4625"), wins = COUNT_IF(event.code == "4624") BY source.ip \| WHERE fails > 10 AND wins > 0` | Users forgetting passwords and eventually succeeding. | Low-and-slow brute force (below the 10-count threshold). |
| **IA-5(1)** | `IA_Stolen_Credential_Usage` | `AzureAD / WinLogon` | `source.geo.country_iso_code`, `user.name` | `FROM logs-* \| STATS dc = COUNT_DISTINCT(source.geo.country_iso_code) BY user.name \| WHERE dc > 2` | Traveling employees using multiple VPN exit nodes. | Proxies/VPNs that stay within the same country exit point. |
| **SC-8(1)** | `SC_Data_Exfiltration_DNS_Tunneling` | `DNS Logs`, `Packetbeat` | `dns.question.name` | `FROM logs-* \| EVAL len = LENGTH(dns.question.name) \| WHERE len > 100 \| STATS count() BY dns.question.registered_domain, host.name` | Legit CDN domains with long subdomains or security telemetry. | Slow exfiltration using small packets over long periods. |
| **SI-7** | `SI_File_Integrity_System_Binary_Change` | `Elastic Defend`, `Sysmon: 11` | `file.path`, `process.name` | `FROM logs-* \| WHERE file.path LIKE "C:\\Windows\\System32\\*" AND NOT process.name IN ("trustedinstaller.exe", "msiexec.exe")` | Official Windows updates or patches. | Changes made via direct disk writes bypassing filesystem drivers. |
| **IR-4** | `IR_Lateral_Movement_RDP_Shadowing` | `Security: 4624`, `LogonType: 10` | `source.ip`, `logon.type` | `FROM logs-* \| WHERE logon.type == "10" AND NOT source.ip LIKE "10.*.*.*" \| STATS count() BY user.name, source.ip` | Authorized remote support/vendors via RDP. | Lateral movement using RDP over SSH tunnels or custom ports. |

---

## ESQL Advanced Implementation Strategy

### 1. Enrichment for Context

Use the `ENRICH` command to map `user.name` against an `admin_users` policy to flag unauthorized administrative activity more accurately.

```esql
FROM logs-*
| ENRICH admin_policy ON user.name
| WHERE event.code == "4624" AND is_admin == false AND group.name == "Domain Admins"
```

### 2. Anomaly Detection (Baseline)

Use `STATS` to calculate Z-scores for volume-based detections (e.g., failed logins).

```esql
FROM logs-*
| WHERE event.code == "4625"
| STATS failures = count() BY host.name
| EVAL baseline = 5
| WHERE failures > (baseline * 3)
```

## Maintenance & Review

- **Quarterly Review:** All logic should be tested against the latest MITRE ATT&CK framework updates.
- **FP Tuning:** Rules with >20% false positive rates must be moved to "Development" status for further restriction (e.g., adding `user.id` exclusions).
