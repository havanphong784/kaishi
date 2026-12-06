# Kaishi 1.5k Vietnamese Deck Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans. Implement the tasks sequentially and verify each task before moving on.

**Goal:** Produce an importable Vietnamese Kaishi 1.5k deck from source v2.4.3 with accurate Vietnamese word and sentence meanings, while preserving its English fields and Japanese learning content.

**Architecture:** Keep reviewed translations in a UTF-8 TSV keyed by the exact source Japanese word and example sentence. A build script imports the source package through Anki's collection API, adds Vietnamese fields, fills the fields, updates the back template to show Vietnamese, then exports a separate APKG. A seed script uses the prior Vietnamese release as a reference only; unmatched rows and all language edits are reviewed before building.

**Tech Stack:** Python 3; Anki Python API bundled with Anki 26.09.4; standard-library `csv`/`unittest`; Anki APKG import/export. The checked-in source package has 1,500 vocabulary notes plus one introduction note. The 2024 Vietnamese v1.0.2 package has 1,500 vocabulary notes; matching source Japanese word+sentence pairs gives 1,454 exact matches and 1,481 matches after removing only HTML tags and punctuation for comparison, leaving 19 entries to translate or align explicitly.

**Spec:** `docs/superpowers/specs/2026-11-28-kaishi-vietnamese-translation-design.md`

## Global Constraints

- Dịch hai trường của 1.500 thẻ từ: `Word Meaning` và `Sentence Meaning`.
- Thêm trường nghĩa tiếng Việt riêng; giữ nguyên các trường tiếng Anh trong dữ liệu gốc.
- Mặt sau thẻ hiển thị nghĩa Việt theo mặc định; không sửa từ/câu tiếng Nhật, furigana, âm thanh, hình ảnh, tần suất, pitch accent hay lịch sử thẻ.
- Ghi chú, ghi chú pitch accent, thẻ giới thiệu và hướng dẫn ngoài hai trường nghĩa không nằm trong phạm vi dịch lần này.
- Không ghi đè gói nguồn. Tạo gói Việt hóa ở đường dẫn riêng.
- Keep exact source `Word` and `Sentence` values in the translation TSV; normalization is only for matching the legacy translation reference, never for replacing source text.
- Reject missing or duplicate translation keys instead of exporting a partially translated deck.

## Review Focus

- Vietnamese Unicode and HTML entities survive TSV and APKG round trips — test UTF-8 values such as `điện thoại`, `người`, and `tưởng tượng`.
- Repeated Japanese headwords with distinct example sentences remain separate — test matching by the `(Word, Sentence)` pair, never by `Word` alone.
- Japanese sentence formatting variations do not corrupt source content — test comparison normalization separately from stored exact source strings.
- All 19 entries without a normalized legacy-reference match receive explicit translations — test build rejection when any translation is blank or absent.
- APKG export retains non-translation content and media — test English field equality, Japanese/furigana/audio/picture equality, card/note counts, and a fresh Anki import.

---

### Task 1: Create and review the Vietnamese translation table

**Files:**
- Create: `translations/vi.tsv`
- Create: `translations/README.vi.md`
- Create: `scripts/seed_vietnamese_translations.py`
- Test: `tests/test_translation_data.py`

**Interfaces:**
- `seed_from_legacy(source_apkg: Path, legacy_apkg: Path, output_tsv: Path) -> SeedReport` extracts the 1,500 vocabulary notes, maps legacy Vietnamese values to current notes by exact or comparison-normalized `(Word, Sentence)`, and reports any ambiguous or unmapped source rows without guessing.
- TSV columns: `Word`, `Sentence`, `Word Meaning (VI)`, `Sentence Meaning (VI)`. The first two columns must exactly preserve the current source strings.

- [ ] **Step 1: Write failing tests** for 1,500 unique source keys, UTF-8 round-trip, duplicate headwords with different sentences, normalized matches that preserve exact source keys, and rejection/reporting of ambiguous or missing matches.
- [ ] **Step 2: Run tests and confirm the expected failures** because the manifest, tests, and seeding utility do not yet exist.
- [ ] **Step 3: Implement the legacy-deck seeder and generate `translations/vi.tsv`** from the previous public Vietnamese v1.0.2 APKG as a reference; do not add that 98 MB reference APKG to the repository.
- [ ] **Step 4: Review all 1,500 word glosses and sentence translations against the v2.4.3 English meanings and Japanese context; write fresh translations for the 19 unmatched rows and resolve all ambiguities.** Use a short Vietnamese style guide to keep glosses concise, sentences natural, and omitted Japanese subjects from becoming unjustifiably definite.
- [ ] **Step 5: Run `python -m unittest discover -s tests -p 'test_translation_data.py' -v`**; require all 1,500 non-empty translation rows and no duplicate keys.

### Task 2: Build Vietnamese fields into the Anki package

**Files:**
- Create: `scripts/build_vietnamese_deck.py`
- Test: `tests/test_build_vietnamese_deck.py`

**Interfaces:**
- `build_vietnamese_deck(source_apkg: Path, translations_tsv: Path, output_apkg: Path) -> None` imports the source into a temporary Anki collection, validates an exact one-to-one vocabulary translation match, appends fields named `Word Meaning (VI)` and `Sentence Meaning (VI)`, fills each vocabulary note, changes the back template to render those two Vietnamese fields, and exports to the requested new APKG path.
- Run the script and API tests with the Anki-bundled Python runtime and its `app_packages`; do not add a third-party runtime dependency.

- [ ] **Step 1: Write failing tests** for complete translation mapping, repeated headwords, missing/extra/duplicate TSV rows, preserving English fields, Vietnamese back-template rendering, the untouched introduction note, and unchanged Japanese/audio/picture fields.
- [ ] **Step 2: Run the new tests and confirm the expected failures.**
- [ ] **Step 3: Implement `build_vietnamese_deck()` using Anki's collection/model/import-export APIs**; add the new fields without renaming or overwriting the English fields, and leave all unrelated fields and media untouched.
- [ ] **Step 4: Run `PYTHONPATH=/usr/local/share/anki/app_packages /usr/local/share/anki/python/bin/python -m unittest discover -s tests -p 'test_build_vietnamese_deck.py' -v`**; require all tests to pass.

### Task 3: Produce, verify, and document the release artifact

**Files:**
- Modify: `README.md`
- Create: `dist/Kaishi.1.5k.Vietnamese.apkg` (build artifact; do not overwrite the source APKG)
- Test: `tests/test_build_vietnamese_deck.py` (end-to-end coverage)

**Interfaces:**
- Build command: `build_vietnamese_deck(source_apkg, translations_tsv, output_apkg)` from Task 2.
- Release artifact: `dist/Kaishi.1.5k.Vietnamese.apkg`.

- [ ] **Step 1: Build the release APKG** at `dist/Kaishi.1.5k.Vietnamese.apkg`; verify the source APKG checksum is unchanged.
- [ ] **Step 2: Run all tests with `PYTHONPATH=/usr/local/share/anki/app_packages /usr/local/share/anki/python/bin/python -m unittest discover -s tests -v`** and re-import the output using Anki 26.09.4; require a clean integrity check and complete media references.
- [ ] **Step 3: Manually inspect representative cards** covering omitted subjects, honorifics, multi-sense glosses, and the 19 entries that were unmatched to the previous Vietnamese package.
- [ ] **Step 4: Update `README.md`** with the Vietnamese deck artifact/build instructions, the exact two-field translation scope, and a note that other explanatory notes remain English.
