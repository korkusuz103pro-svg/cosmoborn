## Summary
Describe the documentation, benchmark, fixture, or workflow update.

## Verification Checklist
- [ ] Zero proprietary source code (`.js`, `.ts`, `.py` app code) or binaries (`.exe`, `.asar`, `.pak`) added.
- [ ] If checksums changed, `checksums/SHA256SUMS.txt`, `README.md`, and `README.tr.md` all match identically.
- [ ] All relative links and image paths in `README.md` / `README.tr.md` exist on disk.
- [ ] `python3 docs/benchmarks/verify_metrics.py` passes locally.
