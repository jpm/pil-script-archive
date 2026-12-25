# PIL Script Archive

This is a collection of other people's work: scripts that users of [PIRCH](https://en.wikipedia.org/wiki/PIRCH), a Windows IRC client, wrote and shared in the nineties and early 2000s: games, away systems, channel tools, color text and more. They're written in PIL, the PIRCH Interpreted Language. These are copies of what's still on the [Wayback Machine](https://web.archive.org) and [DiscMaster](https://discmaster.textfiles.com), gathered in one place. Most come from Spanner's PIL archive at pirch.simplenet.com.

- [All the scripts, by name](INDEX.md)
- [By author](AUTHORS.md)

There are 684 `.pil` scripts, plus alias files (`.paf`) with scripts in them and a few tutorials (`.txt`).

## What's here

- `scripts/` has each file exactly as it was found, in a folder named after the zip it came in. Identical copies are kept once. When two different files had the same name, one has part of its hash added, as in `hangman~83f683.pil`.
- `manifest.json` gives each file's SHA-256, size, original names and every place it was found.
- `authors.json` says who is credited in each file. `build_index.py` makes the two lists from it.

Addresses, links and passwords in the files are as old as the scripts, and unlikely to work. The text is in Windows-1252, so some characters look wrong on GitHub.

## Running them

[`pil`](https://github.com/jpm/pil) is an open source interpreter for the language, tested against this archive. 668 of the 684 scripts run; the other 16 are damaged or incomplete files. [Polarity](https://polaritychat.app), an IRC client for the Mac, runs them too.

## Whose are they?

The scripts belong to the people who wrote them. They're kept here to preserve them, and this repository gives no license to them.

If you wrote one and want the credit corrected, or the script removed, [open an issue](https://github.com/jpm/pil-script-archive/issues).
