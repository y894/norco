# NORCO — A Terminal RPG Adventure

NORCO is a text-first, terminal-based RPG. Explore neon-lit cities and desolate wastes, scrap together weapons and armor, barter in lively markets, and take on quests while your character grows stronger. No mouse, no clutter — just you, your terminal, and your choices.

Version: 0.9.0

---

## Highlights

- Dynamic, turn-based combat with crits, ammo, and special attacks
- Procedural environments per location with varying danger levels
- Crafting system with level-gated recipes
- Local market with rotating stock (weapons, resources, consumables)
- Quest system with objectives and reward claims
- Character progression: levels, attributes, skills, and achievements
- Save/Load support to JSON files in a `saves/` directory

---

## Getting Started

You can run NORCO either from Python source or using the included Windows executable.

### Option 1: Run from source (Python 3.8+)

1. Open a terminal in the project directory.
2. Run:
   
   ```bash
   python norco.py
   ```

That’s it. The game only uses Python’s standard library and prints ANSI colors; no pip install needed.

### Option 2: Use the prebuilt Windows executable

- Launch `dist/norco.exe` directly.

If you see garbled color codes, use Windows Terminal or a modern PowerShell. ANSI colors are supported natively on current Windows 10/11 terminals.

## Controls and Commands

You can always type `help` to see context-aware commands based on your current state.

### Main Menu
- `new <name>` — Start a new game
- `load <save>` — Load a save by name (without `.json`)
- `quit` — Exit

### Exploration
- `explore` — Explore current area (may find items, weapons, or trigger combat)
- `travel <id>` — Move to another location (see `locations`)
- `locations` — Show travel destinations
- `status` — Player status summary
- `stats` — Detailed stats (attributes, skills, combat record)
- `inv` — Inventory
- `weapons` — List weapons with IDs and details
- `armor` — List armor with IDs and details
- `equip <weapon|armor> <id|number>` — Equip by short ID prefix or list number
- `use <item>` — Use a consumable (e.g., `health`, `mana`, `ammo`, `stim`)
- `env` — Current environment description
- `craft` — Enter crafting mode
- `market` — Enter market mode
- `quest` — Quest management
- `save [name]` — Save the game (optional custom name)
- `combat` — Force-start a combat (debug/testing)

### Combat
- `attack` — Attack with your equipped weapon (consumes ammo if applicable)
- `special` — Stronger attack consuming mana
- `reload` — Reload your equipped weapon
- `flee` — Attempt to leave combat
- `status` — Show current combat status

### Crafting
- `list` — Show craftable recipes
- `craft <id>` — Craft a recipe if you have the resources
- `back` — Return to exploration

### Market
- `list` — Show items for sale in the current location
- `buy <id>` — Purchase an item by its market ID
- `sell <type> <id>` — Sell a weapon by ID prefix or sell resources by name
- `back` — Leave market

### Quest
- `list` — Show active quests and progress
- `claim <id>` — Claim rewards for a completed quest (use the ID prefix shown)
- `back` — Leave quest management
