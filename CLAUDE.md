# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

GUI subnet calculator for network engineers. Python 3 + tkinter, runs on Linux/X11. Color-coded output. No third-party dependencies — uses the stdlib `ipaddress` module for all IP/mask logic.

## Commands

Run the app:

    python3 subnet_calc.py

Run tests (once `tests/` exists):

    python3 -m unittest discover tests

## Architecture

- `subnet_calc.py` — executable entry point; thin wrapper that launches the GUI.
- `subnet_calc/calculator.py` — pure subnet math, no GUI imports. Easy to unit-test.
- `subnet_calc/gui.py` — tkinter `App` class, owns all widgets and styling.
- `tests/` — unittest tests for the calculator module.

GUI never imports calculation logic from anywhere except `calculator.py`. Calculator never imports tkinter.

## Development workflow

Work proceeds in small sessions tracked in `docs/roadmap.md`. Check the roadmap at the start of each session to see what's next, and update its checkboxes as items complete.
