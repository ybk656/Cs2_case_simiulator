# Legends Case Simulator (Realistic Version)

A simple **Python** terminal application that simulates case openings and tracks your running `Profit`. Rarity outcomes are determined by generating a random integer between `1` and `10000`, and dropped skins are printed with **ANSI** terminal colors.

## Features

- **Single & Batch Opening:** Open `1` case or `20` cases at a time.
- **Realistic Rarity Odds:** Percentage-based drop rates for `Mil-Spec`, `Restricted`, `Classified`, `Covert`, and `Special Item` tiers.
- **Profit & Balance Tracking:** Deducts the case cost (`$23`) on each opening, adds the dropped skin's value (`skinvalues`), and displays the updated `Profit`.
- **Colored Terminal Output:** Distinct ANSI colors for each rarity tier (blue, purple, pink, red, and gold).

## Requirements

- **Python 3.x** (uses only standard library modules: `random` and `sys`)
- A **`skins.py`** file located in the same directory

### Expected `skins.py` Structure

Make sure `skins.py` defines the following variables:

- `skinvalues`: `dict` mapping skin names (`str`) to values (`int` or `float`)
- `commonskins`: `list` of `Mil-Spec` skin names
- `rareskins`: `list` of `Restricted` skin names
- `epicskins`: `list` of `Classified` skin names
- `legendaryskins`: `list` of `Covert` skin names
- `mythicskins`: `list` of `Special Item` skin names

## Installation & Usage

1. Place your main script (for example, `main.py`) and `skins.py` in the same folder.
2. Open a terminal in that directory and run:

```bash
python main.py
