import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Demon Form', '200000', 'DDD',
  """Cyrus transforms into a demon battle form for a minute, such as an abrikandilu, brimorak, kithangian or vloriak, with hands, temporary Hit Points, darkvision and the form's attacks, gaining the demon, fiend and unholy traits and weaknesses to cold iron and holy damage.""",
  """Demon Form is a battle form, so while it lasts Cyrus cannot use Aspera, Spellstrike or Arcane Cascade. Its fixed attack bonus falls behind his own at the levels he could cast it, and its weaknesses are a liability. It has no place in his plan."""),

c('Devil Form', '200000', 'DDD',
  """Cyrus transforms into a devil battle form for a minute, such as a coarti, levaloch, sarglagon or vordine, with hands, physical and fire resistance, darkvision and the form's attacks, gaining the devil, fiend and unholy traits and a weakness to holy damage.""",
  """Devil Form is a battle form, so while it lasts Cyrus cannot use Aspera, Spellstrike or Arcane Cascade. Its resistances are welcome, but its fixed attack bonus falls behind his own and he loses everything his fighting relies on. It has no place in his plan."""),

c('Doom Mark', '202000', 'CDD',
  """For a minute, when Cyrus casts the spell and the first time he sustains it each turn, he makes a ranged spell attack against a creature within 60 feet for 6d8 void damage, marking it so that it is enfeebled 1 and stupefied 1. When a marked creature drops to 0 Hit Points, every other marked creature is off-guard and clumsy 1 for a round; each rank adds 1d8.""",
  """Doom Mark's first attack is part of the casting, so it can go into a Spellstrike, and the mark weakens the target's attacks and spells for the rest of the minute. The void damage is low for rank 6 and does nothing to undead or constructs, marking further enemies costs the action he needs for recharging, and the penalties are small. It is a modest use of a rank-6 slot."""),

c('Dragon Form', '300030', 'DDD',
  """Cyrus transforms into a Large dragon battle form for a minute, with hands, a fly Speed of 100 feet, darkvision, resistance to its breath's damage type, jaws, claws and tail, and a breath weapon dealing 10d6 damage in a cone or line. At rank 8 the form is Huge and stronger.""",
  """Dragon Form is a battle form, so while it lasts Cyrus cannot use Aspera, Spellstrike or Arcane Cascade. Its flight and breath weapon are impressive, but Fly gives him flight while keeping his own fighting, and his own attacks outclass the form's at the levels he could cast it. It has no place in his plan."""),

c('Earth and Sky', '640020', 'SAB',
  """Standing on solid ground, Cyrus erupts upward up to 100 feet and then floats safely down. Every other creature within 20 feet attempts a Fortitude save: on a success it is launched as high and then falls, on a failure it also cannot arrest its fall, and on a critical failure it takes double falling damage.""",
  """Earth and Sky throws every creature around Cyrus up to 100 feet into the air, and anything without the means to fly or arrest its fall takes heavy falling damage and lands prone, even on a successful save. Against a group surrounding him that is a devastating amount of damage for two actions, and it suits a turn in which he has teleported into the middle of a group with Dimensional Assault.

It affects allies within 20 feet just as hard, so it can only be used when they are clear of him, and it leaves him high above the fight until he drifts down or teleports back with Dimensional Assault.

Its damage is well above what other spells of its rank deal, so Alex should be asked whether he allows it as written, or would prefer to raise its rank, for example to 7, to match its power.""",
  change='It deals heavy falling damage and knocks prone every creature within 20 feet that cannot fly, even on a successful save.',
  ruling='Ask Alex whether he allows it as written or would raise its rank, for example to 7, to match its power.'),

c('Elemental Confluence', '311000', 'DDD',
  """Over three actions, Cyrus conjures a storm of six kinds of elementals in a 20-foot burst within 60 feet for as long as he sustains the spell, up to a minute; it has AC 28 and 120 Hit Points and conceals creatures inside it and outside it from each other. Each time he casts or sustains it, it moves 20 feet and two kinds of elemental act, dealing electricity, fire, slashing or water damage, hardening it, or creating difficult terrain.""",
  """Elemental Confluence is not a minion spell, but its cost is the same for Cyrus: a whole turn to cast and an action every round to direct it, which is the action he needs for recharging his Spellstrike. Each round's damage is modest for rank 6, and its concealment hampers his own side. It suits a caster who stands back rather than a magus."""),

c('Flesh to Stone', '040000', 'BDD',
  """A creature of flesh within 120 feet attempts a Fortitude save. A success slows it for a round, while a failure slows it and makes it save at the end of each turn, with the incapacitation trait, growing more slowed on failures and less on successes until it is petrified or recovers; a critical failure starts it at slowed 2.""",
  """Flesh to Stone works as Petrify does: it slows its target even on a successful save and, on a failure, threatens to turn it to stone over a few rounds, while costing it actions throughout. It targets Fortitude and can go into a Spellstrike. The incapacitation trait on the later saves makes petrification unlikely against an enemy of more than twice its rank, and unlike Petrify it affects only creatures of flesh."""),

c('Halcyon Infusion', '000101', 'DDD',
  """Over 10 minutes, Cyrus lets a willing creature of lower level than himself cast one of his prepared spells of rank 1, or of rank 2 or 3 for targets of level 3 or 5, once a day as an innate spell, as long as he keeps the slot empty each day. Higher ranks allow higher-rank spells for higher-level targets.""",
  """Halcyon Infusion can only target a creature of lower level than Cyrus, which rules out his allies, who share his level. It could arm a hireling or a ward with a useful spell, at the cost of a rank-6 slot and a low slot held empty each day. It has little use for him.""",
  change='It can only target a creature of lower level than Cyrus, which rules out his allies.'),

c('Incarnate Wild Rose', '444000', 'BDD',
  """Over three actions, a giant rose appears within 100 feet until the end of Cyrus's next turn. On arrival every enemy within 30 feet of it takes 3d12 piercing damage with a Reflex save and is grabbed on a failure or restrained on a critical failure; when it departs, those still held take persistent poison damage and a cloud of pollen in a 20-foot burst within 60 feet enfeebles living creatures that fail a Fortitude save. Every second rank adds 1d12 and 1d6.""",
  """Incarnate Wild Rose affects only enemies on its arrival, across a very large area, and holds those that fail their Reflex save in its vines until the end of Cyrus's next turn. A grabbed enemy is off-guard, so his next Spellstrike gains Laughing Shadow's extra damage, and it cannot move away. When the rose departs, its pollen leaves a group enfeebled 2, which cuts their attacks and damage for a minute on a failed save.

It takes a whole turn to cast, so it cannot go into a Spellstrike, and the pollen burst catches any allies placed in it. Against a large group of enemies it is a strong opening for a rank-6 slot.""",
  change='It damages and grabs every enemy around the rose and then enfeebles a group, a strong opening against several enemies.'),

c("Patron's Protector", '200030', 'DDD',
  """Over three actions, Cyrus fills his familiar within 30 feet with power for as long as he sustains the spell, up to a minute, making it Large with AC 28 and 20 temporary Hit Points, and leaving it at 1 Hit Point rather than dead if destroyed. Once a turn it can body-check a creature for 4d10 bludgeoning damage and knock it back, or shove an ally 20 feet out of danger with +2 to AC.""",
  """Patron's Protector turns the familiar Cyrus gains at level 9 into a bodyguard, but it takes a whole turn to cast and an action every round to keep, which is the action he needs for recharging his Spellstrike. Its attack pushes enemies out of his reach, which works against him. It is not worth a slot."""),
]
