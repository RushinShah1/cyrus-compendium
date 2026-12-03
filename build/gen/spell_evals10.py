"""Cards for legacy printings whose remaster version has a different name and differs in play.

Reviewed with Rushin in batches from 3 December 2026. A legacy spell that works the same as its remaster version gets
no card and no list entry.
"""
from spell_evals_base import E


def n(name, ratings, grades, text):
    E[name] = (ratings, grades, '\n\n'.join(' '.join(p.split()) for p in text.strip().split('\n\n')))


def regrade(name, g):
    r, old, e = E[name]
    E[name] = (r, g + old[1:], e)


# ───────────────────────── cantrips ─────────────────────────
n('Acid Splash', '200000', 'D--', """As an acid cantrip on an attack roll, Acid Splash deals the least damage of any attack cantrip, starting at a single d6 and only gaining another every second rank. Through a Spellstrike it uses the Strike's roll as Gouging Claw and Ignition do, but it adds a little over half of what they add, and its persistent acid only appears on a critical hit. Its one use would be against an enemy with a weakness to acid, and Caustic Blast already covers that case while still dealing damage when the Strike misses.""")

n('Chill Touch', '402000', 'B--', """As a Fortitude-targeting cantrip, Chill Touch deals slightly more damage to living creatures than Frostbite or Void Warp, because it adds his Intelligence modifier to its dice. Its touch range is no drawback through a Spellstrike, since the Strike carries it to the end of his reach, and the save is still rolled when the Strike misses.

Unlike Void Warp, it also has an effect on undead. An undead creature takes no damage, but is off-guard for a round on a failed save, which lowers its AC against every ally attacking it and against his own Reactive Strike. It does nothing to constructs and cannot be cast at range, so Frostbite remains the more dependable Fortitude cantrip, and Chill Touch is one to prepare for a day when undead are expected.""")

n('Dancing Lights', '000002', 'D--', """Dancing Lights creates four torch-strength lights that he can send up to 120 feet away, but it only lasts while he sustains it, which costs an action every round in a fight and occupies him during exploration. Light has the same range, lasts until his next daily preparations with no upkeep, and allows four lights of its own, so Dancing Lights offers nothing beyond creating all four in one casting.""")

n('Ghost Sound', '000002', 'C--', """Ghost Sound creates a simple noise at a point within range, as loud as four people shouting, which makes it a way to draw attention from a distance. Figment produces the same kind of sound, can create an image as well, gives a bonus to Create a Diversion and is cast without any visible sign of spellcasting, whereas Ghost Sound has to be spoken aloud. The one advantage Ghost Sound holds is range, which grows to 60 feet at level 5 and 120 feet at level 9 while Figment stays at 30 feet, so it is only worth preparing for an infiltration where the noise has to come from far away.""")

n('Produce Flame', '300000', 'C--', """As a fire cantrip on an attack roll, Produce Flame is a weaker version of Ignition for Cyrus. Both deal the same fire damage at range, but Ignition's dice grow to d6s when it is cast in melee, which is always the case through a Spellstrike, while Produce Flame stays at d4s. That leaves it nearly a third behind Ignition on every Spellstrike with nothing gained in return, so there is no reason to learn it alongside Ignition.""")

n('Ray of Frost', '310000', 'B--', """As a cold cantrip on an attack roll, Ray of Frost deals the same damage as Frostbite, but through a Spellstrike it uses the Strike's roll, so it is as accurate as his weapon and doubles on a critical hit, while doing nothing on a miss, where Frostbite's Fortitude save is still rolled. The two therefore suit different enemies, with Ray of Frost being the better choice against a target he can hit reliably and Frostbite against one whose AC is the obstacle. Its 120-foot range is also the longest of any attack cantrip he can learn, which gives him something to cast at an enemy far out of reach, and a critical hit reduces the target's Speed for a round.""")

n('Telekinetic Hand', '000003', 'B--', """Telekinetic Hand moves a small object from a safe distance, such as a key on a hook, a lever or a suspicious box, and it can lift the object in any direction, which a pole or a careful ally cannot always do. It has no use in a fight, but it is useful often enough during exploration and infiltration to be worth a cantrip slot on a day spent outside combat.""")
