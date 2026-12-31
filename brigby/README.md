# Brigby's Character Directory & Portrait Pipeline

This directory contains Brigby's D&D 3.5 character sheet (`character_sheet.md`), LaTeX character sheet (`brigby.tex`), reference portrait (`brigby_portrait_3.jpg`), and a Git-friendly programmatic pipeline configuration (`generate_brigby.py`).

## Files in this Repository
- `character_sheet.md`: Brigby's complete character sheet (Barbarian 1 / Sorcerer 1).
- `brigby.tex` / `brigby.pdf`: LaTeX-formatted character sheet source and output.
- `brigby_portrait_3.jpg`: Brigby's reference portrait (Human barbarian/sorcerer with a crooked wizard hat, scars, and Deneir tattoo).
- `generate_brigby.py`: Python pipeline script defining Brigby's character configuration, prompt parameters, and generation specs.
- `Makefile`: Build automation for compiling the LaTeX character sheet.

## Usage
Run the generation pipeline script:
```bash
python3 generate_brigby.py --style "dark-fantasy-oil" --output brigby_portrait_rendered.png
```
