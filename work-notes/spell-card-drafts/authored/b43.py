import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Force Cage', '040000', 'BDD',
  """Over three actions, Cyrus creates an invisible 20-foot cube of force bars within 30 feet for as long as he sustains the spell, up to a minute. Creatures in the area that fail a Reflex save are trapped inside, those that succeed are pushed out, and the cage has Hardness 20 and 40 Hit Points, ignores counteracting of its rank or lower, and is destroyed by any disintegrate.""",
  """Force Cage works as Lifewood Cage does: it can lock a group of enemies out of a fight for as long as Cyrus keeps it up, while spells and breath weapons still pass through the bars, so allies can attack the prisoners with magic. It takes a whole turn, cannot go into a Spellstrike, and needs an action every round to sustain. Unlike Lifewood Cage, its bars resist dispelling and have no weakness to void damage, but any disintegrate destroys them."""),

c('Inexhaustible Cynicism', '242000', 'ACD',
  """Up to five creatures within 30 feet attempt Will saves and are gripped by doubt for a round on a success, a minute on a failure or an hour on a critical failure. While affected, a creature treats no one as an ally, refuses effects that need a willing target, believes nothing it is told, distrusts its own knowledge, and takes 6d6 mental damage at the end of each turn unless it spent an action trying to disbelieve its surroundings.""",
  """Inexhaustible Cynicism forces up to five enemies to choose every turn between wasting an action and taking heavy mental damage, and it does so for a round even on a successful save. On a failure that choice lasts a minute, and the enemies also stop helping or healing each other. It has no incapacitation trait, so it works on powerful enemies as well.

It reaches only 30 feet, so it is cast directly rather than through a Spellstrike, which would affect only the Strike's target. Creatures immune to mental or emotion effects ignore it. Against a group of thinking enemies it is one of the best uses of a rank-7 slot.""",
  change='It makes up to five enemies lose an action or take heavy damage every turn, for a round even on a success, without the incapacitation trait.'),

c('Infinitesimal Collapse Field', '042000', 'BDD',
  """Over three actions, Cyrus warps space in a 30-foot emanation around himself for as long as he sustains the spell, up to a minute. The first time an enemy enters or starts its turn there, it attempts a Fortitude save: on a success it is encumbered while in the area, on a failure also slowed 1, and on a critical failure it also cannot use reactions there.""",
  """Infinitesimal Collapse Field surrounds Cyrus with an aura that affects only enemies and moves with him, leaving every enemy that fights near him encumbered even on a successful save, which makes it clumsy and slower, and slowed on a failure. For a fighter who stands among his enemies, that lowers their AC and costs many of them an action every turn.

It takes a whole turn to cast and an action every round to keep, which is the action he needs for recharging his Spellstrike, so it halves how often he can Spellstrike. Against a large group pressing in on him the trade is worth making.""",
  change='It encumbers enemies near him even on a successful save and slows those that fail, affecting only enemies and moving with him.'),

c('Pollen Pods', '402001', 'BCD',
  """Cyrus grows four wooden bulbs in unoccupied squares within 100 feet, each at least 20 feet from the others, which last 12 hours. A bulb bursts when a creature moves next to it or when it is touched or damaged (AC 5), dealing 8d8 poison damage in a 15-foot emanation with a Fortitude save, dazzling on a success and also stupefying on a failure; each rank adds 2d8.""",
  """Pollen Pods can be set off by striking a bulb, which has AC 5, so Cyrus can plant a bulb in an empty square among his enemies and burst it with a single Strike from Aspera, catching everything within 15 feet. With four bulbs, that is several turns of area damage for one two-action casting, and the bulbs also guard a camp for twelve hours.

The bursts affect allies in their area, so he must choose where and when to trigger them, and creatures immune to poison are unaffected. It is a versatile choice for a rank-7 slot.""",
  change='Cyrus can burst the bulbs himself by striking them, which turns them into area damage on demand rather than traps that wait for enemies.'),

c('Shadow Form', '000300', 'CDD',
  """For a minute, Cyrus becomes a flat creature of living shadow: immune to precision damage, with resistance 10 to void and to non-magical physical damage but weakness 5 to light. He can Squeeze at full speed through any gap a foot wide, and his shadow spells deal extra damage; at rank 9 the resistance and weakness increase.""",
  """Shadow Form protects Cyrus well against beasts and other creatures whose attacks are not magical, and lets him slip through narrow gaps. Many enemies at the levels he can cast it have magical weapons or attacks, which ignore the resistance, and its weakness to light is a real risk. It is a narrow defensive choice."""),

c('All is One, One is All', '000330', 'CCD',
  """Over three actions, Cyrus melds himself and up to 10 willing living allies within 60 feet together for an instant and separates them again, swapping any of their positions and redistributing their Hit Points among them as he chooses, within each creature's maximum.""",
  """All is One, One is All can save a dying ally by sharing out the group's Hit Points and swap allies into better positions, all at once. It heals no one overall and takes a whole turn, so it is an emergency measure for a fight that has gone wrong. A scroll for that emergency is the best way to carry it."""),

c('Amalgamizing Leap', '030030', 'CDD',
  """Cyrus teleports himself and a creature within 60 feet to a space he chooses, and the target attempts a Fortitude save. On a success they arrive fused, the target enfeebled 1 and Cyrus with 20 temporary Hit Points; on a failure the target is absorbed into him until the end of his next turn, unable to act, while he gains 40 temporary Hit Points, its Speeds and senses and 5 feet of reach. It has the incapacitation trait.""",
  """Amalgamizing Leap can take an enemy out of the fight for a round while giving Cyrus temporary Hit Points and extra reach, and the absorbed creature cannot be helped by its allies. The incapacitation trait makes it unreliable against enemies of more than twice its rank, a critical success simply teleports him away, and the target returns a round later. It is a narrow choice for a rank-8 slot."""),

c('Antimagic Field', '000002', 'DDD',
  """Over three actions, Cyrus creates a 10-foot emanation around himself, sustained for up to a minute, in which no spells of its rank or lower can be cast or take effect and magic items stop working. Higher-rank spells overcome it.""",
  """Antimagic Field shuts down Cyrus's own spells, Spellstrike, Arcane Cascade and the runes on Aspera along with the enemy's magic, because it surrounds him. It could stop a spellcaster standing beside him, but it leaves him fighting with a plain polearm. It works against everything his fighting depends on.""",
  change='It suppresses Cyrus\'s own spells, Spellstrike and Aspera\'s runes, so it cripples him more than most enemies.'),

c('Burning Blossoms', '320000', 'CDD',
  """Over three actions, an intangible tree of burning blossoms grows within 120 feet for a minute, its branches covering a 30-foot radius. Creatures ending their turn under the branches take 6d6 fire damage, and every enemy that can see the tree attempts Will saves each turn, becoming fascinated and drawn toward it on a failure; each rank adds 1d6.""",
  """Burning Blossoms lures enemies into a burning area and keeps them there, which can pull a group away from Cyrus's allies. It takes a whole turn to cast, its damage is modest for rank 8, and fascination ends as soon as anyone attacks a fascinated enemy, which his allies will do. It suits a caster who stands back rather than a magus."""),

c('Clockwork Devotion', '500000', 'CDD',
  """Over three actions, a battalion of clockwork soldiers appears within 100 feet until the end of Cyrus's next turn. On arrival it deals 4d10 slashing damage to enemies in or within 15 feet of its space, and when it departs it explodes for 4d8 slashing and 4d8 fire damage in a 30-foot emanation, all with basic Reflex saves.""",
  """Clockwork Devotion is not a minion that needs commanding: it strikes twice over two turns. The arrival affects only enemies, but the departing explosion catches everything in a large area, allies included, so the soldiers must be placed away from his side. Its damage is moderate for rank 8, and it takes a whole turn to cast, so it cannot go into a Spellstrike.""",
  change='It deals area damage twice over two turns rather than summoning a minion that needs an action every turn.'),
]
