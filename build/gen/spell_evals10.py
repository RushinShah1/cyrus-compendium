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

# ───────────────────────── rank 1 ─────────────────────────
n('Floating Disk', '000002', 'DDD', """Floating Disk carries 5 Bulk of cargo behind him for 8 hours, as Carryall does, but it cannot be directed. Carryall's platform can be sent ahead, told to wait or called back, and it holds until he is 60 feet away where Floating Disk ends at 30 feet. That makes Floating Disk the weaker of two spells that were already only a convenience for moving treasure.""")

n('Ray of Enfeeblement', '004000', 'BDD', """As a Fortitude-targeting debuff, Ray of Enfeeblement suits a Spellstrike better than it suits an ordinary cast. The spell needs an attack roll before the target makes its save, which for most casters means two chances to fail, but through a Spellstrike the Strike's roll takes the place of the spell attack, so it is as accurate as his weapon and gains from Sure Strike. When the Strike hits, the target is enfeebled 1 for a full minute even on a successful save, where Enfeeble's effect on a successful save ends at the start of his next turn, and a critical hit makes the save's result one step worse.

This makes it the stronger of the two against a single powerful enemy that relies on Strength, which is likely to succeed at its save against his spell DC but still has its attacks and damage reduced for the rest of the fight. Enfeeble remains the choice when the Strike is unlikely to land, since its save is rolled even on a miss, while Ray of Enfeeblement does nothing unless the Strike hits.""")

n('Disguise Magic', '000003', 'CBD', """As a counter to magical detection, Disguise Magic does one job that nothing else on his list does in its place. It hides the aura of a magic item or an active spell from detect magic and read aura until his next daily preparations, or makes it register as something ordinary, and from rank 2 it covers everything a creature carries and every spell on it. That matters on the occasions when Cyrus has to bring Aspera or an active spell past a search or a watchful spellcaster, which fits the way he approaches infiltration and negotiation.

Those occasions are usually known in advance and the spell takes a minute to cast, so a scroll serves better than a prepared slot, with a rank-2 scroll covering his whole person at once. A caster using a detection spell of a higher rank can still attempt to see through it, which makes a higher-rank scroll worth its cost against capable opposition.""")

n('Magic Aura', '000002', 'CCD', """Magic Aura disguises the magical aura of a single object he touches, which Disguise Magic does at range, for spell effects as well, and for everything on a creature two ranks earlier. A detection spell of the same rank is also enough to see through it, where Disguise Magic needs a higher one. Its one distinct use is making an ordinary object register as a magic item, which could support a deception, so it is worth a scroll only for a plan built around a false item.""")

# ───────────────────────── rank 2 ─────────────────────────
n('Flaming Sphere', '300000', 'CDD', """As a sustained fire spell, Flaming Sphere shares Floating Flame's weakness for Cyrus, in that its damage after the first round depends on an action spent sustaining it, and that is the action he needs to recharge his Spellstrike. It is the easier of the two to keep on a moving enemy, because each round it can be placed in any square within 30 feet of him where Floating Flame travels only 10 feet. Against that, it burns one square at a time and a creature that succeeds at its save takes no damage, where Floating Flame can pass through several creatures and still deals half. For a character with no spare action each round neither earns a slot, and Flaming Sphere is the weaker of the two when saves are likely to succeed against his spell DC.""")

n('Glitterdust', '002003', 'CCD', """As an answer to invisible enemies, Glitterdust does the main job of Revealing Light, negating invisibility in a 10-foot burst at 120 feet even on a successful save. It is weaker in the two ways that come up most often. It dazzles only on a failed save, where Revealing Light dazzles on a success too, and it does nothing about concealment from other sources such as fog or a Blur spell. Its one advantage is blinding a creature for a round on a critical failure, which is too rare to choose it for, so there is no reason to carry it in place of Revealing Light.""")
