import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Resilient Sphere', '040300', 'CCC',
  """Cyrus creates an immobile sphere of force for a minute around a Large or smaller creature within 30 feet, trapping or protecting it; the sphere has AC 5, Hardness 10 and 40 Hit Points. An unwilling target collapses it on a critical success and reduces it to 10 Hit Points on a success.""",
  """Resilient Sphere can take an enemy out of a fight until it breaks free, or shelter an ally from everything around them, and it can go into a Spellstrike since it uses a Reflex save. At rank 4 it works as Containment does. It gains nothing from a higher slot, though, so its 40 Hit Points soon become easy for strong enemies to break, and it cannot hold anything larger than Large. Containment does the same job and keeps pace with his slots."""),

c('Rigid Form', '000200', 'CDD',
  """With one action, Cyrus gains protection against harmful polymorph effects for a minute: whenever one targets him, he can use his reaction to attempt to counteract it. At rank 6 it lasts 10 minutes.""",
  """Rigid Form protects Cyrus from being turned into a toad, a statue or anything else by an enemy caster, which is a fight-ending threat when it comes. It costs his reaction when it works, and it matters only against an enemy known to use such spells. It is worth a slot on that day and not otherwise."""),

c('Rope Trick', '000003', 'CBB',
  """Over 10 minutes, a rope of 5 to 30 feet rises into the air and opens a hidden extradimensional space at its top for 8 hours, which holds up to eight Medium creatures and their gear. The rope cannot be hidden, and if it is detached or the space overfilled, the space collapses over a few rounds, setting everyone down safely.""",
  """Rope Trick gives the whole group a safe place to rest in a dungeon or in hostile country, out of reach of wandering monsters and hidden from sight. The rope itself shows where they are to anyone who finds it, so it works best somewhere enemies are unlikely to look. It is cast at the end of a day, so a scroll or wand is the right way to carry it."""),

c('Shadow Strike', '400010', 'DDD',
  """Over three actions, a tendril of darkness makes a ranged spell attack against a creature within 30 feet, dealing 5d10 void damage and pulling it 10 feet toward Cyrus on a hit, or double damage and 20 feet on a critical hit. Each rank adds 1d10.""",
  """Shadow Strike takes three actions, so it cannot go into a Spellstrike and uses his spell attack modifier rather than Aspera's. Its void damage does nothing to undead or constructs, and pulling a target toward a reach fighter is rarely what he wants. A Spellstrike with an attack spell does more for two actions.""",
  change='Three actions for a void attack with his spell attack modifier, which cannot go into a Spellstrike, is a poor trade.'),

c('Sliding Blocks', '010002', 'CCD',
  """Over three actions, Cyrus conjures up to six levitating 5-foot stone cubes within 120 feet for as long as he sustains the spell, up to 10 minutes. Each time he sustains it, he can move two cubes 10 feet in any direction; each cube has AC 10, Hardness 10 and 40 Hit Points.""",
  """Sliding Blocks builds steps, bridges, barricades or a raised platform out of floating stone, and moves them as the situation changes. It is a flexible answer to an obstacle outside a fight, but it is slow to set up and to move, and in a fight the sustaining costs the action he needs for recharging. A scroll covers it."""),

c('Soft Landing', '000102', 'CCD',
  """For a minute, a cylinder 60 feet in radius and 20 feet tall, at a point within a mile that Cyrus can see, catches anything falling into it and sets it down harmlessly from any height. He can cast it while falling.""",
  """Soft Landing saves a whole group from a long fall, such as a collapsing bridge or a fall from a flying mount, as long as Cyrus has the actions to cast it while falling. Gentle Landing is a reaction from rank 1 and protects several creatures, which covers most falls more cheaply. Soft Landing is a backup for very large groups or heavy objects."""),

c('Stifling Stillness', '242000', 'BDD',
  """For a minute, the air in a 20-foot burst within 120 feet becomes still and heavy, making the area difficult terrain. Each breathing creature in the area that is not holding its breath must spend an action on its turn straining to breathe, taking 3d6 poison damage with a basic Fortitude save and becoming fatigued; every second rank adds 3d6.""",
  """Stifling Stillness costs every breathing creature in a large area an action each turn for as long as it stays there, along with poison damage and fatigue, unless it holds its breath. Holding its breath is no escape for a spellcaster, since speaking uses up its air, and a creature that attacks loses air quickly. With difficult terrain slowing their exit, enemies caught in it lose much of their next turn or two.

It affects allies the same way, the burst is too large for Expansive Spellstrike, and creatures that do not breathe, such as undead and constructs, ignore it. Cast at a group before the two sides meet, it is a strong control spell for two actions and no upkeep.""",
  change='It costs every breathing creature in the area an action each turn and fatigues it, which is strong group control.'),

c('Sudden Swarm', '200000', 'DDD',
  """For as long as Cyrus sustains it, up to a minute, his familiar within 30 feet divides into a Large swarm with resistances to piercing and slashing, weakness to area damage and immunity to being grappled, prone or restrained, and it is left at 1 Hit Point if destroyed. Once a turn it can bite everything in its space for 3d6 damage with a basic Reflex save; each rank adds 1d6.""",
  """Sudden Swarm turns the familiar Cyrus gains at level 9 into a weak area attacker that he must sustain every round, costing the action he needs for recharging his Spellstrike. Its damage is low for rank 4, and it puts the familiar in the middle of the fight. It is not worth a slot."""),

c("Trickster's Feathers", '000003', 'DDD',
  """A mythic spell that costs a Mythic Point: Cyrus conjures four feathers that last a day, each linked to a disguise he chooses when he first wears it, changing his appearance, voice and scent. Setting each disguise counts as preparing to Impersonate, at mythic proficiency.""",
  """Trickster's Feathers requires a Mythic Point to cast, which only a mythic character has, and Cyrus is not one. Illusory Disguise provides his disguises instead."""),

c('Umbral Graft', '000201', 'DDD',
  """For 3 rounds, Cyrus can use the Steal action against a creature within his reach to take a random spell affecting it that has a target, either gaining it himself or storing it to give to an ally. Whether he takes it depends on his Thievery result and, against higher-rank spells, a counteract check.""",
  """Umbral Graft could strip a buff from an enemy and turn it to his side's advantage, but it depends on a Thievery check to Steal within reach during a fight, picks the spell at random, and many enemies have no such spells on them. It is too uncertain to be worth a slot.""",
  change='It depends on a Thievery check to Steal within reach and takes a random spell, which is too uncertain to be worth a slot.'),
]
