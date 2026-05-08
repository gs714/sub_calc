# Subnet Calculator — Development Roadmap

## Model selection

Pick the smallest model that can do the job — it saves tokens and runs faster. Switch with `/model haiku`, `/model sonnet`, or `/model opus`.

- **Haiku** — short, well-defined tasks: scaffolding, file edits following a known pattern, small isolated features.
- **Sonnet** — most coding work: writing logic with edge cases, designing small modules, getting validation right.
- **Opus** — only when you genuinely need it: tricky architectural calls, debugging confusing failures, or open-ended design with many trade-offs. Overkill for everything below.

## Session 1: Project bootstrap — **Haiku**
- [x] Project structure, CLAUDE.md, roadmap
- [x] Executable stub: subnet_calc.py

Pure scaffolding. Haiku is enough.

## Session 2: Core calculation engine — **Sonnet**
- [x] `subnet_calc/calculator.py`
- [x] `parse_input(ip, mask)` — accepts dotted-decimal or CIDR, returns `ipaddress.IPv4Network`
- [x] `calc_info(network)` — returns dict: `network_addr`, `broadcast`, `first_host`, `last_host`, `prefix_len`, `netmask`
- [x] Unit tests in `tests/test_calculator.py` using `unittest`

Input parsing has edge cases (`/24` vs `24` vs `255.255.255.0`, invalid input, /31 and /32 host counts). Sonnet handles these cleanly.

## Session 3: Basic tkinter window + input form — **Sonnet**
- `subnet_calc/gui.py` — `App` class (`tk.Tk` subclass)
- Two labeled entry fields: IP Address, Netmask
- Calculate button + Clear button
- Wires up to `calculator.py`; shows raw text output in a Label

Initial GUI architecture (widget layout, state management) is worth getting right once. Future GUI sessions can use Haiku.

## Session 4: Color-coded results panel — **Sonnet**
- Replace raw label with a styled results frame
- Each result row gets its own color (define palette at top of `gui.py`)
- Show inline validation errors in red

Color palette is a design decision; Sonnet picks readable, accessible combinations. Drop to Haiku if the palette is already chosen and you only need the wiring.

## Session 5: UX polish — **Haiku**
- Enter key triggers calculation
- Copy-to-clipboard button on results
- Window icon, title, min-size constraints
- Keyboard shortcut: Ctrl+Q to quit

Each item is small, isolated, and follows a documented tkinter pattern. Haiku is ideal.

## Session 6: Packaging & install — **Sonnet**
- `pyproject.toml`
- `console_scripts` entry point so `subnet_calc` works system-wide
- Simple install instructions in `README.md`

Packaging metadata is finicky and easy to get subtly wrong. Sonnet for the first pass; Haiku is fine for tweaks afterward.
