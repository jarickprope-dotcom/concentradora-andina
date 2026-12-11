# AutoLISP scripts

Load with `APPLOAD` (or drag the file onto the drawing), then type the command name.
Each script runs inside a single undo group (one `Ctrl+Z` reverts it) and skips objects that already exist.

| File | Command | What it does |
|---|---|---|
| `GRUPO4_CCM.lsp` | `GRUPO4` | Inserts the 480 V MCC: 15 breakers, 14 motors with attributes, cables and labels |
| `GRUPO5_TEXTOS.lsp` | `GRUPO5` | Adds bus labels and the load table (19 loads) |
| `ESTETICA.lsp` | `ESTETICA` | Moves MV motor labels and the stand-by note to avoid overlaps |
| `RELES.lsp` | `RELES` | Fits ANSI function text (50/51, 50N/51N, 87T, 27/59) inside relay circles |
| `CIERRE.lsp` | `CIERRE` | Snaps Q3/MT-02 to exact coordinates and updates the title block |
