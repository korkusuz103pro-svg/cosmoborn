# Security Policy

## Reporting a Vulnerability
Please do not open a public issue for security vulnerabilities, exposed credentials, or release integrity concerns.
Report privately via **GitHub Security Advisories** or email `supportcosmoborn@gmail.com`.

## Scope
- Dependency vulnerabilities and build/release integrity (SHA-256 verification)
- Accidental leakage of birth data, PII, API keys, or secrets
- Calculation/parser issues that can cause crashes or denial of service
- Edge Worker security (`cosmoborn.cosmoborn-tr.workers.dev`, Turnstile, E2EE, rate limiting)

## Unsigned Windows Binary & Code-Signing Roadmap
Current `v4.1.0` portable Windows `.exe` builds are **unsigned** student/non-commercial releases, which may trigger a Windows Defender SmartScreen notice on first launch.
- Every GitHub Release publishes a verified **SHA-256 checksum** in [`checksums/SHA256SUMS.txt`](checksums/SHA256SUMS.txt) (verified automatically in CI against `README.md` and `README.tr.md`) and links directly to the **VirusTotal file report** by SHA-256.
- **Planned:** Evaluate free open-source/academic code signing (e.g., **SignPath Foundation** or institutional **TÜBİTAK / university certificate**) for future signed releases.
