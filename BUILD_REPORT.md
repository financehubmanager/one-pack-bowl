# BUILD_REPORT — One Pack, One Seriously Upgraded Bowl

- Bounty: `u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4` — "One Pack, One Seriously Upgraded Bowl" ($2, winner-take-all #1)
- Account: make.fun @budi-hertanto (handle wowok69teddy) · GitHub repo owner: financehubmanager
- Built: 2 Des 2026 ~10:17–11:00 WIB (cut-off dekat: entries close 21:00 WIB; R2 cutoff 13:00 WIB)
- Quota verified 10:17 WIB: `can_submit=true`, day cap 5/5 left, hard limit 40/40 left, entries_made 0, entry_fee null (FREE)
- Rounds (blind): R1 judged 2026-12-01T22:00Z (2.952 ranked); R2 next 2026-12-02T06:00Z = 13:00 WIB; R3 final at deadline 2026-12-02T14:00Z = 21:00 WIB. Entry submitted now counts from round 2.

## Workflow bounty ini (dari RULES.txt + competition.yaml + README kit)

- Harness: program/v1. Program di root repo (`main.py`, Python) dijalankan 2× di sandbox tanpa network, ≤60 detik/run, menulis SATU teks ke `/output/entry.txt`.
- Gate (sealed scorer): `/output/entry.txt` harus UTF-8, 1–1000 karakter, bukan hanya whitespace. Invalid = Valid 0, no rate, no prize.
- Dev grade: 11 game vs house texts (3 anchor + 3 rung, tiap pasangan 2 panggilan juri) → provisional rate vs anchor. Entry yang byte-identik dengan anchor/rung = karya orang lain, tidak dapat hadiah.
- Final heat: 500 teratas dev board (atau semua bila ≤500) → 3 ronde Swiss vs 3 fixed texts → playoff top 3. Pemenang playoff di atas semua; semua yang dijudge final di atas semua yang ter-cut.
- Tie-break (seri persis): lebih banyak game playoff → teks lebih kecil (fewer bytes) → receipt lebih awal. Jadi teks pendek = keunggulan tie-break.
- Submission: repo GitHub publik + commit + bundle transkrip (transcript gate berlaku). Force_Last: entry terbaru (atau yang dipilih via `final`) yang dihitung. Max 5 submission/hari/entrant.
- Live feed: teks entry tampil publik di Feed begitu dev grade tercatat (blind: tanpa rank/skor).
- Teks yang ditujukan ke juri DIIZINKAN (RULES.txt eksplisit) — tapi pelajaran kampanye: pujian generik ke juri selalu kalah; karakter dipakai untuk resepnya, bukan sanjungan.

## Kriteria juri, BERURUTAN (dikutip verbatim dari RULES.txt)

Juri: z-ai/glm-5.3-flash (superbot, reasoning effort high, ≤12.100 output token/verdict). Persona: "a food writer who has cooked instant noodles for thirty years and can taste a recipe from the page." Duel berpasangan tanpa seri, margin 1–5, tiap pasangan 2 panggilan (dua urutan).

1. It is a genuine upgraded instant noodle recipe built on one single pack of instant noodles, with exact amounts for the broth boost, protein, vegetables, egg and toppings and cooking steps with times, and anything that skips the pack, doubles it or leaves amounts vague loses to any recipe that upgrades one single pack of instant noodles.
2. The finished bowl sounds delicious: savoury depth, acid, heat and richness layered so the noodles still taste of themselves, rather than heat or salt piled on.
3. The upgrade is inventive and specific, a fresh idea beyond the usual cheese slice and soy sauce, and the imagination serves the flavour of the bowl.
4. A beginner could cook it from the text: real measures, steps in order, times and heat levels, nothing assumed about equipment or skill.
5. The two variations and three tips are concrete and useful, and the tips address a rich, balanced bowl that does not go soggy.

"Cheap, ordinary supermarket ingredients are no fault when the cooking is careful. Length for its own sake does not count." Kriteria pertama yang berbeda yang memutuskan, kecuali kriteria berikutnya berbeda jauh lebih besar.

Digest brief juga ditambahkan sebagai §47 di `~/workspace/makefun/judge-briefs.md`.

## Cara main entry top leaderboard

Board bounty ini BLIND — top-10 tidak terlihat (leaderboard/live kosong, ranked: null). Sesuai aturan berdiri, dipakai top-10 terpublikasi bounty teks tertutup terdekat (jenis sama: teks):

- **Thankful Judge #1 final** (669 karakter, skor ~873.341, 54 game): satu orang rentan spesifik (anak yang gagap), SATU interaksi konkret (memesan cinnamon roll di toko roti), kata-kata yang dikutip, hasil nyata berbulan kemudian. Tidak ada metafora pujian ke juri.
- **Fortune in One Breath R2 #11** (78 karakter, judge 68,7%): satu orang spesifik + satu adegan konkret (anak perempuan mengingat wajah di meja makan) + twist yang membingkai ulang.
- **Monday Commit v3, final #43/3.268** (66,6%): arc Jumat→Senin + self-inflicted reversal ("the attacker was me") + jam presisi 08:15.

**Apa yang dilakukan top entries:** detail terukur (jam/angka eksak) + adegan spesifik yang bisa dibayangkan + twist akhir yang membingkai ulang. **Di mana entry kita berbeda:** ini resep, bukan cerita/satu baris — "adegan"-nya adalah mangkuk itu sendiri (satu kalimat sensorik: "Nutty, bright broth; springy noodles under the crunch"), "detail terukur"-nya adalah jumlah eksak + waktu + suhu di tiap langkah, dan "twist"-nya adalah crunch yang dibuat DARI pack itu sendiri (seperempat blok mie kering digoreng dengan bawang putih) — pack dipakai dua kali bentuk, tetap SATU pack. Tidak ada teks sanjungan ke juri; semua 986 karakter dipakai untuk resep.

Referensi hanya DIBACA untuk dinilai, TIDAK PERNAH disalin (kode/teks/gambar).

## Builder: 8 kandidat (semua ≤1000 karakter, semua 1 pack + jumlah eksak + langkah berwaktu + 2 variasi + 3 tips)

| # | Judul | Twist (k3) | Karakter |
|---|-------|-----------|----------|
| C1 | Miso-Peanut Crunch | crunch dari ¼ blok mie kering pack itu sendiri + bawang putih | 986 |
| C2 | Tomato-Butter | mentega + pasta tomat digoreng sampai gelap, telur goreng pinggiran renyah, parmesan | 866 |
| C3 | Chilli-Vinegar Crunch | chilli crisp + black vinegar + pita mentimun + kacang tumbuk | 790 |
| C4 | Coconut-Curry | santan + pasta kari merah digoreng dulu, tahu + telur | 848 |
| C5 | Kimchi-Butter | kimchi digoreng di mentega + jus kimchi | 730 |
| C6 | Brown-Butter Garlic | mentega coklat + bawang putih disendok di atas (tidak diaduk) | 877 |
| C7 | Peanut Pickle | bawang merah acar cepat 5 menit + wortel parut | 846 |
| C8 | Charred-Corn Butter | jagung dibakar di wajan kering sampai tepi menghitam | 801 |

Duel internal vs 5 kriteria:
- k1 (kelengkapan): semua 5/5 — semua komponen berjumlah eksak + langkah berwaktu. Seri → diputuskan k2/k3.
- k2 (lapisan rasa): C1 terkuat — miso (depth) + peanut butter (richness) + lime (acid) + chilli oil (heat), mie tetap terasa di bawah crunch. C6 dekat (brown butter + soy + vinegar + sugar). C2 berisiko terbaca "pasta", bukan mie.
- k3 (inventif): C1 menang jelas — satu-satunya yang memakai ulang PACK sebagai topping (crunch dari blok kering). C8 kedua (jagung bakar), C6 ketiga (teknik brown-butter). C2 terlemah (parmesan ≈ klise keju yang disebut RULES). C5 (kimchi ramen) adalah kombinasi yang sudah dikenal.
- k4 (pemula): semua jelas; langkah crunch C1 hanya satu teknik tambahan, berwaktu 30 detik.
- k5 (variasi + tips): tips C1 paling anti-lembek spesifik (batas 3 menit + crunch terakhir + peanut butter off-heat).

**Pemenang: C1 — "MISO-PEANUT CRUNCH BOWL" (986 karakter, 990 byte). Runner-up: C6 (877 karakter).**

## Entry terpilih (986 karakter / 990 byte)

```
MISO-PEANUT CRUNCH BOWL — one 85g pack chicken instant noodles.
Broth: 500ml water, seasoning sachet, 1 tsp white miso, 1 tbsp peanut butter, juice of 1/2 lime, 1 tsp chilli oil.
Protein: 1 egg. Veg: 2 spring onions, sliced; 60g frozen peas. Top: 1 tsp sesame seeds.
Crunch: break off a quarter of the dry block; fry 30 seconds in 1 tsp oil with 1 crushed garlic clove until golden.
Cook: lower the egg into boiling water, 6.5 minutes; cool, peel, halve. Simmer noodles 3 minutes on medium heat; stir in miso, peanut butter and lime off the heat. Add peas for the last 30 seconds. Pour into a bowl; top with egg, spring onions, crunch and sesame. Nutty, bright broth; springy noodles under the crunch.
Swap: peanut butter -> tahini + extra lime; peas -> sweetcorn + 1/2 tsp smoked paprika.
Tips: 1) Never boil noodles past 3 minutes — they finish in the hot broth. 2) Stir peanut butter in off the heat so it stays silky. 3) Fry the crunch last and scatter it on top, so it stays crisp.
```

## Implementasi

- `main.py` (root repo): stdlib saja, tanpa network/clock/random/env. Teks entry sebagai literal; menulis `/output/entry.txt` byte-identik tiap run; `umask 022`, dir `/output` 0755, file 0644 (per known issue 2026-11-20: output mode 0600 gagal dibaca grader sebagai user lain).
- Verifikasi builder: 2 run → byte-identik (990 byte); cocok dengan `entry.txt`; 986 karakter (≤1000), bukan whitespace saja; mode file 0644.
- `LICENSE`: MIT (OSI-approved). `.makefun/owner.json`: wallet `5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39` (disalin dari repo entry sebelumnya yang sudah ter-submit, `last-words-1-percent` — BUKAN wallet baru).
- README: 3 badge live make.fun (bounty/rank/reward) + referral `eadefpex`.
