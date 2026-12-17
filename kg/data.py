"""Static Gen 9 (18-type) Pokédex, Move, and Type-Chart data.

This acts like the "Bulbapedia" facts a human looks up.
Later, we can swap or extend this loader to ingest all 1,000+ Pokémon
directly from `poke-env`'s `GenData`.
"""

from __future__ import annotations

TYPES: list[str] = [
    "normal",
    "fire",
    "water",
    "electric",
    "grass",
    "ice",
    "fighting",
    "poison",
    "ground",
    "flying",
    "psychic",
    "bug",
    "rock",
    "ghost",
    "dragon",
    "dark",
    "steel",
    "fairy",
]

# Non-neutral matchups only: TYPE_CHART[attack_type][defense_type] = multiplier.
# Any (attack_type, defense_type) pair not listed defaults to 1.0.
TYPE_CHART: dict[str, dict[str, float]] = {
    "normal": {"rock": 0.5, "ghost": 0.0, "steel": 0.5},
    "fire": {
        "fire": 0.5, "water": 0.5, "grass": 2.0, "ice": 2.0,
        "bug": 2.0, "rock": 0.5, "dragon": 0.5, "steel": 2.0,
    },
    "water": {
        "fire": 2.0, "water": 0.5, "grass": 0.5, "ground": 2.0,
        "rock": 2.0, "dragon": 0.5,
    },
    "electric": {
        "water": 2.0, "electric": 0.5, "grass": 0.5, "ground": 0.0,
        "flying": 2.0, "dragon": 0.5,
    },
    "grass": {
        "fire": 0.5, "water": 2.0, "grass": 0.5, "poison": 0.5,
        "ground": 2.0, "flying": 0.5, "bug": 0.5, "rock": 2.0,
        "dragon": 0.5, "steel": 0.5,
    },
    "ice": {
        "fire": 0.5, "water": 0.5, "grass": 2.0, "ice": 0.5,
        "ground": 2.0, "flying": 2.0, "dragon": 2.0, "steel": 0.5,
    },
    "fighting": {
        "normal": 2.0, "ice": 2.0, "poison": 0.5, "flying": 0.5,
        "psychic": 0.5, "bug": 0.5, "rock": 2.0, "ghost": 0.0,
        "dark": 2.0, "steel": 2.0, "fairy": 0.5,
    },
    "poison": {
        "grass": 2.0, "poison": 0.5, "ground": 0.5, "rock": 0.5,
        "ghost": 0.5, "steel": 0.0, "fairy": 2.0,
    },
    "ground": {
        "fire": 2.0, "electric": 2.0, "grass": 0.5, "poison": 2.0,
        "flying": 0.0, "bug": 0.5, "rock": 2.0, "steel": 2.0,
    },
    "flying": {
        "electric": 0.5, "grass": 2.0, "fighting": 2.0, "bug": 2.0,
        "rock": 0.5, "steel": 0.5,
    },
    "psychic": {
        "fighting": 2.0, "poison": 2.0, "psychic": 0.5, "dark": 0.0,
        "steel": 0.5,
    },
    "bug": {
        "fire": 0.5, "grass": 2.0, "fighting": 0.5, "poison": 0.5,
        "flying": 0.5, "psychic": 2.0, "ghost": 0.5, "dark": 2.0,
        "steel": 0.5, "fairy": 0.5,
    },
    "rock": {
        "fire": 2.0, "ice": 2.0, "fighting": 0.5, "ground": 0.5,
        "flying": 2.0, "bug": 2.0, "steel": 0.5,
    },
    "ghost": {"normal": 0.0, "psychic": 2.0, "ghost": 2.0, "dark": 0.5},
    "dragon": {"dragon": 2.0, "steel": 0.5, "fairy": 0.0},
    "dark": {
        "fighting": 0.5, "psychic": 2.0, "ghost": 2.0, "dark": 0.5,
        "fairy": 0.5,
    },
    "steel": {
        "fire": 0.5, "water": 0.5, "electric": 0.5, "ice": 2.0,
        "rock": 2.0, "steel": 0.5, "fairy": 2.0,
    },
    "fairy": {
        "fire": 0.5, "fighting": 2.0, "poison": 0.5, "dragon": 2.0,
        "dark": 2.0, "steel": 0.5,
    },
}

# Starter competitive roster covering single-type, dual-type, 4x weaknesses, and immunities.
POKEMON: dict[str, dict] = {
    "charizard": {
        "types": ["fire", "flying"],
        "base_stats": {"hp": 78, "atk": 84, "def": 78, "spa": 109, "spd": 85, "spe": 100},
    },
    "blastoise": {
        "types": ["water"],
        "base_stats": {"hp": 79, "atk": 83, "def": 100, "spa": 85, "spd": 105, "spe": 78},
    },
    "venusaur": {
        "types": ["grass", "poison"],
        "base_stats": {"hp": 80, "atk": 82, "def": 83, "spa": 100, "spd": 100, "spe": 80},
    },
    "gengar": {
        "types": ["ghost", "poison"],
        "base_stats": {"hp": 60, "atk": 65, "def": 60, "spa": 130, "spd": 75, "spe": 110},
    },
    "dragonite": {
        "types": ["dragon", "flying"],
        "base_stats": {"hp": 91, "atk": 134, "def": 95, "spa": 100, "spd": 100, "spe": 80},
    },
    "gyarados": {
        "types": ["water", "flying"],
        "base_stats": {"hp": 95, "atk": 125, "def": 79, "spa": 60, "spd": 100, "spe": 81},
    },
    "tyranitar": {
        "types": ["rock", "dark"],
        "base_stats": {"hp": 100, "atk": 134, "def": 110, "spa": 95, "spd": 100, "spe": 61},
    },
    "scizor": {
        "types": ["bug", "steel"],
        "base_stats": {"hp": 70, "atk": 130, "def": 100, "spa": 55, "spd": 80, "spe": 65},
    },
    "ferrothorn": {
        "types": ["grass", "steel"],
        "base_stats": {"hp": 74, "atk": 94, "def": 131, "spa": 54, "spd": 116, "spe": 20},
    },
    "garchomp": {
        "types": ["dragon", "ground"],
        "base_stats": {"hp": 108, "atk": 130, "def": 95, "spa": 80, "spd": 85, "spe": 102},
    },
    "gardevoir": {
        "types": ["psychic", "fairy"],
        "base_stats": {"hp": 68, "atk": 65, "def": 65, "spa": 125, "spd": 115, "spe": 80},
    },
    "kingambit": {
        "types": ["dark", "steel"],
        "base_stats": {"hp": 100, "atk": 135, "def": 120, "spa": 60, "spd": 85, "spe": 50},
    },
}

MOVES: dict[str, dict] = {
    "flamethrower": {"type": "fire", "power": 90, "accuracy": 1.0, "category": "special"},
    "earthquake": {"type": "ground", "power": 100, "accuracy": 1.0, "category": "physical"},
    "stone_edge": {"type": "rock", "power": 100, "accuracy": 0.8, "category": "physical"},
    "ice_beam": {"type": "ice", "power": 90, "accuracy": 1.0, "category": "special"},
    "thunderbolt": {"type": "electric", "power": 90, "accuracy": 1.0, "category": "special"},
    "surf": {"type": "water", "power": 90, "accuracy": 1.0, "category": "special"},
    "close_combat": {"type": "fighting", "power": 120, "accuracy": 1.0, "category": "physical"},
    "shadow_ball": {"type": "ghost", "power": 80, "accuracy": 1.0, "category": "special"},
    "sludge_bomb": {"type": "poison", "power": 90, "accuracy": 1.0, "category": "special"},
    "moonblast": {"type": "fairy", "power": 95, "accuracy": 1.0, "category": "special"},
    "draco_meteor": {"type": "dragon", "power": 130, "accuracy": 0.9, "category": "special"},
    "bullet_punch": {"type": "steel", "power": 40, "accuracy": 1.0, "category": "physical"},
    "crunch": {"type": "dark", "power": 80, "accuracy": 1.0, "category": "physical"},
    "energy_ball": {"type": "grass", "power": 90, "accuracy": 1.0, "category": "special"},
    "swords_dance": {"type": "normal", "power": 0, "accuracy": 1.0, "category": "status"},
    "recover": {"type": "normal", "power": 0, "accuracy": 1.0, "category": "status"},
    "thunder_wave": {"type": "electric", "power": 0, "accuracy": 0.9, "category": "status"},
}
