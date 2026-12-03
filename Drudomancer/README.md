# Drudomancer Custom Cards (MDPro4 / MDPro3)

This folder contains the Drudomancer custom card expansion. The default builder targets MDPro4 and preserves the database, scripts, artwork, and decks.

## Download

Drudomancer package URL:

```text
https://github.com/nello0b/my-cards/raw/refs/heads/main/Drudomancer/Drudomancer.ypk
```

## Install

Download `Drudomancer.ypk`, import it as a custom MDPro4 expansion, or install this folder with DataEditorX Project Manager. Restart MDPro4, use `ocgcore`, clear custom/illegal pool filters, and search for a Drudomancer card.

## Build

From the repository root:

```powershell
python .\Drudomancer\create_ypk.py
```

This validates and rebuilds `Drudomancer/Drudomancer.ypk` using the card database, Lua scripts, artwork, and `test-strings.conf`. MDPro4 receives root database/config files, `script/`, `art/`, and `pack/` entries. Existing output is backed up as `.ypk.bak`.

The package is structurally validated, but card visibility still requires a live MDPro4 restart and deck-editor test.
