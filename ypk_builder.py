"""Build and validate MDPro4 custom-card YPK packages."""
from __future__ import annotations
import argparse, shutil, sqlite3, sys, zipfile
from pathlib import Path

IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png"}

def files_below(folder: Path, suffixes: set[str] | None = None) -> list[Path]:
    if not folder.is_dir(): return []
    files = [p for p in folder.rglob("*") if p.is_file()]
    return sorted([p for p in files if suffixes is None or p.suffix.lower() in suffixes], key=lambda p: p.as_posix().lower())

def validate_project(db: Path, scripts: Path, art: Path, deck: Path) -> set[int]:
    with sqlite3.connect(db) as con:
        tables = {r[0] for r in con.execute("select name from sqlite_master where type='table'")}
        if not {"datas", "texts"} <= tables: raise ValueError(f"{db}: expected datas and texts tables")
        data_ids = {r[0] for r in con.execute("select id from datas")}
        text_ids = {r[0] for r in con.execute("select id from texts")}
        if data_ids != text_ids: raise ValueError(f"{db}: datas/texts ID mismatch")
        non_custom = [(r[0], r[1]) for r in con.execute("select id, ot from datas") if r[1] != 4]
        if non_custom: print(f"warning: non-custom ot values in {db}: {non_custom}", file=sys.stderr)
    script_ids = {int(p.stem[1:]) for p in files_below(scripts, {".lua"}) if p.stem.startswith("c") and p.stem[1:].isdigit()}
    missing = sorted(data_ids - script_ids)
    if missing: print(f"warning: cards without matching Lua scripts (usually vanilla/token cards): {missing}", file=sys.stderr)
    extra = sorted(script_ids - data_ids)
    if extra: print(f"warning: scripts without database rows: {extra}", file=sys.stderr)
    art_ids = {int(p.stem) for p in files_below(art, IMAGE_SUFFIXES) if p.stem.isdigit()}
    missing_art = sorted(data_ids - art_ids)
    if missing_art: print(f"warning: cards without matching artwork: {missing_art}", file=sys.stderr)
    print(f"validated {db.name}: {len(data_ids)} cards, {len(script_ids)} scripts, {len(art_ids)} artwork files, {len(files_below(deck))} decks")
    return data_ids

def add_file(archive: zipfile.ZipFile, source: Path, name: str, names: set[str]) -> None:
    name = name.replace("\\", "/")
    if name.lower() in {n.lower() for n in names}: raise ValueError(f"duplicate archive entry: {name}")
    archive.write(source, name); names.add(name)

def build_project(*, db: Path, scripts: Path, art: Path, deck: Path, strings: Path, output: Path,
                  mode: str = "mdpro4", closeup: Path | None = None, template: Path | None = None) -> None:
    validate_project(db, scripts, art, deck)
    if mode == "legacy" and (template is None or not template.exists()): raise FileNotFoundError(f"legacy template not found: {template}")
    temporary = output.with_name(output.name + ".tmp")
    if temporary.exists(): temporary.unlink()
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(temporary, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        names: set[str] = set()
        if mode == "legacy":
            with zipfile.ZipFile(template) as source:
                for item in source.infolist():
                    lower = item.filename.lower()
                    if lower.startswith(("script/", "pics/", "pack/")) or lower in {"custom.cdb", "test-strings.conf"}: continue
                    archive.writestr(item, source.read(item.filename)); names.add(item.filename)
            db_name, art_root, strings_name = "custom.cdb", "pics", "test-strings.conf"
        else: db_name, art_root, strings_name = db.name, "art", "strings.conf"
        add_file(archive, db, db_name, names)
        if strings.exists(): add_file(archive, strings, strings_name, names)
        for path in files_below(scripts, {".lua"}): add_file(archive, path, f"script/{path.relative_to(scripts).as_posix()}", names)
        for path in files_below(art, IMAGE_SUFFIXES): add_file(archive, path, f"{art_root}/{path.relative_to(art).as_posix()}", names)
        if closeup:
            for path in files_below(closeup, IMAGE_SUFFIXES): add_file(archive, path, f"pics/{path.relative_to(closeup).as_posix()}", names)
        for path in files_below(deck, None if mode == "legacy" else {".ydk"}): add_file(archive, path, f"pack/{path.name}", names)
    if output.exists(): shutil.copy2(output, output.with_suffix(output.suffix + ".bak"))
    temporary.replace(output)
    print(f"built {output} ({len(names)} entries, mode={mode})")

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("db", "scripts", "art", "deck", "strings", "output"): parser.add_argument(f"--{name}", type=Path, required=True)
    parser.add_argument("--mode", choices=("mdpro4", "legacy"), default="mdpro4")
    parser.add_argument("--closeup", type=Path); parser.add_argument("--template", type=Path); parser.add_argument("--validate-only", action="store_true")
    args = parser.parse_args()
    try:
        if args.validate_only: validate_project(args.db, args.scripts, args.art, args.deck)
        else:
            build_project(db=args.db, scripts=args.scripts, art=args.art, deck=args.deck,
                          strings=args.strings, output=args.output, mode=args.mode,
                          closeup=args.closeup, template=args.template)
        return 0
    except (OSError, sqlite3.Error, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr); return 1

if __name__ == "__main__": raise SystemExit(main())
