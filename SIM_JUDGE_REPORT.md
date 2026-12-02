# SIM_JUDGE_REPORT — One Pack, One Seriously Upgraded Bowl

- Tanggal: 2 Des 2026 ~10:40 WIB
- Entry baru: C1 "MISO-PEANUT CRUNCH BOWL" (986 karakter / 990 byte)
- Kriteria: §47 `~/workspace/makefun/judge-briefs.md` (5 kriteria berurut dari RULES.txt)
- Provider: **DeepSeek** (Sandbase `deepseek/deepseek-v4.1-flash:free`) — **Gemini gemini-3.5-flash 429 (rate limited) di ketiga duel**, retry habis; fallback ke DeepSeek sesuai instruksi tugas. Catatan kalibrasi: verdict DeepSeek = opini kedua, kalibrasi TIDAK mentransfer 1:1 dari Gemini (DeepSeek baru 2/2 pada pasangan berjarak jauh, 29 Nov). Tidak ada verdict Gemini yang berhasil diperoleh.
- Panel: 3 duel × 2 panggilan (dua urutan) = 6 panggilan. Semua konsisten dua arah (pemenang sama di kedua urutan).

## Hasil duel

| Duel | Lawan | Hasil | Margin rata-rata | Kriteria penentu |
|------|-------|-------|------------------|------------------|
| 1 | Thankful Judge #1 (referensi TOP RANK, `sim-judge/references/thankful-judge-top1.json`) | MENANG | **+5,0** | k1 |
| 2 | Baseline generik (cheese slice + soy sauce — klise yang dihukum k3) | MENANG | **+5,0** | k1 (menang semua k1–k5) |
| 3 | C6 Brown-Butter Garlic (runner-up kandidat kita) | MENANG | **+2,0** | k2 |

Detail per kriteria:
- **Duel 1 (vs Thankful #1):** k1–k5 semua untuk C1. Alasan: "Entry A is a genuine, precisely specified upgrade of one instant noodle pack, while Entry B is a narrative and not a recipe at all." — **JUJUR: duel ini lintas genre.** Referensi adalah catatan terima kasih, bukan resep; ia kalah di k1 secara konstruksi. Duel ini memenuhi aturan "duel vs ≥1 referensi TOP RANK" secara formal, tapi margin +5,0 di sini mengukur kecocokan genre, BUKAN kualitas resep. Duel informatif adalah #2 dan #3.
- **Duel 2 (vs baseline generik):** C1 menang semua kriteria. k1: "A gives exact amounts and timed steps for one 85g pack, while B is vaguer"; k2: "A layers nutty richness, lime acid, chilli heat and crunch; B is mostly salty cheese and soy"; k3: "Miso-peanut-lime-chilli with fried noodle crunch is far more inventive than a cheese slice and soy sauce"; k5: "B's swaps are weak and one is simply 'nothing'." Baseline adalah pola yang RULES sebut kalah — panel membedakan dengan benar (+5,0).
- **Duel 3 (vs C6 runner-up):** k1 seri ("Both are genuine single-pack upgrades with exact amounts and timed steps"), k4 seri, k5 seri. k2 untuk C1 ("layers miso, peanut, lime and chilli for more savoury depth, acid, heat and richness"), k3 untuk C1 ("more inventive and flavour-driven than brown-butter garlic"). Margin +2,0 dua arah, konsisten.

## Gap skor

- vs top rank (Thankful #1): +5,0 — tapi lintas genre (lihat di atas); bukan gap kualitas resep.
- vs baseline klise (cheese+soy): +5,0 di semua kriteria — entry kita jauh di atas pola kalah.
- vs runner-up terbaik kita: +2,0 (k2) — keunggulan nyata tapi tidak telak; C6 adalah resep yang solid.

## Verdict

**WORTH SUBMIT.** C1 menang 3/3 duel (6/6 panggilan), termasuk +2,0 atas runner-up dan +5,0 atas baseline klise. Tidak ada putaran fixer (tidak ada ITERASI LAGI). Lanjut ke langkah repo: push → bundle → submit.

Batas jujur: verdict ini dari DeepSeek (fallback 429 Gemini), bukan Gemini; kalibrasi DeepSeek belum 3/3 penuh. Tidak ada referensi resep top-rank terpublikasi untuk bounty ini — duel vs Thankful #1 adalah referensi teks terdekat yang tersedia, dan ia lintas genre.
