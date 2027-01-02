# Brigby's Character Directory & Portrait Pipeline

This directory contains Brigby's D&D 3.5 character sheet (`character_sheet.md`), LaTeX character sheet (`brigby.tex`), reference portraits (`brigby_portrait_3.jpg`, `brigby_torso_diy_tattoos_v3.jpg`), source child drawings (`henry_drawings.jpg`), and the Git-friendly programmatic pipeline configuration (`generate_brigby.py`).

## Files in this Repository
- `character_sheet.md`: Brigby's complete character sheet (Barbarian 1 / Sorcerer 1).
- `brigby.tex` / `brigby.pdf`: LaTeX-formatted character sheet source and output.
- `brigby_portrait_3.jpg`: Brigby's standard reference portrait.
- `brigby_torso_diy_tattoos_v3.jpg`: Extreme close-up landscape portrait featuring Brigby's torso with randomized, DIY stick-and-poke tattoos based on Henry's drawings.
- `henry_drawings.jpg`: Source pencil drawings by Henry (cloak, wire, armor, dartboard).
- `generate_brigby.py`: Python pipeline script defining Brigby's character configurations, prompt parameters, and generation specs.
- `Makefile`: Build automation for compiling the LaTeX character sheet.

## Usage
Run the generation pipeline script:
```bash
python3 generate_brigby.py --style "dark-fantasy-oil" --output brigby_portrait_rendered.png
```
