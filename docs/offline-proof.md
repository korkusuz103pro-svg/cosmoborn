# Offline 0-External-Packet Proof (`Cosmoborn v4.1.1`)

Cosmoborn executes **100% offline** by design. All fonts (14 local `.woff2` files), astronomical tables (`VSOP87D`, `ELP-2000/82`, `IAU 2000B`), 315 city coordinates, 60 constellations, 66 glossary terms, 45 Hipparcos/Gaia stars, and cultural calendars reside locally inside the encrypted `core.pak` vault.

## 1. Real Socket Capture (`Get-NetTCPConnection` on Windows 11 x64)

Measured on `Cosmoborn 4.1.1.exe` (`83,423,471` B, SHA-256: `587A80DE99793C36B4DB576278434FCAF4C119830CFB5841E7AD2E2AFA29A39E`) on `2027-01-02`:

```text
COSMOBORN_PIDS=9768,22612,25404,25920,23088
TOTAL_SOCKETS=19
EXTERNAL_CONNECTIONS=0

LocalAddress LocalPort RemoteAddress RemotePort       State OwningProcess
------------ --------- ------------- ----------       ----- -------------
127.0.0.1        56103 127.0.0.1          41937 Established         22612
127.0.0.1        56102 127.0.0.1          41937 Established         22612
127.0.0.1        56101 127.0.0.1          41937 Established         22612
127.0.0.1        56100 127.0.0.1          41937 Established         22612
127.0.0.1        56099 127.0.0.1          41937 Established         22612
127.0.0.1        56098 127.0.0.1          41937 Established         22612
127.0.0.1        41937 127.0.0.1          56100 Established         25920
127.0.0.1        41937 127.0.0.1          56103 Established         25920
127.0.0.1        41937 127.0.0.1          56098 Established         25920
127.0.0.1        41937 127.0.0.1          56101 Established         25920
127.0.0.1        41937 127.0.0.1          56102 Established         25920
127.0.0.1        41937 0.0.0.0                0      Listen         25920
127.0.0.1        41937 127.0.0.1          56099 Established         25920
```

**Result:** `EXTERNAL_CONNECTIONS = 0`. Every socket is strictly `127.0.0.1` loopback between the Electron renderer process and the local authenticated `core.pak` server (`cosmo_sid` + `X-Cosmo-Auth`).

## 2. How to Reproduce Independently

### Method A — PowerShell Socket Audit
```powershell
$p = Get-Process -Name "Cosmoborn*"
Get-NetTCPConnection | Where-Object { $p.Id -contains $_.OwningProcess } |
  Select-Object LocalAddress, LocalPort, RemoteAddress, RemotePort, State, OwningProcess |
  Format-Table -AutoSize
```

### Method B — `netstat` Quick Check
```powershell
netstat -ano | findstr "Cosmoborn"
```
Confirm no non-`127.0.0.1` remote addresses appear during chart generation, 3D Orrery navigation, house-system switching, or JPL DE440 Ephemeris Lab export.

### Method C — Windows Resource Monitor / Airplane Mode Test
1. Open **Resource Monitor (`resmon.exe`) → Network → TCP Connections**. *(Attach screenshot here during jury presentation: `[EKRAN GÖRÜNTÜSÜ ALANI: resmon.exe TCP Connections]`)*
2. Enable **Airplane Mode** (or add an outbound Windows Firewall block rule for `Cosmoborn.exe`).
3. Launch Cosmoborn and compute a full chart, 3D Orrery, 12-house aspect wheel, 66-term glossary lookup, Cosmic Passport, and CSV/JSON export — all core modules operate identically with zero errors.

## 3. Offline Core vs Optional Online Modules

| Module | Mode | Network Traffic | Notes |
| --- | --- | --- | --- |
| VSOP87D + ELP-2000/82 + IAU 2000B Ephemeris | **100% Offline** | None (`0` bytes) | Bundled inside `core.pak` |
| 60-Constellation Sky Dial & 3D Solar System Orrery | **100% Offline** | None (`0` bytes) | Pure HTML5 Canvas 2D |
| Placidus / Equal / Whole Sign Houses & Aspect Wheel | **100% Offline** | None (`0` bytes) | Safe `|φ|>66°` fallback |
| JPL DE440 Ephemeris Lab (108 Checkpoints) & CSV/JSON | **100% Offline** | None (`0` bytes) | Local computation & export |
| Cosmic Space Passport (45 Hipparcos/Gaia stars) | **100% Offline** | None (`0` bytes) | Planck 2018 CMB constants |
| 66-Term Glossary, 5 Calendars, 30 Languages (3 RTL) | **100% Offline** | None (`0` bytes) | 14 bundled `.woff2` fonts |
| **Aladin Lite DSS2** Telescope Survey Overlay | *Optional Online* | Opt-in HTTPS (`alasky.cds.unistra.fr`) | Only loads when user clicks survey layer |
| **Wikipedia** Historical Event External Links | *Optional Online* | Opt-in external browser open | Never fetched silently in background |
| **Release Update Check** (Full Edition only) | *Optional Online* | HTTPS (`cosmoborn.cosmoborn-tr.workers.dev`) | Disabled in offline / Airplane Mode |
