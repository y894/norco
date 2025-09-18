#!/usr/bin/env python3
from datetime import datetime
from typing import Dict, List, Any, Optional, Tuple, Callable
from enum import Enum
from dataclasses import dataclass, asdict
import random
import time
import json
import os
DEBUG = False
VERSION = "0.9.0"
BUILD = "2025-09-09"
CHEAT = False
def dbg(msg):
    if DEBUG:
        print(f"[DEBUG] {msg}")
timers = {}
def start(name):
    timers[name] = time.time()
def end(name):
    if name in timers:
        elapsed = time.time() - timers[name]
        dbg(f"Timer {name}: {elapsed:.3f}s")
        del timers[name]
def logmkt(item, price, action):
    if price < 0:
        print(f"WARNING: Negative price! {item}: {price} ({action})")
def fixprice(price):
    return max(1, price)
class Rare(Enum):
    COMMON = 1
    UNCOMMON = 2
    RARE = 3
    EPIC = 4
    LEGEND = 5
    MYTHIC = 6
    DIVINE = 7
class Wtype(Enum):
    BLADE = 1
    PROJ = 2
    ENERGY = 3
    PSYCHIC = 4
    ELEM = 5
    EXPLO = 6
    STEALTH = 7
    TECH = 8
class Etype(Enum):
    PHYS = 1
    FIRE = 2
    ICE = 3
    LIGHT = 4
    POISON = 5
    PSI = 6
    DARK = 7
    HOLY = 8
    ARCANE = 9
    NATURE = 10
class Terrain(Enum):
    URBAN = 1
    WILD = 2
    INDUST = 3
    UNDER = 4
    AIR = 5
    WATER = 6
    DESERT = 7
    ARCTIC = 8
    VOLCAN = 9
    SPACE = 10
class Weather(Enum):
    CLEAR = 1
    RAIN = 2
    STORM = 3
    FOG = 4
    SNOW = 5
    SAND = 6
    ACID = 7
    RAD = 8
    GRAV = 9
    QUANT = 10
class Faction(Enum):
    NEUTRAL = 1
    ORDER = 2
    CHAOS = 3
    SHADOW = 4
    LIGHT = 5
    TECHNO = 6
    PRIM = 7
    ANOM = 8
class Gstate(Enum):
    MENU = 1
    EXPLORE = 2
    COMBAT = 3
    INV = 4
    CRAFT = 5
    MARKET = 6
    QUEST = 7
    CHAR = 8
    SET = 9
    DIALOGUE = 10
class Qtype(Enum):
    KILL = 1
    COLLECT = 2
    EXPLORE = 3
    INVEST = 4
class Ccat(Enum):
    WEAPONS = 1
    ARMOR = 2
    CONSUME = 3
    MODS = 4
class Mtype(Enum):
    BLACK = 1
    LEGAL = 2
class Color:
    RESET = '\033[0m'
    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAG = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'
    BBLACK = '\033[90m'
    BRED = '\033[91m'
    BGREEN = '\033[92m'
    BYELLOW = '\033[93m'
    BBLUE = '\033[94m'
    BMAG = '\033[95m'
    BCYAN = '\033[96m'
    BWHITE = '\033[97m'
    BGBLACK = '\033[40m'
    BGRED = '\033[41m'
    BGGREEN = '\033[42m'
    BGYELLOW = '\033[43m'
    BGBLUE = '\033[44m'
    BGMAG = '\033[45m'
    BGCYAN = '\033[46m'
    BGWHITE = '\033[47m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    ITALIC = '\033[3m'
    UNDER = '\033[4m'
    BLINK = '\033[5m'
    REV = '\033[7m'
    STRIKE = '\033[9m'
class Scheme:
    def __init__(self, name: str, prim: str, sec: str, acc: str, bg: str, hi: str):
        self.name = name
        self.prim = prim
        self.sec = sec
        self.acc = acc
        self.bg = bg
        self.hi = hi
def genid(length: int = 8) -> str:
    return ''.join(random.choices('abcdefghijklmnopqrstuvwxyz0123456789', k=length))
def fmttime(seconds: float) -> str:
    hours = int(seconds // 3600)
    mins = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    if hours > 0:
        return f"{hours}h {mins}m {secs}s"
    elif mins > 0:
        return f"{mins}m {secs}s"
    else:
        return f"{secs}s"
def calcdmg(base: int, alevel: int, dlevel: int, 
           wbonus: float = 1.0, cchance: float = 0.05,
           ebonus: float = 1.0) -> Tuple[int, bool]:
    lmod = 1.0 + (alevel - dlevel) * 0.05
    lmod = max(0.5, min(2.0, lmod))
    crit = random.random() < cchance
    cmult = 2.0 if crit else 1.0
    damage = base * wbonus * lmod * cmult * ebonus
    return int(damage), crit
def wchoice(choices: Dict[Any, float]) -> Any:
    total = sum(choices.values())
    r = random.uniform(0, total)
    upto = 0
    for choice, weight in choices.items():
        if upto + weight >= r:
            return choice
        upto += weight
    return list(choices.keys())[-1]
def clamp(val: float, minv: float, maxv: float) -> float:
    return max(minv, min(maxv, val))
def interp(c1: str, c2: str, factor: float) -> str:
    colors = [c1, c2]
    return colors[int(factor > 0.5)]
def timefunc(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        dbg(f"{func.__name__} took {end - start:.3f}s")
        return result
    return wrapper
@dataclass
class Wstats:
    dmg: int = 10
    acc: float = 0.8
    crit: float = 0.05
    rate: float = 1.0
    range: int = 1
    dur: int = 100
    maxdur: int = 100
    weight: float = 1.0
    stab: float = 1.0
    recoil: float = 0.1
    ammo: int = 30
    curammo: int = 30
    reload: float = 2.0
@dataclass  
class Astats:
    defense: int = 5
    dur: int = 100
    maxdur: int = 100
    weight: float = 2.0
    mobpen: float = 0.1
    eres: Dict[Etype, float] = None
    def __post_init__(self):
        if self.eres is None:
            self.eres = {}
@dataclass
class Wbehav:
    aggro: float = 0.5
    intel: float = 0.5
    loyal: float = 0.8
    dmgbon: float = 1.0
    accbon: float = 1.0
@dataclass
class Qobj:
    type: Qtype
    target: str
    count: int
    done: int = 0
    desc: str = ""
@dataclass
class Recipe:
    id: str
    name: str
    cat: Ccat
    level: int
    inputs: Dict[str, int]
    outputs: Dict[str, int]
    time: float
    tool: str = None
    desc: str = ""
@dataclass
class Mitem:
    id: str
    name: str
    type: str
    rare: Rare
    price: int
    qty: int
    seller: str
    made: float
class DialogueNode:
    def __init__(self, id: str, lines: List[str], choices: List[Dict[str, Any]] = None, next_id: Optional[str] = None):
        self.id = id
        self.lines = lines
        self.choices = choices or []
        self.next_id = next_id
class Story:
    def __init__(self):
        self.nodes: Dict[str, DialogueNode] = {}
        self.current: Optional[str] = None
        self.active: bool = False
        self._build()
    def _build(self):
        self.nodes['prologue'] = DialogueNode(
            'prologue',
            [
                "The maglev hums. Neon bleeds across the window, a smear of pink and cobalt.",
                "You thumb a chipped metro card, a habit from better days. Aya hasn't answered in three nights.",
                "A woman slides into the seat across from you. A faded jacket. A scar that doesn't try to hide.",
                "'You Aryan? Mara Voss. Aya said you'd come.'"
            ],
            choices=[
                { 'text': "'Where is she?'", 'next': 'mara_leads' },
                { 'text': "'If this is a shakedown, try someone richer.'", 'next': 'mara_pushback' }
            ]
        )
        self.nodes['mara_leads'] = DialogueNode(
            'mara_leads',
            [
                "Mara watches the tunnel light stutter over your face.",
                "'Off-grid clinic by the scrapyard. She was tracing a signal, then— nothing.'",
                "'You want to find her? Start with Jax. He owes me, and he hates that.'"
            ],
            next_id='prologue_out'
        )
        self.nodes['mara_pushback'] = DialogueNode(
            'mara_pushback',
            [
                "She cracks a smile that doesn't quite reach her eyes.",
                "'Relax. This is a favor, not a bill.'",
                "'Scrapyard clinic. Ask for Jax. And don't mention my name unless you have to.'"
            ],
            next_id='prologue_out'
        )
        self.nodes['prologue_out'] = DialogueNode(
            'prologue_out',
            [
                "The train sighs into New Eden Metro. Air tastes like rain and old plastic.",
                "Somewhere in that electric sprawl, Aya is waiting to be found."
            ],
            next_id=None
        )
    def start(self, game: 'Game'):
        self.current = 'prologue'
        self.active = True
        game.state = Gstate.DIALOGUE
        game.player.journal.append("Met Mara Voss on the maglev. Aya disappeared near the scrapyard clinic.")
    def get_current(self) -> Optional[DialogueNode]:
        if not self.active or not self.current:
            return None
        return self.nodes.get(self.current)
    def choose(self, idx: int, game: 'Game') -> str:
        node = self.get_current()
        if not node or idx < 1 or idx > len(node.choices):
            return "Invalid choice."
        choice = node.choices[idx - 1]
        next_id = choice.get('next')
        self.current = next_id
        return self.advance(game)
    def advance(self, game: 'Game') -> str:
        node = self.get_current()
        if not node:
            self.active = False
            game.state = Gstate.EXPLORE
            game.player.journal.append("Lead: Talk to Jax at the scrapyard clinic in New Eden Metro.")
            if 'find_aya' not in game.player.story_flags:
                game.player.story_flags['find_aya'] = True
            return f"{Color.BGREEN}Prologue concluded. New journal entry added. Type 'journal' to review.{Color.RESET}"
        text = "\n".join(node.lines)
        if node.choices:
            ch = []
            for i, c in enumerate(node.choices, 1):
                ch.append(f"  {i}. {c['text']}")
            choices_text = "\n".join(ch)
            return f"{text}\n\nChoices:\n{choices_text}\n\nUse 'choice <n>'"
        if node.next_id:
            self.current = node.next_id
            return self.advance(game)
        self.active = False
        game.state = Gstate.EXPLORE
        game.player.journal.append("Lead: Talk to Jax at the scrapyard clinic in New Eden Metro.")
        if 'find_aya' not in game.player.story_flags:
            game.player.story_flags['find_aya'] = True
        return f"{text}\n\n{Color.BGREEN}Prologue concluded. New journal entry added. Type 'journal' to review.{Color.RESET}"
    def continue_node(self, game: 'Game') -> str:
        node = self.get_current()
        if not node:
            return "Nothing to continue."
        if node.choices:
            return "Make a choice first. Use 'choice <n>'."
        if node.next_id:
            self.current = node.next_id
            return self.advance(game)
        self.active = False
        game.state = Gstate.EXPLORE
        return f"{Color.BGREEN}Dialogue ended.{Color.RESET}"
class Weapon:
    def __init__(self, name: str, wtype: Wtype, rare: Rare, 
                 elem: Etype = Etype.PHYS, level: int = 1,
                 stats: Wstats = None):
        self.id = genid(12)
        self.name = name
        self.type = wtype
        self.rare = rare
        self.elem = elem
        self.level = level
        self.stats = stats or Wstats()
        self.behav = Wbehav()
        self.owner = None
        self.equip = False
        self.mods = {}
        self.ups = []
        self.hist = []
        self.made = time.time()
        self.kills = 0
        self.battles = 0
        self.initstats()
    def initstats(self):
        rmults = {
            Rare.COMMON: 1.0,
            Rare.UNCOMMON: 1.2,
            Rare.RARE: 1.5,
            Rare.EPIC: 2.0,
            Rare.LEGEND: 3.0,
            Rare.MYTHIC: 5.0,
            Rare.DIVINE: 8.0
        }
        mult = rmults[self.rare] * (1 + (self.level - 1) * 0.1)
        self.stats.dmg = int(10 * mult)
        self.stats.acc = clamp(0.7 + (self.rare.value * 0.05), 0.7, 0.95)
        self.stats.crit = 0.02 + (self.rare.value * 0.03)
        self.stats.rate = 0.8 + (self.rare.value * 0.1)
        self.stats.range = min(5, 1 + self.rare.value)
        self.stats.dur = int(100 * mult)
        self.stats.maxdur = self.stats.dur
        self.stats.weight = 1.0 + (self.rare.value * 0.5)
        self.stats.ammo = int(30 * mult)
        self.stats.curammo = self.stats.ammo
    def getdesc(self) -> str:
        rnames = {
            Rare.COMMON: "Common",
            Rare.UNCOMMON: "Uncommon", 
            Rare.RARE: "Rare",
            Rare.EPIC: "Epic",
            Rare.LEGEND: "Legendary",
            Rare.MYTHIC: "Mythic",
            Rare.DIVINE: "Divine"
        }
        tnames = {
            Wtype.BLADE: "Blade",
            Wtype.PROJ: "Projectile",
            Wtype.ENERGY: "Energy",
            Wtype.PSYCHIC: "Psychic",
            Wtype.ELEM: "Elemental",
            Wtype.EXPLO: "Explosive",
            Wtype.STEALTH: "Stealth",
            Wtype.TECH: "Tech"
        }
        enames = {
            Etype.PHYS: "Physical",
            Etype.FIRE: "Fire",
            Etype.ICE: "Ice", 
            Etype.LIGHT: "Lightning",
            Etype.POISON: "Poison",
            Etype.PSI: "Psychic",
            Etype.DARK: "Dark",
            Etype.HOLY: "Light",
            Etype.ARCANE: "Arcane",
            Etype.NATURE: "Nature"
        }
        return (f"{rnames[self.rare]} {tnames[self.type]} - "
                f"{enames[self.elem]} Element\n"
                f"Level {self.level} | Damage: {self.stats.dmg} | "
                f"Accuracy: {self.stats.acc:.1%} | "
                f"Crit: {self.stats.crit:.1%} | "
                f"Ammo: {self.stats.curammo}/{self.stats.ammo}")
    def wear(self, amt: int = 1):
        self.stats.dur = max(0, self.stats.dur - amt)
        if self.stats.dur <= 0:
            dbg(f"{self.name} is broken!")
    def repair(self, amt: int = 10):
        old = self.stats.dur
        self.stats.dur = min(self.stats.maxdur, self.stats.dur + amt)
        dbg(f"Repaired {self.name} for {self.stats.dur - old} points")
    def broken(self) -> bool:
        return self.stats.dur <= 0
    def reload(self) -> bool:
        if self.stats.curammo < self.stats.ammo:
            self.stats.curammo = self.stats.ammo
            return True
        return False
    def fire(self) -> bool:
        if self.stats.curammo > 0:
            self.stats.curammo -= 1
            return True
        dbg(f"{self.name} is out of ammo!")
        return False
    def upgrade(self, uptype: str, val: float):
        self.ups.append({
            'type': uptype,
            'value': val,
            'applied': time.time()
        })
        if uptype == 'damage':
            self.stats.dmg = int(self.stats.dmg * (1 + val))
        elif uptype == 'accuracy':
            self.stats.acc = clamp(self.stats.acc * (1 + val), 0.1, 0.99)
        elif uptype == 'critical':
            self.stats.crit = clamp(self.stats.crit * (1 + val), 0.01, 0.5)
        elif uptype == 'rate':
            self.stats.rate = self.stats.rate * (1 + val)
        elif uptype == 'durability':
            self.stats.maxdur = int(self.stats.maxdur * (1 + val))
        else:
            dbg(f"Unknown upgrade type: {uptype}")
class Armor:
    def __init__(self, name: str, rare: Rare, level: int = 1, stats: Astats = None):
        self.id = genid(12)
        self.name = name
        self.rare = rare
        self.level = level
        self.stats = stats or Astats()
        self.owner = None
        self.equip = False
        self.ups = []
        self.made = time.time()
        self.worn = 0
        self.initstats()
    def initstats(self):
        rmults = {
            Rare.COMMON: 1.0,
            Rare.UNCOMMON: 1.2,
            Rare.RARE: 1.5,
            Rare.EPIC: 2.0,
            Rare.LEGEND: 3.0,
            Rare.MYTHIC: 5.0,
            Rare.DIVINE: 8.0
        }
        mult = rmults[self.rare] * (1 + (self.level - 1) * 0.1)
        self.stats.defense = int(5 * mult)
        self.stats.dur = int(100 * mult)
        self.stats.maxdur = self.stats.dur
        self.stats.weight = 2.0 + (self.rare.value * 0.5)
        self.stats.mobpen = 0.1 + (self.rare.value * 0.05)
    def getdesc(self) -> str:
        rnames = {
            Rare.COMMON: "Common",
            Rare.UNCOMMON: "Uncommon",
            Rare.RARE: "Rare",
            Rare.EPIC: "Epic",
            Rare.LEGEND: "Legendary",
            Rare.MYTHIC: "Mythic",
            Rare.DIVINE: "Divine"
        }
        reses = []
        for elem, res in self.stats.eres.items():
            if res > 0:
                reses.append(f"{elem.name}: {res:.1%}")
        restext = ", ".join(reses) if reses else "None"
        return (f"{rnames[self.rare]} Armor\n"
                f"Level {self.level} | Defense: {self.stats.defense} | "
                f"Durability: {self.stats.dur}/{self.stats.maxdur}\n"
                f"Resistances: {restext}")
    def takedmg(self, dmg: int, elem: Etype = Etype.PHYS) -> int:
        res = self.stats.eres.get(elem, 0.0)
        reduced = int(dmg * (1 - res))
        actual = max(0, reduced - self.stats.defense)
        self.stats.dur = max(0, self.stats.dur - 1)
        self.worn += 1
        return actual
class Env:
    def __init__(self, seed: int = None):
        self.seed = seed or random.randint(0, 999999)
        random.seed(self.seed)
        self.terr = self.genterr()
        self.weath = self.genweather()
        self.res = self.genres()
        self.made = time.time()
        self.visit = False
    def genterr(self) -> Terrain:
        terrs = [
            Terrain.URBAN, Terrain.WILD, Terrain.INDUST,
            Terrain.UNDER, Terrain.DESERT
        ]
        return random.choice(terrs)
    def genweather(self) -> Weather:
        weathers = [
            Weather.CLEAR, Weather.RAIN, 
            Weather.STORM, Weather.FOG
        ]
        return random.choice(weathers)
    def genres(self) -> Dict[str, int]:
        res = {}
        restypes = ['scrap', 'energy', 'organic', 'tech']
        for r in restypes:
            res[r] = random.randint(0, 10)
        return res
    def getdesc(self) -> str:
        tnames = {
            Terrain.URBAN: "Urban Complex",
            Terrain.WILD: "Wilderness Zone", 
            Terrain.INDUST: "Industrial Sector",
            Terrain.UNDER: "Underground Network",
            Terrain.DESERT: "Desert Wastes"
        }
        wnames = {
            Weather.CLEAR: "Clear Skies",
            Weather.RAIN: "Light Rain",
            Weather.STORM: "Electrical Storm", 
            Weather.FOG: "Thick Fog"
        }
        desc = f"{tnames[self.terr]} - {wnames[self.weath]}\n"
        if self.res:
            reslist = [f"{k}: {v}" for k, v in self.res.items() if v > 0]
            if reslist:
                desc += f"Resources: {', '.join(reslist)}\n"
        return desc
class Combat:
    def __init__(self, player, enemy: Dict):
        self.player = player
        self.enemy = enemy
        self.turn = 0
        self.log = []
        self.active = True
        self.phealth = player.health
        self.ehealth = enemy.get('health', 100)
        self.pmaxh = player.maxh
        self.emaxh = enemy.get('maxh', 100)
        self.pmana = player.mana
        self.emana = enemy.get('mana', 50)
        self.pmaxm = player.maxm
        self.emaxm = enemy.get('maxm', 50)
        self.loot = []
        self.exp = 0
    def doturn(self, paction: str, ptarget: int = 0, pweapon: Weapon = None) -> Dict:
        self.turn += 1
        turnlog = []
        if paction == "attack" and pweapon:
            if pweapon.fire():
                dmg, crit = calcdmg(pweapon.stats.dmg, self.player.level, 
                                   self.enemy.get('level', 1))
                self.ehealth -= dmg
                crittext = " (CRITICAL!)" if crit else ""
                turnlog.append(f"Player attacks with {pweapon.name} for {dmg} damage{crittext}")
                pweapon.wear()
            else:
                turnlog.append(f"{pweapon.name} needs ammo!")
        elif paction == "reload" and pweapon:
            if pweapon.reload():
                turnlog.append(f"Player reloads {pweapon.name}")
        elif paction == "special" and pweapon:
            mcost = 20
            if self.pmana >= mcost:
                self.pmana -= mcost
                dmg = int(pweapon.stats.dmg * 1.5)
                self.ehealth -= dmg
                turnlog.append(f"Player uses special attack with {pweapon.name} for {dmg} damage")
                pweapon.wear(2)
            else:
                turnlog.append("Not enough mana for special attack!")
        if self.ehealth > 0:
            edmg = random.randint(10, 25)
            if self.player.equiparm:
                edmg = self.player.equiparm.takedmg(edmg)
            self.phealth -= edmg
            turnlog.append(f"Enemy attacks for {edmg} damage")
        if self.phealth <= 0:
            self.active = False
            turnlog.append("Player defeated!")
        elif self.ehealth <= 0:
            self.active = False
            self.exp = random.randint(25, 100)
            turnlog.append(f"Enemy defeated! Gained {self.exp} EXP")
            self.genloot()
            self.player.addexp(self.exp)
        self.log.extend(turnlog)
        return {
            'turn': self.turn,
            'active': self.active,
            'phealth': self.phealth,
            'pmaxh': self.pmaxh,
            'pmana': self.pmana,
            'pmaxm': self.pmaxm,
            'ehealth': self.ehealth,
            'emaxh': self.emaxh,
            'emana': self.emana,
            'emaxm': self.emaxm,
            'log': turnlog,
            'loot': self.loot,
            'exp': self.exp
        }
    def getebonus(self, welem: Etype, eweak: List[str]) -> float:
        enames = {
            Etype.FIRE: 'fire',
            Etype.ICE: 'ice',
            Etype.LIGHT: 'light',
            Etype.POISON: 'poison',
            Etype.PSI: 'psi',
            Etype.DARK: 'dark',
            Etype.HOLY: 'holy',
            Etype.ARCANE: 'arcane',
            Etype.NATURE: 'nature'
        }
        wname = enames.get(welem, 'phys')
        if wname in eweak:
            return 1.5
        return 1.0
    def genloot(self):
        credits = random.randint(10, 100)
        self.loot.append({'type': 'currency', 'name': 'Credits', 'amount': credits})
        if random.random() < 0.3:
            wtypes = list(Wtype)
            elems = list(Etype)
            rares = [Rare.COMMON, Rare.UNCOMMON, Rare.RARE]
            weapon = Weapon(
                f"Enemy {random.choice(['Rifle', 'Blade', 'Pistol', 'Cannon'])}",
                random.choice(wtypes),
                random.choice(rares),
                random.choice(elems),
                max(1, self.enemy.get('level', 1) - 1)
            )
            self.loot.append({'type': 'weapon', 'weapon': weapon})
        if random.random() < 0.5:
            res = ['scrap', 'energy', 'tech']
            resource = random.choice(res)
            amt = random.randint(1, 5)
            self.loot.append({'type': 'resource', 'name': resource, 'amount': amt})
class Craft:
    def __init__(self):
        self.recipes = self.loadrec()
        self.stations = {}
    def loadrec(self) -> Dict[str, Recipe]:
        recipes = {}
        recipes['blade'] = Recipe(
            'blade', 'Basic Blade', Ccat.WEAPONS, 1,
            {'scrap': 5, 'energy': 2}, {'blade': 1}, 60,
            'forge', 'A simple melee weapon'
        )
        recipes['pistol'] = Recipe(
            'pistol', 'Plasma Pistol', Ccat.WEAPONS, 5,
            {'rare': 3, 'energy': 5, 'tech': 2}, {'pistol': 1}, 180,
            'advforge', 'Fires plasma rounds'
        )
        recipes['armor'] = Recipe(
            'armor', 'Basic Armor', Ccat.ARMOR, 1,
            {'scrap': 8, 'organic': 3}, {'armor': 1}, 120,
            'armstat', 'Basic protection'
        )
        recipes['health'] = Recipe(
            'health', 'Health Pack', Ccat.CONSUME, 3,
            {'organic': 4, 'bio': 2}, {'health': 3}, 30,
            'medstat', 'Restores health'
        )
        recipes['ammo'] = Recipe(
            'ammo', 'Ammo Pack', Ccat.CONSUME, 2,
            {'scrap': 3, 'energy': 2}, {'ammo': 2}, 45,
            'munbench', 'Refills ammo'
        )
        return recipes
    def getavail(self, plevel: int, cskill: int) -> Dict[str, Recipe]:
        avail = {}
        elevel = min(plevel, cskill)
        for rid, recipe in self.recipes.items():
            if recipe.level <= elevel:
                avail[rid] = recipe
        return avail
    def cancraft(self, pinv: Dict, rid: str) -> Tuple[bool, str]:
        if rid not in self.recipes:
            return False, "Recipe not found"
        recipe = self.recipes[rid]
        for ing, req in recipe.inputs.items():
            if pinv.get(ing, 0) < req:
                return False, f"Need {req} {ing}, have {pinv.get(ing, 0)}"
        return True, "Can craft"
    def craft(self, pinv: Dict, rid: str) -> Tuple[bool, str, Dict]:
        can, msg = self.cancraft(pinv, rid)
        if not can:
            return False, msg, {}
        recipe = self.recipes[rid]
        for ing, req in recipe.inputs.items():
            pinv[ing] -= req
        crafted = {}
        for item, amt in recipe.outputs.items():
            crafted[item] = amt
            if item in pinv:
                pinv[item] += amt
            else:
                pinv[item] = amt
        items = ", ".join([f"{amt}x {item}" for item, amt in crafted.items()])
        return True, f"Crafted {items}", crafted
class Market:
    def __init__(self):
        self.markets = {}
        self.plist = {}
        self.auction = {}
    def create(self, locid: str, mtype: Mtype) -> str:
        mid = f"market{genid(8)}"
        self.markets[mid] = {
            'id': mid,
            'loc': locid,
            'type': mtype,
            'items': {},
            'restock': time.time(),
            'made': time.time()
        }
        self.restock(mid)
        return mid
    def restock(self, mid: str):
        if mid not in self.markets:
            return
        market = self.markets[mid]
        market['items'].clear()
        items = ['weapon', 'armor', 'consume', 'resource']
        num = random.randint(10, 25)
        for _ in range(num):
            itype = random.choice(items)
            iid = genid(8)
            price = random.randint(50, 500)
            qty = random.randint(1, 10)
            if itype == 'weapon':
                weapon = self.genweapon()
                market['items'][iid] = {
                    'type': 'weapon',
                    'weapon': weapon,
                    'price': price,
                    'qty': 1
                }
            elif itype == 'consume':
                consume_types = ['health', 'mana', 'ammo', 'stim']
                consume_names = {
                    'health': 'Health Pack',
                    'mana': 'Mana Potion', 
                    'ammo': 'Ammo Pack',
                    'stim': 'Stimpack'
                }
                consume_type = random.choice(consume_types)
                market['items'][iid] = {
                    'type': 'consume',
                    'name': consume_names[consume_type],
                    'consume_type': consume_type,
                    'price': random.randint(20, 150),
                    'qty': random.randint(1, 5)
                }
            else:
                market['items'][iid] = {
                    'type': itype,
                    'name': f"{itype.title()} Item",
                    'price': price,
                    'qty': qty
                }
    def genweapon(self) -> Weapon:
        wtypes = list(Wtype)
        elems = list(Etype)
        rares = [Rare.COMMON, Rare.UNCOMMON, Rare.RARE, Rare.EPIC]
        return Weapon(
            f"{random.choice(['Combat', 'Military', 'Survival', 'Tactical'])} {random.choice(['Rifle', 'Pistol', 'Blade', 'Cannon'])}",
            random.choice(wtypes),
            random.choice(rares),
            random.choice(elems),
            random.randint(1, 15)
        )
    def getitems(self, mid: str) -> Dict:
        if mid in self.markets:
            return self.markets[mid]['items']
        return {}
    def buy(self, mid: str, iid: str, pinv: Dict, credits: int) -> Tuple[bool, str]:
        if mid not in self.markets:
            return False, "Market not found"
        market = self.markets[mid]
        if iid not in market['items']:
            return False, "Item not found"
        item = market['items'][iid]
        if credits < item['price']:
            return False, "Not enough credits"
        if item['type'] == 'weapon':
            if 'weapons' not in pinv:
                pinv['weapons'] = []
            pinv['weapons'].append(item['weapon'])
        elif item['type'] == 'consume':
            consume_name = item.get('consume_type', 'health')  
            if consume_name in pinv:
                pinv[consume_name] += item['qty']
            else:
                pinv[consume_name] = item['qty']
        elif item['type'] == 'resource':
            rname = item['name']
            if rname in pinv:
                pinv[rname] += item['qty']
            else:
                pinv[rname] = item['qty']
        if item['qty'] <= 1:
            del market['items'][iid]
        else:
            market['items'][iid]['qty'] -= 1
        return True, f"Bought {item.get('name', 'item')} for {item['price']} credits"
    def sell(self, mid: str, itype: str, idata: Any, qty: int, 
             pinv: Dict) -> Tuple[bool, str, int]:
        if mid not in self.markets:
            return False, "Market not found", 0
        price = 0
        if itype == 'resource':
            price = random.randint(5, 25) * qty
        elif itype == 'weapon':
            wprice = 50 + (idata.level * 10) + (idata.rare.value * 20)
            price = int(wprice * 0.7)
        elif itype == 'armor':
            aprice = 30 + (idata.level * 8) + (idata.rare.value * 15)
            price = int(aprice * 0.7)
        return True, f"Sold for {price} credits", price
class Quest:
    def __init__(self):
        self.quests = {}
        self.pquests = {}
        self.temps = self.loadtemps()
    def loadtemps(self) -> Dict[str, Dict]:
        return {
            'kill': {
                'name': 'Eliminate Hostiles',
                'desc': 'Eliminate {count} {target} in {loc}',
                'type': Qtype.KILL,
                'objs': [{'type': Qtype.KILL, 'target': 'hostiles', 'count': 5}],
                'rewards': {'exp': 100, 'credits': 50, 'items': []}
            },
            'collect': {
                'name': 'Resource Collection',
                'desc': 'Collect {count} units of {resource}',
                'type': Qtype.COLLECT,
                'objs': [{'type': Qtype.COLLECT, 'target': 'resources', 'count': 10}],
                'rewards': {'exp': 75, 'credits': 30, 'items': ['health']}
            },
            'explore': {
                'name': 'Zone Exploration',
                'desc': 'Explore {count} different zones',
                'type': Qtype.EXPLORE,
                'objs': [{'type': Qtype.EXPLORE, 'target': 'zones', 'count': 3}],
                'rewards': {'exp': 150, 'credits': 75, 'items': ['ammo']}
            }
        }
    def create(self, pid: str, tname: str, params: Dict) -> str:
        if tname not in self.temps:
            tname = 'kill'
        temp = self.temps[tname]
        qid = f"quest{genid(10)}"
        objs = []
        for obj in temp['objs']:
            newobj = obj.copy()
            if 'target' in params:
                newobj['target'] = params['target']
            if 'count' in params:
                newobj['count'] = params['count']
            objs.append(newobj)
        quest = {
            'id': qid,
            'pid': pid,
            'name': temp['name'].format(**params),
            'desc': temp['desc'].format(**params),
            'type': temp['type'],
            'objs': objs,
            'rewards': temp['rewards'],
            'status': 'active',
            'prog': {i: 0 for i in range(len(objs))},
            'made': time.time()
        }
        if pid not in self.pquests:
            self.pquests[pid] = {}
        self.pquests[pid][qid] = quest
        self.quests[qid] = quest
        return qid
    def update(self, pid: str, qid: str, objidx: int, 
               prog: int = 1) -> Tuple[bool, str]:
        if pid not in self.pquests or qid not in self.pquests[pid]:
            return False, "Quest not found"
        quest = self.pquests[pid][qid]
        if quest['status'] != 'active':
            return False, "Quest not active"
        if objidx >= len(quest['prog']):
            return False, "Invalid objective"
        quest['prog'][objidx] = min(
            quest['prog'][objidx] + prog,
            quest['objs'][objidx]['count']
        )
        done = all(
            quest['prog'][i] >= quest['objs'][i]['count']
            for i in range(len(quest['objs']))
        )
        if done:
            quest['status'] = 'done'
            return True, "Quest completed!"
        return True, "Progress updated"
    def claim(self, pid: str, qid: str, player) -> Tuple[bool, str]:
        if pid not in self.pquests or qid not in self.pquests[pid]:
            return False, "Quest not found"
        quest = self.pquests[pid][qid]
        if quest['status'] != 'done':
            return False, "Quest not completed"
        if 'claimed' in quest:
            return False, "Rewards already claimed"
        exp = quest['rewards'].get('exp', 0)
        credits = quest['rewards'].get('credits', 0)
        items = quest['rewards'].get('items', [])
        player.addexp(exp)
        if 'credits' not in player.inv:
            player.inv['credits'] = 0
        player.inv['credits'] += credits
        for item in items:
            if item in player.inv:
                player.inv[item] += 1
            else:
                player.inv[item] = 1
        quest['claimed'] = True
        return True, f"Claimed {exp} EXP, {credits} credits, and {len(items)} items"
    def getpquests(self, pid: str) -> Dict:
        return self.pquests.get(pid, {})
class Save:
    def __init__(self, savedir: str = "saves"):
        self.savedir = savedir
        if not os.path.exists(savedir):
            os.makedirs(savedir)
    def save(self, pdata: Dict, name: str = None) -> str:
        if not name:
            name = datetime.now().strftime("%Y%m%d_%H%M%S")
        fname = f"{self.savedir}/{name}.json"
        savedata = {
            'version': '0.9.0',
            'time': datetime.now().isoformat(),
            'pdata': pdata
        }
        try:
            with open(fname, 'w') as f:
                json.dump(savedata, f, indent=2, default=str)
            return f"Game saved as {name}"
        except Exception as e:
            return f"Save failed: {e}"
    def load(self, name: str) -> Optional[Dict]:
        fname = f"{self.savedir}/{name}.json"
        try:
            with open(fname, 'r') as f:
                data = json.load(f)
            return data.get('pdata')
        except Exception as e:
            dbg(f"Load failed: {e}")
            return None
    def listsaves(self) -> List[str]:
        try:
            files = [f[:-5] for f in os.listdir(self.savedir) if f.endswith('.json')]
            return sorted(files, reverse=True)
        except Exception as e:
            dbg(f"List saves failed: {e}")
            return []
    def delete(self, name: str) -> bool:
        try:
            fname = f"{self.savedir}/{name}.json"
            os.remove(fname)
            return True
        except Exception as e:
            dbg(f"Delete failed: {e}")
            return False
class Player:
    def __init__(self, pid: str, name: str):
        self.id = pid
        self.name = name
        self.level = 1
        self.exp = 0
        self.health = 100
        self.maxh = 100
        self.mana = 50
        self.maxm = 50
        self.inv = {'credits': 100}
        self.weapons = []
        self.equipw = None
        self.armor = []
        self.equiparm = None
        self.loc = None
        self.achiev = []
        self.journal: List[str] = []
        self.story_flags: Dict[str, Any] = {}
        self.stats = {
            'str': 10,
            'agi': 10,
            'int': 10,
            'per': 10,
            'end': 10,
            'cha': 10
        }
        self.skills = {
            'combat': 1,
            'explore': 1,
            'eng': 1,
            'craft': 1,
            'stealth': 1,
            'med': 1,
            'tech': 1
        }
        self.rep = {}
        self.playtime = 0
        self.login = time.time()
        self.made = time.time()
        self.kills = 0
        self.deaths = 0
        self.zones = set()
    def addexp(self, exp: int):
        self.exp += exp
        while self.exp >= self.level * 100:
            self.levelup()
    def levelup(self):
        self.exp -= self.level * 100
        self.level += 1
        self.maxh += 20
        self.health = self.maxh
        self.maxm += 10
        self.mana = self.maxm
        self.achiev.append(f"Reached level {self.level}")
        for _ in range(2):
            stat = random.choice(list(self.stats.keys()))
            self.stats[stat] += 1
    def addweapon(self, weapon: Weapon):
        weapon.owner = self.id
        self.weapons.append(weapon)
        if not self.equipw:
            self.equipw = weapon
            weapon.equip = True
    def addarmor(self, armor: Armor):
        self.armor.append(armor)
        if not self.equiparm:
            self.equiparm = armor
            armor.equip = True
    def equipweapon(self, wid: str) -> bool:
        dbg(f"=== EQUIP WEAPON DEBUG ===")
        dbg(f"Trying to equip weapon with ID: '{wid}'")
        dbg(f"Number of weapons in inventory: {len(self.weapons)}")
        dbg(f"Available weapons:")
        for i, w in enumerate(self.weapons):
            dbg(f"  {i+1}. {w.name} - ID: '{w.id}' (type: {type(w.id)})")
        try:
            weapon_num = int(wid) - 1
            if 0 <= weapon_num < len(self.weapons):
                weapon = self.weapons[weapon_num]
                dbg(f"Found weapon by number: {weapon.name}")
                if self.equipw:
                    self.equipw.equip = False
                self.equipw = weapon
                weapon.equip = True
                return True
        except ValueError:
            dbg(f"'{wid}' is not a number, trying ID match")
        for i, weapon in enumerate(self.weapons):
            dbg(f"Checking weapon {i+1}: '{weapon.id}' vs '{wid}'")
            if weapon.id == wid:
                dbg(f"Exact match found!")
                if self.equipw:
                    self.equipw.equip = False
                self.equipw = weapon
                weapon.equip = True
                return True
            if weapon.id.startswith(wid) or wid.startswith(weapon.id):
                dbg(f"Partial match found!")
                if self.equipw:
                    self.equipw.equip = False
                self.equipw = weapon
                weapon.equip = True
                return True
        dbg(f"No weapon found matching '{wid}'")
        return False
    def equiparmor(self, aid: str) -> bool:
        for armor in self.armor:
            if armor.id == aid:
                if self.equiparm:
                    self.equiparm.equip = False
                self.equiparm = armor
                armor.equip = True
                return True
        return False
    def heal(self, amt: int):
        self.health = min(self.maxh, self.health + amt)
    def restoremana(self, amt: int):
        self.mana = min(self.maxm, self.mana + amt)
    def takedmg(self, dmg: int, elem: Etype = Etype.PHYS) -> int:
        if self.equiparm:
            dmg = self.equiparm.takedmg(dmg, elem)
        actual = max(0, dmg)
        self.health = max(0, self.health - actual)
        return actual
    def alive(self) -> bool:
        return self.health > 0
    def getstatus(self) -> Dict:
        return {
            'name': self.name,
            'level': self.level,
            'health': self.health,
            'maxh': self.maxh,
            'mana': self.mana,
            'maxm': self.maxm,
            'exp': self.exp,
            'expnext': self.level * 100,
            'weapons': len(self.weapons),
            'equipw': self.equipw.name if self.equipw else "None",
            'armor': len(self.armor),
            'equiparm': self.equiparm.name if self.equiparm else "None",
            'credits': self.inv.get('credits', 0),
            'kills': self.kills,
            'deaths': self.deaths,
            'zones': len(self.zones)
        }
    def getstats(self) -> Dict:
        return {
            'prim': {
                'level': self.level,
                'health': f"{self.health}/{self.maxh}",
                'mana': f"{self.mana}/{self.maxm}",
                'exp': f"{self.exp}/{self.level * 100}"
            },
            'attrs': self.stats,
            'skills': self.skills,
            'combat': {
                'kills': self.kills,
                'deaths': self.deaths,
                'kdr': round(self.kills / max(1, self.deaths), 2)
            },
            'explore': {
                'zones': len(self.zones),
                'playtime': fmttime(self.playtime)
            }
        }
class Game:
    def __init__(self):
        self.state = Gstate.MENU
        self.player = None
        self.curenv = None
        self.combat = None
        self.craft = Craft()
        self.market = Market()
        self.quest = Quest()
        self.save = Save()
        self.schemes = self.loadschemes()
        self.scheme = self.schemes['noir']
        self.weapdb = self.initweaps()
        self.enemydb = self.initenemies()
        self.envs = {}
        self.markets = {}
        self.playtime = None
        self.running = True
        self.locs = self.initlocs()
        self.story = Story()
    def initlocs(self) -> Dict[str, Dict]:
        return {
            '1': {
                'name': 'New Eden Metro',
                'seed': 1001,
                'terr': Terrain.URBAN,
                'desc': 'Sprawling urban complex with neon lights'
            },
            '2': {
                'name': 'The Wasteland', 
                'seed': 2002,
                'terr': Terrain.DESERT,
                'desc': 'Harsh desert wastes with ruins'
            },
            '3': {
                'name': 'Underground Net',
                'seed': 3003, 
                'terr': Terrain.UNDER,
                'desc': 'Dark tunnels beneath surface'
            },
            '4': {
                'name': 'Industrial Zone',
                'seed': 4004,
                'terr': Terrain.INDUST, 
                'desc': 'Massive factories and plants'
            },
            '5': {
                'name': 'Sky Station Alpha',
                'seed': 5005,
                'terr': Terrain.AIR,
                'desc': 'Floating platforms in clouds'
            },
            '6': {
                'name': 'Frozen Expanse',
                'seed': 6006,
                'terr': Terrain.ARCTIC,
                'desc': 'Icy tundra with aurora skies'
            },
            '7': {
                'name': 'Deepwater Labs',
                'seed': 7007,
                'terr': Terrain.WATER,
                'desc': 'Underwater research stations'
            },
            '8': {
                'name': 'Volcanic Forge',
                'seed': 8008,
                'terr': Terrain.VOLCAN,
                'desc': 'Lava flows and energy stations'
            },
            '9': {
                'name': 'Wild Reserve',
                'seed': 9009,
                'terr': Terrain.WILD,
                'desc': 'Untamed forests and preserves'
            },
            '10': {
                'name': 'Station Omega',
                'seed': 10010,
                'terr': Terrain.SPACE,
                'desc': 'Deep space station at edge'
            }
        }
    def loadschemes(self) -> Dict[str, Scheme]:
        return {
            'noir': Scheme('Noir', Color.BBLACK, Color.WHITE, Color.BWHITE, Color.BLACK, Color.BCYAN),
            'cyber': Scheme('Cyber', Color.BCYAN, Color.CYAN, Color.MAG, Color.BLACK, Color.BMAG),
            'matrix': Scheme('Matrix', Color.BGREEN, Color.GREEN, Color.WHITE, Color.BLACK, Color.BWHITE),
            'term': Scheme('Terminal', Color.BWHITE, Color.WHITE, Color.BGREEN, Color.BLACK, Color.BYELLOW),
            'neon': Scheme('Neon', Color.BMAG, Color.MAG, Color.BCYAN, Color.BLACK, Color.BCYAN),
            'blood': Scheme('Blood', Color.BRED, Color.RED, Color.BYELLOW, Color.BLACK, Color.BWHITE)
        }
    def initweaps(self) -> Dict[str, Dict]:
        return {
            'blade': {
                'name': 'Shadow Blade',
                'type': Wtype.BLADE,
                'elem': Etype.DARK,
                'rare': Rare.RARE,
                'desc': 'Cuts through shadows'
            },
            'pistol': {
                'name': 'Plasma Pistol',
                'type': Wtype.PROJ,
                'elem': Etype.LIGHT,
                'rare': Rare.UNCOMMON,
                'desc': 'Fires plasma rounds'
            },
            'rifle': {
                'name': 'Photon Rifle',
                'type': Wtype.PROJ, 
                'elem': Etype.HOLY,
                'rare': Rare.RARE,
                'desc': 'Precision light rifle'
            },
            'psi': {
                'name': 'Psi Amp',
                'type': Wtype.PSYCHIC,
                'elem': Etype.PSI,
                'rare': Rare.EPIC,
                'desc': 'Channels psychic energy'
            },
            'flame': {
                'name': 'Flame Thrower',
                'type': Wtype.ELEM,
                'elem': Etype.FIRE,
                'rare': Rare.RARE,
                'desc': 'Projects burning plasma'
            },
            'ice': {
                'name': 'Cryo Cannon', 
                'type': Wtype.ELEM,
                'elem': Etype.ICE,
                'rare': Rare.RARE,
                'desc': 'Fires supercooled shots'
            }
        }
    def initenemies(self) -> Dict[str, Dict]:
        return {
            'drone': {
                'name': 'Combat Drone',
                'health': 50,
                'maxh': 50,
                'mana': 20,
                'maxm': 20,
                'level': 2,
                'weak': ['light'],
                'strong': ['phys'],
                'desc': 'Automated combat unit',
                'locations': [1, 2, 4]
            },
            'raider': {
                'name': 'Wasteland Raider',
                'health': 80,
                'maxh': 80,
                'mana': 30,
                'maxm': 30,
                'level': 4,
                'weak': ['psi'],
                'strong': ['fire'],
                'desc': 'Dangerous scavenger',
                'locations': [2, 3, 9]
            },
            'guard': {
                'name': 'Corporate Guard',
                'health': 120,
                'maxh': 120,
                'mana': 40,
                'maxm': 40,
                'level': 6,
                'weak': ['ice'],
                'strong': ['dark'],
                'desc': 'Elite security forces',
                'locations': [1, 4, 5]
            },
            'assassin': {
                'name': 'Cyber Assassin',
                'health': 150,
                'maxh': 150,
                'mana': 60,
                'maxm': 60,
                'level': 8,
                'weak': ['light'],
                'strong': ['dark'],
                'desc': 'Stealth-enhanced killer',
                'locations': [3, 5, 10]
            },
            'mech': {
                'name': 'War Mech',
                'health': 200,
                'maxh': 200,
                'mana': 50,
                'maxm': 50,
                'level': 10,
                'weak': ['arcane'],
                'strong': ['phys'],
                'desc': 'Heavy combat machine',
                'locations': [4, 8, 10]
            },
            'mutant': {
                'name': 'Toxic Mutant',
                'health': 180,
                'maxh': 180,
                'mana': 70,
                'maxm': 70,
                'level': 9,
                'weak': ['holy'],
                'strong': ['poison'],
                'desc': 'Radiation-twisted creature',
                'locations': [2, 6, 8]
            },
            'elite': {
                'name': 'Elite Enforcer',
                'health': 250,
                'maxh': 250,
                'mana': 80,
                'maxm': 80,
                'level': 12,
                'weak': ['psi'],
                'strong': ['fire'],
                'desc': 'Top-tier military unit',
                'locations': [5, 7, 10]
            },
            'phantom': {
                'name': 'Data Phantom',
                'health': 200,
                'maxh': 200,
                'mana': 100,
                'maxm': 100,
                'level': 14,
                'weak': ['light'],
                'strong': ['arcane'],
                'desc': 'Digital entity made manifest',
                'locations': [7, 10]
            },
            'colossus': {
                'name': 'Neural Colossus',
                'health': 400,
                'maxh': 400,
                'mana': 120,
                'maxm': 120,
                'level': 18,
                'weak': ['psi'],
                'strong': ['phys'],
                'desc': 'Massive psionic construct',
                'locations': [8, 10]
            },
            'void': {
                'name': 'Void Wraith',
                'health': 300,
                'maxh': 300,
                'mana': 150,
                'maxm': 150,
                'level': 16,
                'weak': ['holy'],
                'strong': ['dark'],
                'desc': 'Entity from beyond space',
                'locations': [6, 7, 10]
            }
        }
    def newgame(self, pname: str) -> str:
        pid = genid(10)
        self.player = Player(pid, pname)
        self.state = Gstate.EXPLORE
        startweapon = Weapon("Starter Blade", Wtype.BLADE, Rare.COMMON, Etype.PHYS, 1)
        self.player.addweapon(startweapon)
        startarmor = Armor("Basic Vest", Rare.COMMON, 1)
        self.player.addarmor(startarmor)
        startquest = self.quest.create(pid, 'kill', {'count': 3, 'target': 'enemies', 'loc': 'starter zone'})
        self.player.loc = 1
        self.curenv = Env(1001)
        mid = self.market.create(str(self.player.loc), Mtype.LEGAL)
        self.markets[str(self.player.loc)] = mid
        self.story.start(self)
        return self.story.advance(self)
    def proc(self, cmd: str) -> str:
        parts = cmd.lower().strip().split()
        if not parts:
            return "Enter a command. Type 'help' for available commands."
        action = parts[0]
        args = parts[1:]
        if self.state == Gstate.MENU:
            if action == "new" and args:
                return self.newgame(' '.join(args))
            elif action == "load" and args:
                return self.loadgame(args[0])
            elif action == "quit":
                self.running = False
                return "Goodbye!"
        elif self.state == Gstate.EXPLORE:
            if action == "explore":
                return self.explore()
            elif action == "travel" and args:
                return self.travel(args[0])
            elif action == "locations":
                return self.showlocs()
            elif action == "status":
                return self.showstatus()
            elif action == "stats":
                return self.showstats()
            elif action == "inv":
                return self.showinv()
            elif action == "weapons":
                return self.showweapons()
            elif action == "armor":
                return self.showarmor()
            elif action == "equip" and len(args) >= 2:
                return self.equip(args[0], args[1])
            elif action == "use" and args:
                return self.useitem(args[0])
            elif action == "env":
                return self.showenv()
            elif action == "journal":
                return self.showjournal()
            elif action == "talk" and args:
                return self.talk(' '.join(args))
            elif action == "craft":
                self.state = Gstate.CRAFT
                return "Entered crafting mode. Type 'list' to see recipes."
            elif action == "market":
                self.state = Gstate.MARKET
                return "Entered market mode. Type 'list' to see items."
            elif action == "quest":
                self.state = Gstate.QUEST
                return "Quest management. Type 'list' to see quests."
            elif action == "save":
                savename = args[0] if args else None
                return self.savegame(savename)
            elif action == "combat":
                return self.startcombat()
        elif self.state == Gstate.DIALOGUE:
            if action == "continue":
                return self.story.continue_node(self)
            elif action == "choice" and args:
                try:
                    idx = int(args[0])
                    return self.story.choose(idx, self)
                except ValueError:
                    return "Usage: choice <number>"
            elif action == "journal":
                return self.showjournal()
            else:
                return "You're in a conversation. Use 'choice <n>' or 'continue'."
        elif self.state == Gstate.COMBAT:
            if action == "attack" and self.player.equipw:
                return self.combatact("attack")
            elif action == "special" and self.player.equipw:
                return self.combatact("special")
            elif action == "reload" and self.player.equipw:
                return self.combatact("reload")
            elif action == "flee":
                self.state = Gstate.EXPLORE
                return "You fled from combat!"
            elif action == "status":
                return self.combatstat()
        elif self.state == Gstate.CRAFT:
            if action == "list":
                return self.showrecipes()
            elif action == "craft" and args:
                return self.craftitem(args[0])
            elif action == "back":
                self.state = Gstate.EXPLORE
                return "Returned to exploration."
        elif self.state == Gstate.MARKET:
            if action == "list":
                return self.showmarket()
            elif action == "buy" and args:
                return self.buyitem(args[0])
            elif action == "sell" and len(args) >= 2:
                return self.sellitem(args[0], args[1])
            elif action == "back":
                self.state = Gstate.EXPLORE
                return "Left the market."
        elif self.state == Gstate.QUEST:
            if action == "list":
                return self.showquests()
            elif action == "claim" and args:
                return self.claimquest(args[0])
            elif action == "back":
                self.state = Gstate.EXPLORE
                return "Returned from quest management."
        if action == "help":
            return self.showhelp()
        return "Unknown command. Type 'help' for available commands."
    def explore(self) -> str:
        if not self.curenv:
            self.curenv = Env()
        self.player.zones.add(self.curenv.seed)
        quests = self.quest.getpquests(self.player.id)
        for qid, quest in quests.items():
            if quest['type'] == Qtype.EXPLORE and quest['status'] == 'active':
                self.quest.update(self.player.id, qid, 0)
        base_enemy_chance = 0.15  
        location_multiplier = self.getlocationdanger(self.player.loc)
        level_multiplier = 1.0 + (self.player.level - 1) * 0.1  
        enemy_chance = min(0.8, base_enemy_chance * location_multiplier * level_multiplier)
        if random.random() < enemy_chance:
            return self.startcombat()
        weapon_chance = max(0.1, 0.25 - (self.player.loc - 1) * 0.02)
        if random.random() < weapon_chance:
            wtype = random.choice(list(self.weapdb.keys()))
            wdata = self.weapdb[wtype]
            newweap = Weapon(
                wdata['name'],
                wdata['type'],
                wdata['rare'],
                wdata['elem'],
                level=max(1, self.player.level + random.randint(-1, 2))  
            )
            self.player.addweapon(newweap)
            self.player.addexp(25)
            return f"{Color.BGREEN}Found weapon: {newweap.name}! Gained 25 EXP.{Color.RESET}\n\n{self.curenv.getdesc()}"
        if random.random() < 0.3:
            res = random.choice(['scrap', 'energy', 'organic', 'tech'])
            amt = random.randint(1, 5)
            if res in self.player.inv:
                self.player.inv[res] += amt
            else:
                self.player.inv[res] = amt
            return f"{Color.BYELLOW}Found {amt} {res}!{Color.RESET}\n\n{self.curenv.getdesc()}"
        return f"You explore the area...\n\n{self.curenv.getdesc()}"
    def getlocationdanger(self, loc: int) -> float:
        danger_levels = {
            1: 1.0,    
            2: 1.8,    
            3: 2.2,    
            4: 1.6,    
            5: 2.0,    
            6: 2.5,    
            7: 2.3,    
            8: 2.8,    
            9: 1.4,    
            10: 3.0    
        }
        return danger_levels.get(loc, 1.0)
    def travel(self, locid: str) -> str:
        if locid not in self.locs:
            return "Invalid location. Type 'locations' to see available destinations."
        loc = self.locs[locid]
        self.player.loc = int(locid)
        self.curenv = Env(loc['seed'])
        if str(self.player.loc) not in self.markets:
            mid = self.market.create(str(self.player.loc), Mtype.LEGAL)
            self.markets[str(self.player.loc)] = mid
        return f"{Color.BCYAN}Traveled to {loc['name']}{Color.RESET}\n{loc['desc']}\n\n{self.curenv.getdesc()}"
    def showlocs(self) -> str:
        text = f"{Color.BOLD}{Color.BWHITE}Available Locations{Color.RESET}\n"
        for lid, loc in self.locs.items():
            current = " (CURRENT)" if int(lid) == self.player.loc else ""
            text += f"{Color.BCYAN}{lid}. {loc['name']}{Color.RESET}{current}\n"
            text += f"   {loc['desc']}\n\n"
        return text
    def showstatus(self) -> str:
        status = self.player.getstatus()
        text = f"{Color.BOLD}{Color.BWHITE}Player Status{Color.RESET}\n"
        text += f"Name: {Color.BCYAN}{status['name']}{Color.RESET}\n"
        text += f"Level: {Color.BYELLOW}{status['level']}{Color.RESET}\n"
        text += f"Health: {Color.BRED}{status['health']}/{status['maxh']}{Color.RESET}\n"
        text += f"Mana: {Color.BBLUE}{status['mana']}/{status['maxm']}{Color.RESET}\n"
        text += f"EXP: {Color.BGREEN}{status['exp']}/{status['expnext']}{Color.RESET}\n"
        text += f"Credits: {Color.BYELLOW}{status['credits']}{Color.RESET}\n"
        text += f"Weapon: {Color.BMAG}{status['equipw']}{Color.RESET}\n"
        text += f"Armor: {Color.BCYAN}{status['equiparm']}{Color.RESET}\n"
        text += f"Kills: {status['kills']} | Deaths: {status['deaths']} | Zones: {status['zones']}\n"
        return text
    def showstats(self) -> str:
        stats = self.player.getstats()
        text = f"{Color.BOLD}{Color.BWHITE}Detailed Stats{Color.RESET}\n\n"
        text += f"{Color.BOLD}Primary:{Color.RESET}\n"
        for k, v in stats['prim'].items():
            text += f"  {k.title()}: {v}\n"
        text += f"\n{Color.BOLD}Attributes:{Color.RESET}\n"
        for k, v in stats['attrs'].items():
            text += f"  {k.title()}: {v}\n"
        text += f"\n{Color.BOLD}Skills:{Color.RESET}\n"
        for k, v in stats['skills'].items():
            text += f"  {k.title()}: {v}\n"
        text += f"\n{Color.BOLD}Combat:{Color.RESET}\n"
        for k, v in stats['combat'].items():
            text += f"  {k.upper()}: {v}\n"
        return text
    def showinv(self) -> str:
        text = f"{Color.BOLD}{Color.BWHITE}Inventory{Color.RESET}\n"
        for item, qty in self.player.inv.items():
            text += f"{Color.BYELLOW}{item}{Color.RESET}: {qty}\n"
        return text if len(self.player.inv) > 0 else "Inventory is empty."
    def showweapons(self) -> str:
        if not self.player.weapons:
            return "No weapons owned."
        text = f"{Color.BOLD}{Color.BWHITE}Weapons{Color.RESET}\n"
        for i, weapon in enumerate(self.player.weapons):
            equip = " [EQUIPPED]" if weapon.equip else ""
            text += f"{Color.BCYAN}{i+1}. {weapon.name}{Color.RESET}{equip}\n"
            text += f"   ID: {weapon.id[:8]}\n"
            text += f"   {weapon.getdesc()}\n\n"
        return text
    def showarmor(self) -> str:
        if not self.player.armor:
            return "No armor owned."
        text = f"{Color.BOLD}{Color.BWHITE}Armor{Color.RESET}\n"
        for i, armor in enumerate(self.player.armor):
            equip = " [EQUIPPED]" if armor.equip else ""
            text += f"{Color.BCYAN}{i+1}. {armor.name}{Color.RESET}{equip}\n"
            text += f"   ID: {armor.id[:8]}\n"
            text += f"   {armor.getdesc()}\n\n"
        return text
    def equip(self, itype: str, iid: str) -> str:
        if itype == "weapon":
            if self.player.equipweapon(iid):
                return f"Equipped weapon: {self.player.equipw.name} (ID: {self.player.equipw.id[:8]})"
            return "Weapon not found"
        elif itype == "armor":
            if self.player.equiparmor(iid):
                return f"Equipped armor {iid[:8]}"
            return "Armor not found"
        return "Invalid item type. Use 'weapon' or 'armor'."
    def useitem(self, item: str) -> str:
        if item not in self.player.inv or self.player.inv[item] <= 0:
            return f"You don't have any {item} to use."
        self.player.inv[item] -= 1
        if self.player.inv[item] <= 0:
            del self.player.inv[item]
        if item in ['health', 'healthpack', 'medkit', 'heal']:
            heal_amount = 30 + (self.player.skills.get('med', 1) * 5)
            old_health = self.player.health
            self.player.heal(heal_amount)
            actual_heal = self.player.health - old_health
            return f"{Color.BGREEN}Used {item}! Restored {actual_heal} HP. Health: {self.player.health}/{self.player.maxh}{Color.RESET}"
        elif item in ['mana', 'manapotion', 'energy', 'psistim']:
            mana_amount = 20 + (self.player.skills.get('tech', 1) * 3)
            old_mana = self.player.mana
            self.player.restoremana(mana_amount)
            actual_mana = self.player.mana - old_mana
            return f"{Color.BCYAN}Used {item}! Restored {actual_mana} MP. Mana: {self.player.mana}/{self.player.maxm}{Color.RESET}"
        elif item in ['ammo', 'ammunition', 'rounds']:
            if self.player.equipw and self.player.equipw.stats.curammo < self.player.equipw.stats.ammo:
                self.player.equipw.stats.curammo = self.player.equipw.stats.ammo
                return f"{Color.BYELLOW}Used {item}! {self.player.equipw.name} fully reloaded.{Color.RESET}"
            else:
                return "Your weapon is already fully loaded or you have no weapon equipped."
        elif item in ['stim', 'stimpack', 'booster']:
            boost_amount = 15
            self.player.heal(boost_amount)
            self.player.restoremana(10)
            return f"{Color.BMAG}Used {item}! Restored {boost_amount} HP and 10 MP!{Color.RESET}"
        else:
            heal_amount = 15
            old_health = self.player.health
            self.player.heal(heal_amount)
            actual_heal = self.player.health - old_health
            return f"{Color.BGREEN}Used {item}! Restored {actual_heal} HP. Health: {self.player.health}/{self.player.maxh}{Color.RESET}"
    def showenv(self) -> str:
        if not self.curenv:
            return "No environment loaded."
        return f"{Color.BOLD}{Color.BWHITE}Current Environment{Color.RESET}\n{self.curenv.getdesc()}"
    def showrecipes(self) -> str:
        avail = self.craft.getavail(self.player.level, self.player.skills['craft'])
        if not avail:
            return "No recipes available at your level."
        text = f"{Color.BOLD}{Color.BWHITE}Available Recipes{Color.RESET}\n"
        for rid, recipe in avail.items():
            can, _ = self.craft.cancraft(self.player.inv, rid)
            mark = f"{Color.BGREEN}[CAN CRAFT]{Color.RESET} " if can else ""
            text += f"{mark}{Color.BCYAN}{recipe.name}{Color.RESET} (ID: {rid})\n"
            text += f"  Category: {recipe.cat.name} | Level: {recipe.level}\n"
            inputs = ", ".join([f"{amt} {ing}" for ing, amt in recipe.inputs.items()])
            outputs = ", ".join([f"{amt} {out}" for out, amt in recipe.outputs.items()])
            text += f"  Inputs: {inputs}\n"
            text += f"  Outputs: {outputs}\n"
            text += f"  Time: {recipe.time}s\n\n"
        return text
    def craftitem(self, rid: str) -> str:
        success, msg, items = self.craft.craft(self.player.inv, rid)
        if success:
            self.player.addexp(10)
            return f"{Color.BGREEN}{msg}{Color.RESET}\nGained 10 EXP."
        else:
            return f"{Color.BRED}{msg}{Color.RESET}"
    def showmarket(self) -> str:
        locseed = str(self.player.loc)
        if locseed not in self.markets:
            return "No market in this location."
        mid = self.markets[locseed]
        items = self.market.getitems(mid)
        if not items:
            return "Market is empty."
        text = f"{Color.BOLD}{Color.BWHITE}Market Items{Color.RESET}\n"
        for iid, item in items.items():
            text += f"{Color.BCYAN}{iid}{Color.RESET}: "
            if item['type'] == 'weapon':
                weapon = item['weapon']
                text += f"{Color.BRED}{weapon.name}{Color.RESET} ({weapon.rare.name})\n"
                text += f"  {weapon.getdesc()}\n"
                text += f"  Price: {Color.BYELLOW}{item['price']} credits{Color.RESET}\n\n"
            elif item['type'] == 'consume':
                text += f"{Color.BGREEN}{item['name']}{Color.RESET}\n"
                consume_type = item.get('consume_type', 'health')
                effects = {
                    'health': 'Restores 30+ HP',
                    'mana': 'Restores 20+ MP', 
                    'ammo': 'Fully reloads weapon',
                    'stim': 'Restores HP + MP'
                }
                text += f"  Effect: {effects.get(consume_type, 'Restores HP')}\n"
                text += f"  Quantity: {item['qty']}\n"
                text += f"  Price: {Color.BYELLOW}{item['price']} credits{Color.RESET}\n\n"
            else:
                text += f"{Color.BGREEN}{item['name']}{Color.RESET}\n"
                text += f"  Quantity: {item['qty']}\n"
                text += f"  Price: {Color.BYELLOW}{item['price']} credits{Color.RESET}\n\n"
        return text
    def buyitem(self, iid: str) -> str:
        locseed = str(self.player.loc)
        if locseed not in self.markets:
            return "No market in this location."
        mid = self.markets[locseed]
        items = self.market.getitems(mid)
        if iid not in items:
            return f"{Color.BRED}Item not found{Color.RESET}"
        item = items[iid]
        success, msg = self.market.buy(mid, iid, self.player.inv, self.player.inv.get('credits', 0))
        if success:
            if item['type'] == 'weapon':
                if 'weapons' in self.player.inv and self.player.inv['weapons']:
                    weapon = self.player.inv['weapons'][-1]  
                    self.player.addweapon(weapon)  
                    self.player.inv['weapons'].remove(weapon)  
                    if not self.player.inv['weapons']:  
                        del self.player.inv['weapons']
            price = item['price']
            self.player.inv['credits'] -= price
            self.player.addexp(10)
            return f"{Color.BGREEN}{msg}{Color.RESET}"
        else:
            return f"{Color.BRED}{msg}{Color.RESET}"
    def sellitem(self, itype: str, iid: str) -> str:
        locseed = str(self.player.loc)
        if locseed not in self.markets:
            return "No market in this location."
        mid = self.markets[locseed]
        if itype == "weapon":
            weapon = None
            for w in self.player.weapons:
                if w.id.startswith(iid):
                    weapon = w
                    break
            if not weapon:
                return "Weapon not found."
            success, msg, price = self.market.sell(mid, 'weapon', weapon, 1, self.player.inv)
            if success:
                self.player.weapons.remove(weapon)
                if self.player.equipw == weapon:
                    self.player.equipw = None
                self.player.inv['credits'] += price
                return f"{Color.BGREEN}{msg}{Color.RESET}"
        elif itype in self.player.inv:
            qty = self.player.inv[itype]
            success, msg, price = self.market.sell(mid, 'resource', None, qty, self.player.inv)
            if success:
                del self.player.inv[itype]
                self.player.inv['credits'] += price
                return f"{Color.BGREEN}{msg}{Color.RESET}"
        return "Item not found or cannot be sold."
    def showquests(self) -> str:
        quests = self.quest.getpquests(self.player.id)
        if not quests:
            return "No active quests."
        text = f"{Color.BOLD}{Color.BWHITE}Active Quests{Color.RESET}\n"
        for qid, quest in quests.items():
            statcolor = Color.BGREEN if quest['status'] == 'done' else Color.BYELLOW
            stattext = "DONE" if quest['status'] == 'done' else "ACTIVE"
            text += f"{statcolor}[{stattext}]{Color.RESET} {Color.BCYAN}{quest['name']}{Color.RESET} (ID: {qid[:8]})\n"
            text += f"  {quest['desc']}\n"
            for i, (obj, prog) in enumerate(zip(quest['objs'], quest['prog'].values())):
                objtext = f"  Objective {i+1}: {obj['target']} ({prog}/{obj['count']})\n"
                if prog >= obj['count']:
                    text += f"{Color.BGREEN}{objtext}{Color.RESET}"
                else:
                    text += f"{Color.YELLOW}{objtext}{Color.RESET}"
            if quest['status'] == 'done' and 'claimed' not in quest:
                rewards = quest['rewards']
                rtext = f"  Rewards: {rewards.get('exp', 0)} EXP, {rewards.get('credits', 0)} Credits"
                if rewards.get('items'):
                    rtext += f", {len(rewards['items'])} items"
                text += f"  {Color.BMAG}{rtext}{Color.RESET} (Use 'claim {qid[:8]}' to claim)\n"
            text += "\n"
        return text
    def claimquest(self, qid: str) -> str:
        quests = self.quest.getpquests(self.player.id)
        for fullqid in quests.keys():
            if fullqid.startswith(qid):
                success, msg = self.quest.claim(self.player.id, fullqid, self.player)
                if success:
                    return f"{Color.BGREEN}{msg}{Color.RESET}"
                else:
                    return f"{Color.BRED}{msg}{Color.RESET}"
        return "Quest not found."
    def startcombat(self) -> str:
        available_enemies = []
        for enemy_type, enemy_data in self.enemydb.items():
            if self.player.loc in enemy_data.get('locations', [1]):
                available_enemies.append(enemy_type)
        if not available_enemies:
            available_enemies = list(self.enemydb.keys())
        enemytype = random.choice(available_enemies)
        enemydata = self.enemydb[enemytype].copy()
        enemydata = self.scaleenemy(enemydata, self.player.level)
        self.combat = Combat(self.player, enemydata)
        self.state = Gstate.COMBAT
        level_indicator = f" (Level {enemydata['level']})" if enemydata['level'] != self.enemydb[enemytype]['level'] else ""
        return f"{Color.BRED}Combat started against {enemydata['name']}{level_indicator}!{Color.RESET}\n{self.combatstat()}"
    def scaleenemy(self, enemy_data: Dict, player_level: int) -> Dict:
        base_level = enemy_data['level']
        location_bonus = (self.player.loc - 1) * 0.5  
        target_level = max(1, player_level + random.randint(-1, 2) + int(location_bonus))
        level_multiplier = target_level / base_level
        enemy_data['level'] = target_level
        enemy_data['health'] = int(enemy_data['health'] * level_multiplier)
        enemy_data['maxh'] = enemy_data['health']
        enemy_data['mana'] = int(enemy_data['mana'] * level_multiplier)
        enemy_data['maxm'] = enemy_data['mana']
        return enemy_data
    def combatact(self, action: str) -> str:
        if not self.combat:
            return "No active combat."
        result = self.combat.doturn(action, 0, self.player.equipw)
        text = f"{Color.BOLD}Turn {result['turn']}{Color.RESET}\n"
        for logentry in result['log']:
            text += f"{logentry}\n"
        if not result['active']:
            if result['phealth'] <= 0:
                self.player.deaths += 1
                self.player.health = self.player.maxh // 2
                text += f"\n{Color.BRED}You were defeated! Respawned with half health.{Color.RESET}"
            else:
                self.player.kills += 1
                for loot in result['loot']:
                    if loot['type'] == 'currency':
                        self.player.inv['credits'] += loot['amount']
                    elif loot['type'] == 'weapon':
                        self.player.addweapon(loot['weapon'])
                    elif loot['type'] == 'resource':
                        if loot['name'] in self.player.inv:
                            self.player.inv[loot['name']] += loot['amount']
                        else:
                            self.player.inv[loot['name']] = loot['amount']
                quests = self.quest.getpquests(self.player.id)
                for qid, quest in quests.items():
                    if quest['type'] == Qtype.KILL and quest['status'] == 'active':
                        self.quest.update(self.player.id, qid, 0)
            self.state = Gstate.EXPLORE
            self.combat = None
        else:
            self.player.health = result['phealth']
            self.player.mana = result['pmana']
        return text
    def combatstat(self) -> str:
        if not self.combat:
            return "No active combat."
        text = f"{Color.BOLD}{Color.BWHITE}Combat Status{Color.RESET}\n"
        text += f"Player: {Color.BGREEN}{self.combat.phealth}/{self.combat.pmaxh} HP{Color.RESET} | "
        text += f"{Color.BBLUE}{self.combat.pmana}/{self.combat.pmaxm} MP{Color.RESET}\n"
        text += f"Enemy: {Color.BRED}{self.combat.ehealth}/{self.combat.emaxh} HP{Color.RESET} | "
        text += f"{Color.BBLUE}{self.combat.emana}/{self.combat.emaxm} MP{Color.RESET}\n"
        if self.player.equipw:
            text += f"Weapon: {Color.BMAG}{self.player.equipw.name}{Color.RESET} "
            text += f"({self.player.equipw.stats.curammo}/{self.player.equipw.stats.ammo} ammo)\n"
        text += f"\nCommands: attack, special, reload, flee, status"
        return text
    def savegame(self, name: str = None) -> str:
        pdata = {
            'player': {
                'id': self.player.id,
                'name': self.player.name,
                'level': self.player.level,
                'exp': self.player.exp,
                'health': self.player.health,
                'maxh': self.player.maxh,
                'mana': self.player.mana,
                'maxm': self.player.maxm,
                'inv': self.player.inv,
                'loc': self.player.loc,
                'stats': self.player.stats,
                'skills': self.player.skills,
                'kills': self.player.kills,
                'deaths': self.player.deaths,
                'zones': list(self.player.zones),
                'journal': self.player.journal,
                'story_flags': self.player.story_flags
            },
            'weapons': [asdict(w) for w in self.player.weapons],
            'armor': [asdict(a) for a in self.player.armor],
            'markets': self.markets,
            'quests': self.quest.pquests.get(self.player.id, {})
        }
        return self.save.save(pdata, name)
    def loadgame(self, name: str) -> str:
        data = self.save.load(name)
        if not data:
            return "Save file not found or corrupted."
        pdata = data['player']
        self.player = Player(pdata['id'], pdata['name'])
        self.player.level = pdata['level']
        self.player.exp = pdata['exp']
        self.player.health = pdata['health']
        self.player.maxh = pdata['maxh']
        self.player.mana = pdata['mana']
        self.player.maxm = pdata['maxm']
        self.player.inv = pdata['inv']
        self.player.loc = pdata['loc']
        self.player.stats = pdata['stats']
        self.player.skills = pdata['skills']
        self.player.kills = pdata['kills']
        self.player.deaths = pdata['deaths']
        self.player.zones = set(pdata['zones'])
        self.player.journal = pdata.get('journal', [])
        self.player.story_flags = pdata.get('story_flags', {})
        self.markets = data.get('markets', {})
        if self.player.id in data.get('quests', {}):
            self.quest.pquests[self.player.id] = data['quests'][self.player.id]
        self.state = Gstate.EXPLORE
        self.curenv = Env(self.locs[str(self.player.loc)]['seed'])
        return f"Game loaded: {self.player.name} at level {self.player.level}"
    def showhelp(self) -> str:
        if self.state == Gstate.MENU:
            return f"""{Color.BOLD}{Color.BWHITE}NORCO - Main Menu{Color.RESET}
{Color.BCYAN}new <name>{Color.RESET}     - Start new game
{Color.BGREEN}load <save>{Color.RESET}    - Load saved game
{Color.BRED}quit{Color.RESET}           - Exit game"""
        elif self.state == Gstate.EXPLORE:
            return f"""{Color.BOLD}{Color.BWHITE}Exploration Commands{Color.RESET}
{Color.BGREEN}explore{Color.RESET}       - Explore current area
{Color.BCYAN}travel <id>{Color.RESET}   - Travel to location
{Color.BYELLOW}locations{Color.RESET}    - Show travel destinations
{Color.BWHITE}status{Color.RESET}        - Show player status
{Color.BWHITE}stats{Color.RESET}         - Show detailed stats
{Color.BMAG}inv{Color.RESET}            - Show inventory
{Color.BRED}weapons{Color.RESET}        - Show weapons
{Color.BCYAN}armor{Color.RESET}          - Show armor
{Color.BGREEN}equip <type> <id>{Color.RESET} - Equip item
{Color.BMAG}use <item>{Color.RESET}      - Use consumable item
{Color.BYELLOW}env{Color.RESET}           - Show environment
{Color.BWHITE}journal{Color.RESET}        - Review story journal
{Color.BCYAN}talk <name>{Color.RESET}     - Talk to someone nearby
{Color.BMAG}craft{Color.RESET}          - Enter crafting mode
{Color.BGREEN}market{Color.RESET}        - Enter market mode
{Color.BCYAN}quest{Color.RESET}          - Quest management
{Color.BWHITE}save [name]{Color.RESET}   - Save game
{Color.BRED}combat{Color.RESET}         - Start combat (debug)"""
        elif self.state == Gstate.COMBAT:
            return f"""{Color.BOLD}{Color.BYELLOW}Combat Commands{Color.RESET}
{Color.BRED}attack{Color.RESET}          - Attack with weapon
{Color.BMAG}special{Color.RESET}         - Special attack (mana)
{Color.BCYAN}reload{Color.RESET}          - Reload weapon
{Color.BYELLOW}flee{Color.RESET}           - Flee from combat
{Color.BWHITE}status{Color.RESET}         - Show combat status"""
        elif self.state == Gstate.CRAFT:
            return f"""{Color.BOLD}{Color.BYELLOW}Crafting Commands{Color.RESET}
{Color.BYELLOW}list{Color.RESET}            - Show recipes
{Color.BGREEN}craft <id>{Color.RESET}     - Craft item
{Color.BWHITE}back{Color.RESET}            - Return to exploration"""
        elif self.state == Gstate.DIALOGUE:
            return f"""{Color.BOLD}{Color.BYELLOW}Dialogue Commands{Color.RESET}
{Color.BGREEN}continue{Color.RESET}        - Continue the conversation
{Color.BCYAN}choice <n>{Color.RESET}      - Choose a response
{Color.BWHITE}journal{Color.RESET}         - Review story journal"""
        elif self.state == Gstate.MARKET:
            return f"""{Color.BOLD}{Color.BYELLOW}Market Commands{Color.RESET}
{Color.BYELLOW}list{Color.RESET}             - Show items
{Color.BGREEN}buy <id>{Color.RESET}       - Buy item
{Color.BRED}sell <type> <id>{Color.RESET} - Sell item
{Color.BWHITE}back{Color.RESET}             - Leave market"""
        elif self.state == Gstate.QUEST:
            return f"""{Color.BOLD}{Color.BYELLOW}Quest Commands{Color.RESET}
{Color.BYELLOW}list{Color.RESET}            - Show quests
{Color.BGREEN}claim <id>{Color.RESET}     - Claim rewards
{Color.BWHITE}back{Color.RESET}            - Return to exploration"""
        return "Help not available for current state."
    def showjournal(self) -> str:
        if not self.player.journal:
            return "Your journal is empty."
        text = f"{Color.BOLD}{Color.BWHITE}Journal{Color.RESET}\n"
        for i, entry in enumerate(self.player.journal, 1):
            text += f"{i}. {entry}\n"
        return text
    def talk(self, who: str) -> str:
        who = who.lower()
        npcs_at_loc = {
            1: ['mara', 'vendor'],
            2: ['raider', 'scav'],
        }
        present = npcs_at_loc.get(self.player.loc, [])
        if who not in present:
            if present:
                return f"No one named '{who}' here. You see: {', '.join(present)}."
            return "You don't see anyone to talk to."
        if who == 'mara':
            if not self.story.active and 'met_mara_after' not in self.player.story_flags:
                self.player.story_flags['met_mara_after'] = True
                self.player.journal.append("Mara hinted Jax knows more than he says.")
                return (
                    "Mara leans against a pillar, rain ticking off the brim of her hood.\n"
                    "'Jax keeps his clinic past the scrapyard gates. If he stonewalls you, mention the debt.'"
                )
            else:
                return "Mara scans the crowd, always three steps ahead. 'Find Jax. Then we talk.'"
        if who == 'vendor':
            return (
                "The vendor's stall smells like solder and burnt coffee.\n"
                "'Filters are backordered. You want advice instead? Keep moving at night.'"
            )
        return "You chat a while, but learn nothing useful."
class Interface:
    def __init__(self):
        self.game = Game()
    def start(self):
        self.showintro()
        while self.game.running:
            try:
                if self.game.state == Gstate.MENU:
                    self.showmenu()
                prompt = self.getprompt()
                cmd = input(prompt).strip()
                if cmd:
                    result = self.game.proc(cmd)
                    if result:
                        print(f"\n{result}\n")
            except KeyboardInterrupt:
                print(f"\n{Color.BYELLOW}Game interrupted. Type 'quit' to exit.{Color.RESET}")
            except Exception as e:
                print(f"{Color.BRED}Error: {e}{Color.RESET}")
        print(f"{Color.BCYAN}Thanks for playing NORCO!{Color.RESET}")
    def showintro(self):
        print(f"""
{Color.BOLD}{Color.BRED}███╗   ██╗ ██████╗ ██████╗  ██████╗ ██████╗ 
████╗  ██║██╔═══██╗██╔══██╗██╔════╝██╔═══██╗
██╔██╗ ██║██║   ██║██████╔╝██║     ██║   ██║
██║╚██╗██║██║   ██║██╔══██╗██║     ██║   ██║
██║ ╚████║╚██████╔╝██║  ██║╚██████╗╚██████╔╝
╚═╝  ╚═══╝ ╚═════╝ ╚═╝  ╚═╝ ╚═════╝ ╚═════╝{Color.RESET}
{Color.BCYAN}Terminal Gaming Platform v{VERSION}{Color.RESET}
{Color.BWHITE}A text-based RPG adventure{Color.RESET}
{Color.BYELLOW}Features:{Color.RESET}
• Dynamic combat system with unique weapons
• Procedural environments and exploration  
• Crafting and market economy
• Quest system and character progression
• Save/load functionality
{Color.BGREEN}Type 'help' for commands anytime.{Color.RESET}
        """)
    def getprompt(self):
        if self.game.state == Gstate.MENU:
            return f"{Color.BMAG}NORCO{Color.RESET}> "
        elif self.game.player:
            pname = self.game.player.name
            level = self.game.player.level
            hp = self.game.player.health
            maxhp = self.game.player.maxh
            if self.game.state == Gstate.EXPLORE:
                return f"{Color.BCYAN}{pname}{Color.RESET}[{Color.BGREEN}L{level}{Color.RESET}|{Color.BRED}{hp}/{maxhp}{Color.RESET}]> "
            elif self.game.state == Gstate.COMBAT:
                return f"{Color.BCYAN}{pname}{Color.RESET}[{Color.BRED}COMBAT{Color.RESET}]> "
            elif self.game.state == Gstate.CRAFT:
                return f"{Color.BCYAN}{pname}{Color.RESET}[{Color.BYELLOW}CRAFT{Color.RESET}]> "
            elif self.game.state == Gstate.MARKET:
                return f"{Color.BCYAN}{pname}{Color.RESET}[{Color.BGREEN}MARKET{Color.RESET}]> "
            elif self.game.state == Gstate.QUEST:
                return f"{Color.BCYAN}{pname}{Color.RESET}[{Color.BMAG}QUEST{Color.RESET}]> "
        return f"{Color.BWHITE}>{Color.RESET} "
    def showmenu(self):
        saves = self.game.save.listsaves()
        print(f"{Color.BOLD}{Color.BWHITE}Main Menu{Color.RESET}")
        print(f"{Color.BCYAN}new <name>{Color.RESET} - Start new game")
        if saves:
            print(f"{Color.BGREEN}Recent saves:{Color.RESET}")
            for save in saves[:5]:
                print(f"  load {save}")
        print(f"{Color.BRED}quit{Color.RESET} - Exit game")
        print()
def main():
    interface = Interface()
    interface.start()
if __name__ == "__main__":
    main()