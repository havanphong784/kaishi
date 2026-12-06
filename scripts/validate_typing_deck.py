"""Reimport and audit the typing package without opening a personal Anki profile."""
from __future__ import annotations

import csv
import argparse
import json
import re
import shutil
import tempfile
from pathlib import Path

from anki.collection import Collection
from aqt.sound import av_refs_to_play_icons
from build_typing_deck import ROOT, DECK_NAME, MODEL_NAME, digest, import_package


def media_hashes(collection: Collection) -> dict[str, str]:
    return {path.name: digest(path) for path in Path(collection.media.dir()).iterdir() if path.is_file()}


def run(package: Path | None = None, previous: Path | None = None) -> dict:
    source = ROOT / "Kaishi.1.5k.v2.4.3.apkg"
    package = (package or ROOT / "kaishi.apkg").resolve()
    qa = ROOT / "dist" / "kaishi-qa"
    qa.mkdir(parents=True, exist_ok=True)
    source_hash = digest(source)
    with (ROOT / "translations/vi.tsv").open(encoding="utf-8", newline="") as stream:
        translations = {(row["Word"], row["Sentence"]): row for row in csv.DictReader(stream, delimiter="\t")}
    with tempfile.TemporaryDirectory(prefix="kaishi-validate-") as temporary:
        base = Collection(str(Path(temporary) / "source.anki2"))
        target = Collection(str(Path(temporary) / "target.anki2"))
        try:
            import_package(base, source)
            original_ids = base.find_notes('note:"Kaishi 1.5k"')
            original_notes = [base.get_note(nid) for nid in original_ids]
            original_snapshot = {note.guid: dict(note.items()) for note in original_notes}
            original_model = base.models.by_name("Kaishi 1.5k")
            original_cards = base.db.all("select id,nid,did,ord,type,queue,due,ivl,factor,reps,lapses from cards order by id")
            original_media = media_hashes(base)
            vocabulary = {(note["Word"], note["Sentence"]): note for note in original_notes if note["Word Reading"]}
            source_order = [base.get_note(nid)["Word"] for nid in base.db.list("select nid from cards order by due,id") if base.get_note(nid)["Word Reading"]]

            import_package(target, package)
            assert target.note_count() == target.card_count() == 1500
            assert target.db.scalar("pragma integrity_check") == "ok"
            assert target.db.scalar("select count(*) from cards where type<>0 or queue<>0 or reps<>0") == 0
            assert target.db.scalar("select count(*) from revlog") == 0
            model = target.models.by_name(MODEL_NAME)
            assert model and len(model["tmpls"]) == 1
            assert target.models.by_name("Kaishi 1.5k") is None
            assert target.decks.by_name(DECK_NAME)
            assert target.decks.by_name("Kaishi 1.5k") is None
            assert "{{type:Word}}" in model["tmpls"][0]["qfmt"]
            assert "{{Word}}" not in model["tmpls"][0]["qfmt"]
            assert "{{Word Audio}}" not in model["tmpls"][0]["qfmt"]
            assert "<details" not in model["tmpls"][0]["afmt"]
            assert '<div class="kaishi-picture">{{Picture}}</div>' in model["tmpls"][0]["afmt"]
            assert "kaishi-instruction" not in model["tmpls"][0]["qfmt"]
            assert "kaishi-instruction" not in model["tmpls"][0]["afmt"]
            assert media_hashes(target) == original_media

            guids = set()
            new_order = []
            sample = None
            rendered = 0
            for card_id in target.find_cards("", order="c.due"):
                card = target.get_card(card_id)
                note = card.note()
                key = (note["Word"], note["Sentence"])
                assert key in vocabulary
                assert dict(vocabulary[key].items()).items() <= dict(note.items()).items()
                assert note["Word Meaning (VI)"] == translations[key]["Word Meaning (VI)"]
                assert note["Sentence Meaning (VI)"] == translations[key]["Sentence Meaning (VI)"]
                assert note.guid == note["Study Key"] and note.guid not in original_snapshot
                guids.add(note.guid)
                new_order.append(note["Word"])
                output = card.render_output()
                assert output.question_text.count("[[type:Word]]") == 1
                assert output.answer_text.count("[[type:Word]]") == 1
                assert "{{" not in output.question_text and "{{" not in output.answer_text
                assert not output.question_av_tags
                source_audio = vocabulary[key].cards()[0].render_output().answer_av_tags
                assert output.answer_av_tags == source_audio
                if note["Word"] == "日本語":
                    sample = (note, output)
                rendered += 1
            assert len(guids) == 1500 and new_order == source_order
            assert sample is not None
            note, output = sample
            css = model["css"]
            for filename in re.findall(r'src="([^"]+)"', note["Picture"]):
                shutil.copy2(Path(target.media.dir()) / filename, qa / filename)
            def document(content: str) -> str:
                return '<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><style>' + css + '</style><body class="card">' + av_refs_to_play_icons(content) + '</body></html>'
            front = output.question_text.replace("[[type:Word]]", '<center><input type="text" id="typeans"></center>')
            (qa / "front.html").write_text(document(front), encoding="utf-8")
            variants = {}
            for answer in ("日本語", "にほんご", "ニホンゴ", "ﾆﾎﾝｺﾞ", " にほんご ", "にほんこ", "にほんごう", "にほんぎょ", "", "nihongo", "日本"):
                back = output.answer_text.replace("[[type:Word]]", target.compare_answer(note["Word"], answer))
                variants[answer] = document(back)
            (qa / "fixtures.json").write_text(json.dumps(variants, ensure_ascii=False), encoding="utf-8")

            # Import beside the source, then import once more to detect duplicates.
            import_package(base, package)
            assert base.note_count() == base.card_count() == 3001
            for note_id in original_ids:
                note = base.get_note(note_id)
                assert dict(note.items()) == original_snapshot[note.guid]
            assert base.models.by_name("Kaishi 1.5k") == original_model
            assert base.db.all("select id,nid,did,ord,type,queue,due,ivl,factor,reps,lapses from cards where nid in (select id from notes where mid=?) order by id", original_model["id"]) == original_cards
            import_package(base, package)
            assert base.note_count() == base.card_count() == 3001
            assert digest(source) == source_hash
            upgrade_checked = False
            if previous:
                existing = Collection(str(Path(temporary) / "existing.anki2"))
                try:
                    import_package(existing, previous)
                    previous_model_id = existing.models.by_name(MODEL_NAME)["id"]
                    note_snapshot = existing.db.all("select id,guid,mid,flds,tags from notes order by id")
                    practiced = existing.get_card(existing.find_cards("")[0])
                    practiced.type, practiced.queue = 2, 2
                    practiced.due, practiced.ivl = 31, 21
                    practiced.reps, practiced.lapses, practiced.factor = 9, 1, 2500
                    existing.update_card(practiced)
                    schedule_snapshot = existing.db.all("select id,nid,did,ord,type,queue,due,ivl,factor,reps,lapses from cards order by id")
                    import_package(existing, package)
                    updated_model = existing.models.by_name(MODEL_NAME)
                    assert existing.note_count() == existing.card_count() == 1500
                    assert updated_model["id"] == previous_model_id
                    assert updated_model["css"] == model["css"]
                    assert updated_model["tmpls"][0]["qfmt"] == model["tmpls"][0]["qfmt"]
                    assert updated_model["tmpls"][0]["afmt"] == model["tmpls"][0]["afmt"]
                    assert note_snapshot == existing.db.all("select id,guid,mid,flds,tags from notes order by id")
                    assert schedule_snapshot == existing.db.all("select id,nid,did,ord,type,queue,due,ivl,factor,reps,lapses from cards order by id")
                    upgrade_checked = True
                finally:
                    existing.close()
            report = {
                "file": str(package), "bytes": package.stat().st_size, "sha256": digest(package),
                "source_sha256": source_hash, "source_unchanged": True,
                "notes": 1500, "cards": 1500, "rendered_cards": rendered,
                "new_cards_with_no_review_history": True, "source_order_preserved": True,
                "source_fields_and_translations_preserved": True,
                "media_files": len(original_media), "media_content_hashes_match_source": True,
                "independent_import_beside_original": True, "repeat_import_creates_no_duplicates": True,
                "sqlite_integrity": "ok", "deck": DECK_NAME,
                "upgrade_preserves_existing_cards_and_schedule": upgrade_checked,
            }
            (qa / "validation.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
            return report
        finally:
            target.close()
            base.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package", type=Path)
    parser.add_argument("--previous", type=Path)
    args = parser.parse_args()
    print(json.dumps(run(args.package, args.previous), ensure_ascii=False, indent=2))
