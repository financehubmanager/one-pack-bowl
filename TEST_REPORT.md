# TEST_REPORT — One Pack, One Seriously Upgraded Bowl

- Tester: verifikasi independen (langkah terpisah dari builder, sesi yang sama)
- Tanggal: 2 Des 2026 ~10:30 WIB
- Entry: C1 "MISO-PEANUT CRUNCH BOWL" (986 karakter / 990 byte)

## Verifikasi yang dijalankan

1. **Run segar dari nol:** `/output` dihapus, `python3 main.py` dijalankan 2×; kedua run byte-identik (cmp bersih, 990 byte) dan cocok dengan teks entry builder.
2. **Gate (RULES.txt):** UTF-8, 986 karakter (batas 1–1000) ✓, 990 byte, bukan hanya whitespace ✓.
3. **Audit kode:** `main.py` hanya `import os`; tanpa random/time/socket/urllib/datetime/`os.environ`; satu `open()` hanya untuk menulis output. Stdlib saja, deterministik.
4. **Mode file:** `/output/entry.txt` mode 0644 (per known issue 2026-11-20 — output 0600 gagal dibaca grader); dir `/output` 0755.
5. **Audit isi vs 5 kriteria juri:**
   - k1: "one 85g pack" dinyatakan; Broth/Protein/Veg/Top/Crunch/Cook semua berjumlah eksak (500ml, 1 tsp, 1 tbsp, 60g, 1 egg, 2 spring onions, 1 clove); langkah berwaktu (6.5 min, 3 min, 30 sec ×2) + suhu (medium heat, boiling water, off the heat). ✓
   - k2: lapisan depth (miso) + richness (peanut butter) + acid (lime) + heat (chilli oil); kalimat sensorik "Nutty, bright broth; springy noodles under the crunch." ✓
   - k3: twist crunch dari ¼ blok mie kering pack itu sendiri — bukan cheese slice / soy sauce. ✓
   - k4: ukuran nyata, langkah berurutan, waktu + suhu disebut; tidak ada asumsi peralatan/skill. ✓
   - k5: tepat 2 variasi (2× "->") + 3 tips bernomor, ketiganya konkret dan anti-lembek (batas 3 menit, peanut butter off-heat, crunch terakhir). ✓
6. **File repo:** `main.py`, `LICENSE` (MIT, OSI-approved), `README.md` (3 badge live + referral eadefpex), `.makefun/owner.json` (wallet `5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39` — sama dengan repo entry sebelumnya yang sudah ter-submit), `BUILD_REPORT.md`, `CANDIDATES.md`. Semua ada.

## Cacat

Tidak ada cacat. Tidak ada perbaikan (FIX_REPORT tidak diperlukan).

## Verdict

**LAYAK SUBMIT.** Lanjut ke gerbang sim-judge.
