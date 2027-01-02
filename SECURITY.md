# Security Policy

## Reporting a Vulnerability
Please do not open a public issue for security vulnerabilities, exposed credentials, or release integrity concerns.
Report privately via **GitHub Security Advisories** or email `supportcosmoborn@gmail.com`.

## Scope
- Dependency vulnerabilities and build/release integrity (SHA-256 & Artifact Attestation verification)
- Accidental leakage of birth data, PII, API keys, or secrets
- Calculation/parser issues that can cause crashes or denial of service
- Edge Worker security (`cosmoborn.cosmoborn-tr.workers.dev`, Turnstile, E2EE, rate limiting)

## 0-TL Release Integrity & Windows SmartScreen Notice
Current `v4.1.1` portable Windows `.exe` builds do not yet use a commercial code-signing certificate, so Windows Defender SmartScreen may display an "Unknown publisher" notice on first launch.
- Every GitHub Release publishes a verified **SHA-256 checksum** in [`checksums/SHA256SUMS.txt`](checksums/SHA256SUMS.txt) (checked automatically in CI against `README.md`, `README.tr.md`, and live `/version.json`).
- Every published release binary is signed with **GitHub Artifact Attestation (SLSA Build Provenance)**:
  ```bash
  gh attestation verify Cosmoborn.4.1.1-GitHub-Trial.exe --repo korkusuz103pro-svg/cosmoborn
  ```
- Every Release links directly to the **VirusTotal SHA-256 analysis report** and provides a one-line PowerShell check: `Get-FileHash .\Cosmoborn.4.1.1-GitHub-Trial.exe -Algorithm SHA256`.
- For offline network isolation proof (`EXTERNAL_CONNECTIONS=0`), see [`docs/offline-proof.md`](docs/offline-proof.md).
- **Future Roadmap:** Evaluate an institutional/academic Authenticode certificate when available.
