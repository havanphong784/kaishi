"""Build an independent Vietnamese-to-Japanese typing APKG with Anki's APIs."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import tempfile
import time
from pathlib import Path

from anki.collection import Collection
from anki.import_export_pb2 import (
    ExportAnkiPackageOptions, ExportLimit,
    ImportAnkiPackageOptions, ImportAnkiPackageRequest,
)

ROOT = Path(__file__).resolve().parents[1]
DECK_NAME = "Kaishi 1.5k - Việt → Nhật (Nhập từ)"
MODEL_NAME = "Kaishi Việt → Nhật - Nhập từ v1"
FORMAT_VERSION = "kaishi-vi-ja-typing-v1"


def digest(path: Path) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            hasher.update(block)
    return hasher.hexdigest()


def import_package(collection: Collection, package: Path) -> None:
    collection.import_anki_package(ImportAnkiPackageRequest(
        package_path=str(package.resolve()),
        options=ImportAnkiPackageOptions(
            merge_notetypes=True, with_scheduling=True, with_deck_configs=True,
        ),
    ))
    # Low-level import updates the backend; refresh the Python note-type cache too.
    collection.models._clear_cache()


def build(source: Path, translations: Path, output: Path) -> dict:
    source, translations, output = source.resolve(), translations.resolve(), output.resolve()
    if output == source or output.exists():
        raise ValueError("Output must be a new file, separate from the source package")
    source_hash = digest(source)
    rows = {}
    with translations.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream, delimiter="\t")
        if reader.fieldnames != ["Word", "Sentence", "Word Meaning (VI)", "Sentence Meaning (VI)"]:
            raise ValueError("Unexpected translation columns")
        for row in reader:
            key = (row["Word"], row["Sentence"])
            if key in rows or not all(row.values()) or None in row:
                raise ValueError(f"Invalid or duplicate translation: {key!r}")
            rows[key] = row
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="kaishi-input-", dir=output.parent) as temporary:
        temporary = Path(temporary)
        collection = Collection(str(temporary / "collection.anki2"))
        try:
            import_package(collection, source)
            original_model = collection.models.by_name("Kaishi 1.5k")
            if original_model is None:
                raise ValueError("Missing Kaishi source note type")
            ordered_ids = collection.db.list(
                "select n.id from notes n join cards c on c.nid=n.id "
                "where n.mid=? group by n.id order by min(c.due), min(c.id)",
                original_model["id"],
            )
            originals = [collection.get_note(note_id) for note_id in ordered_ids]
            originals = [note for note in originals if note["Word Reading"].strip()]
            source_keys = {(note["Word"], note["Sentence"]) for note in originals}
            if len(originals) != 1500 or len(source_keys) != 1500 or source_keys != rows.keys():
                raise ValueError("Expected an exact match between 1,500 vocabulary notes and translations")
            notetype = collection.models.new(MODEL_NAME)
            names = [field["name"] for field in original_model["flds"]]
            names += ["Word Meaning (VI)", "Sentence Meaning (VI)", "Study Key"]
            for name in names:
                field = collection.models.new_field(name)
                field["font"] = "Noto Sans JP"
                field["size"] = 24
                collection.models.add_field(notetype, field)
            templates = ROOT / "templates" / "vi-ja-typing"
            template = collection.models.new_template("Việt → Nhập từ Nhật")
            template["qfmt"] = (templates / "front.html").read_text(encoding="utf-8")
            template["afmt"] = (templates / "back.html").read_text(encoding="utf-8")
            collection.models.add_template(notetype, template)
            notetype["css"] = (templates / "style.css").read_text(encoding="utf-8")
            notetype["sortf"] = names.index("Frequency")
            collection.models.add(notetype)
            deck_id = collection.decks.id(DECK_NAME)
            source_guids = {note.guid for note in originals}
            for position, original in enumerate(originals, start=1):
                note = collection.new_note(notetype)
                for name, value in original.items():
                    note[name] = value
                row = rows[(original["Word"], original["Sentence"])]
                note["Word Meaning (VI)"] = row["Word Meaning (VI)"]
                note["Sentence Meaning (VI)"] = row["Sentence Meaning (VI)"]
                stable_key = hashlib.sha256((FORMAT_VERSION + ":" + original.guid).encode()).hexdigest()[:24]
                note["Study Key"] = stable_key
                note.guid = stable_key
                note.tags = list(original.tags) + ["kaishi_vi_ja_typing"]
                collection.add_note(note, deck_id)
                card = note.cards()[0]
                card.due = position
                collection.update_card(card)
            new_notes = [collection.get_note(nid) for nid in collection.find_notes(f'note:"{MODEL_NAME}"')]
            if len(new_notes) != 1500 or source_guids & {note.guid for note in new_notes}:
                raise ValueError("The new deck must contain exactly 1,500 independently identified notes")
            # Legacy APKG export may include the whole temporary collection.
            # Keep only the new deck before exporting; never touch a user profile.
            collection.remove_notes(ordered_ids)
            collection.models.remove(original_model["id"])
            obsolete_decks = [entry.id for entry in collection.decks.all_names_and_ids() if entry.id not in (1, deck_id)]
            if obsolete_decks:
                collection.decks.remove(obsolete_decks)
            if collection.note_count() != 1500 or collection.card_count() != 1500:
                raise ValueError("Temporary export collection contains unexpected cards")
            temporary_output = temporary / "kaishi.apkg"
            collection.export_anki_package(
                out_path=str(temporary_output),
                options=ExportAnkiPackageOptions(
                    with_scheduling=False, with_deck_configs=False, with_media=True, legacy=True,
                ),
                limit=ExportLimit(deck_id=deck_id),
            )
        finally:
            collection.close()
        if digest(source) != source_hash:
            raise ValueError("Source package changed during build")
        temporary_output.replace(output)
    return {
        "path": str(output), "bytes": output.stat().st_size,
        "sha256": digest(output), "source_sha256": source_hash,
        "notes": 1500, "cards": 1500, "deck": DECK_NAME,
        "note_type": MODEL_NAME, "independent_note_guids": True,
    }


def refresh_design(package: Path, output: Path) -> dict:
    """Refresh only the existing note type, keeping its IDs and every note intact."""
    package, output = package.resolve(), output.resolve()
    if package == output or output.exists():
        raise ValueError("Refresh into a new path, then replace the release after validation")
    source_hash = digest(package)
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="kaishi-style-", dir=output.parent) as temporary:
        temporary = Path(temporary)
        collection = Collection(str(temporary / "collection.anki2"))
        try:
            import_package(collection, package)
            model = collection.models.by_name(MODEL_NAME)
            if model is None or collection.note_count() != 1500 or collection.card_count() != 1500:
                raise ValueError("Expected the existing 1,500-card typing package")
            notes_before = collection.db.all("select id,guid,mid,flds,tags from notes order by id")
            model_id = model["id"]
            templates = ROOT / "templates" / "vi-ja-typing"
            model["tmpls"][0]["qfmt"] = (templates / "front.html").read_text(encoding="utf-8")
            model["tmpls"][0]["afmt"] = (templates / "back.html").read_text(encoding="utf-8")
            model["css"] = (templates / "style.css").read_text(encoding="utf-8")
            model["mod"] = max(int(time.time()), model["mod"] + 1)
            collection.models.update(model)
            assert collection.models.by_name(MODEL_NAME)["id"] == model_id
            assert notes_before == collection.db.all("select id,guid,mid,flds,tags from notes order by id")
            limit = ExportLimit()
            limit.whole_collection.SetInParent()
            temporary_output = temporary / "refreshed.apkg"
            collection.export_anki_package(
                out_path=str(temporary_output),
                options=ExportAnkiPackageOptions(
                    with_scheduling=False, with_deck_configs=False, with_media=True, legacy=True,
                ),
                limit=limit,
            )
        finally:
            collection.close()
        assert digest(package) == source_hash
        temporary_output.replace(output)
    return {"path": str(output), "bytes": output.stat().st_size, "sha256": digest(output),
            "notes": 1500, "cards": 1500, "preserved_note_type_id": model_id,
            "note_ids_and_fields_unchanged": True}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path)
    parser.add_argument("--translations", type=Path)
    parser.add_argument("--refresh-design", type=Path, help="Update templates in an existing typing APKG")
    parser.add_argument("--output", type=Path, default=ROOT / "kaishi.apkg")
    args = parser.parse_args()
    if args.refresh_design:
        result = refresh_design(args.refresh_design, args.output)
    elif args.source and args.translations:
        result = build(args.source, args.translations, args.output)
    else:
        parser.error("Provide --source and --translations, or --refresh-design")
    print(json.dumps(result, ensure_ascii=False, indent=2))
