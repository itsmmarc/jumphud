# Comments

Most lines need none. Only comment to:

- point to a related file (what loads it, logs to it or builds it)
- label something unintuitive (cryptic name, magic number, what a colour is for)
- warn of a TF2 quirk that breaks something if the value is changed

Never write what the line already says, RGB values, the same note on every block, history, dates, test results, design reasoning, or anything that changes each build (commit hashes).

Length: one line, three at most. File headers 2-5 lines: what it is, what loads or builds it, traps; scripts add usage. Generated VMTs: only `// made by tools/<script>.py`. Longer explanations go in `tools/*.md`.

Keep speedo pseudocode, commented-out code, `// disabled` labels, and markers scripts search for (`// >>>`, `// <<<`, `// HUD Settings menu (tools/menu_kit.py, B_*)`).

Many files are generated: change their comments in the `tools/` script too, or a rebuild reverts them.
