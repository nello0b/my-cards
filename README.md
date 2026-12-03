# OmegaCustom (MDPro4 / MDPro3)

This repository contains the OmegaCustom cards, Lua scripts, artwork, decks, and generated `.ypk` expansions.

## Download

OmegaCustom package URL:

```text
https://github.com/nello0b/my-cards/raw/refs/heads/main/OmegaCustom.ypk
```

## MDPro4 installation

Download `OmegaCustom.ypk` and import it through MDPro4's custom expansion workflow, or use DataEditorX Project Manager with this repository as the Custom Project Directory. The project manager installs the database under `Expansions/`, scripts under `Expansions/script/`, artwork under `Picture/Art2/`, and decks under `Deck/`.

Use the MDPro4 `ocgcore` duel engine for testing. In the deck editor, clear filters that hide custom/illegal cards; these cards use `ot = 4` and are not legal in ordinary ranked pools.

## Build

The default builder produces the MDPro4 layout:

```powershell
python .\create_ypk.py
python .\Drudomancer\create_ypk.py
```

The builder validates the SQLite `datas`/`texts` tables, matching card IDs and Lua scripts, artwork names, and custom `ot` values. Existing output is copied to `.ypk.bak` before replacement.

For the old MDPro3 template layout, call `ypk_builder.py` with `--mode legacy` and `--template .\Empty Model.ypk`. This preserves the source cards/scripts/artwork but places artwork in legacy `pics/`.

Validate without rebuilding:

```powershell
python .\ypk_builder.py --db .\Custom-Cards.cdb --scripts .\script --art .\art --deck .\deck --strings .\test-strings.conf --output .\OmegaCustom.ypk --validate-only
```

## Troubleshooting

- If the database is present but cards are missing, clear deck-editor pool filters and confirm MDPro4 is using `ocgcore`.
- Confirm the installed expansion contains a root `.cdb` file and `script/c<ID>.lua`; the Lua filename must match the database ID.
- Artwork is optional for card visibility. MDPro4 packages full-card artwork as `art/` (installed to `Picture/Art2`); `pics/` is reserved for closeups.
- `test-strings.conf` is packaged as `strings.conf` for MDPro4. Add archetype definitions there when needed.
- A valid ZIP/database is not a live-client test. After each MDPro4 update, install the package, restart the client, find one card, add it to a local deck, and run a local `ocgcore` duel.

## MDPro3

The original `Empty Model.ypk` and source files remain available for legacy packaging. MDPro3 compatibility is supported through the explicit `legacy` mode; MDPro4 packaging is the default.
