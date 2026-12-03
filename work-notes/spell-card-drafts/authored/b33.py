import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Channel Arrogance', '320000', 'CDD',
  """A creature within 30 feet takes 5d10 mental damage with a Will save. On a success it takes half and is fascinated with Cyrus for a round; on a failure it takes full damage, is fascinated for a round and must succeed at a DC 5 flat check to cast spells or use auditory actions; a critical failure doubles the damage and extends the effect to a minute. Cast with one action instead of three, the target's result is one degree better; each rank adds 1d10.""",
  """Channel Arrogance's full version takes three actions, so it cannot go into a Spellstrike, and the one-action version that can improves every save by a degree, which leaves little damage and no effect on most results. At full strength it deals fair mental damage and briefly hampers a caster, but fascination ends as soon as anyone attacks the target, and mindless creatures are immune. It does not fit Cyrus's turns."""),

c('Chromatic Armor', '002200', 'CDD',
  """For a minute, a willing creature Cyrus touches is wrapped in armour of coloured light that gives resistance 5 to two random damage types, or three if he spends three actions, from fire, acid, electricity, poison, sonic, mental and force. Adjacent creatures that attack it must succeed at a Will save or be dazzled until the end of their next turn; every third rank adds 5 to the resistances.""",
  """Chromatic Armor protects someone who fights at the front by dazzling the enemies who strike at them from beside them, and it adds resistances. The resistances are chosen by the dice, so they may not match the damage the enemy deals, and attackers using reach are not affected. It costs two or three actions for an uncertain benefit, so it is rarely the best use of a rank-4 slot."""),

c('Cinder Swarm', '410000', 'BDD',
  """A swarm of fiery insects surrounds a creature within 60 feet in a 5-foot aura for as long as Cyrus sustains the spell, up to a minute, affecting the target and enemies in the aura when cast and the first time he sustains it each round. Fire ants deal 3d6 piercing and 2d6 persistent fire damage with a basic Reflex save and move those that fail 5 feet in a direction he chooses; fireflies deal 3d6 fire damage with a Fortitude save, dazzling on a success and blinding for a round on a failure, with the incapacitation trait. Each rank adds 2d6.""",
  """Cinder Swarm can go into a Spellstrike, and either version does real work. The fire ants deal solid damage with persistent fire and push a failing target in the direction Cyrus chooses, such as into a flank or away from an ally, while the fireflies dazzle the target even on a success and blind it for a round on a failure. Enemies standing beside the target are affected too.

Repeating the effect each round costs the action he needs for recharging his Spellstrike, so he will usually let it lapse after the first round unless the target is worth it. The fireflies' blinding has the incapacitation trait, so it rarely works on enemies of a higher level. It is a good attack for a rank-4 slot.""",
  change='It does solid damage with persistent fire and forced movement, or dazzles and blinds, and it works through Spellstrike.'),

c('Cloud Current', '000002', 'DDD',
  """Over a minute, Cyrus creates a cloud 30 feet wide and up to 10 miles long, at least 100 feet above the ground, for an hour, with a current that doubles the travel Speed of fliers moving along it. Higher ranks make it longer, longer-lasting and faster.""",
  """Cloud Current speeds long journeys for a group that can already fly, which the group can do only with other magic. It is too narrow a travel aid to be worth a slot or an item."""),

c('Compel True Name', '030003', 'CCD',
  """Cyrus gives a command to a creature within 30 feet whose true name he knows. On a failed Will save it obeys for 10 minutes or until the task is done, or for 8 hours on a critical failure, but a success teaches it part of his own true name and a critical success all of it.""",
  """Compel True Name can make a powerful named creature, such as a fiend or a fey lord, carry out an order, which can resolve an encounter outright. It needs the creature's true name, which is rarely known, and a successful save gives the target power over Cyrus in return. It is a spell for the occasion when a true name has been found, and a scroll covers that."""),

c('Coral Eruption', '430000', 'CDD',
  """Over three actions, sharp coral erupts in two separate 10-foot bursts within 120 feet, or three if all are underwater, dealing 6d6 piercing damage with a basic Reflex save and bleed on a critical failure. For a minute the areas are difficult and hazardous terrain that deal 3 piercing damage for each square entered; every second rank adds 3d6 and 1 to the terrain damage.""",
  """Coral Eruption damages two groups at once and leaves both areas dangerous to cross for a minute. It takes a whole turn to cast, so it cannot go into a Spellstrike, its damage is moderate for rank 4, and the terrain hampers Cyrus and his allies as well. It suits a caster who stands back more than a magus."""),

c('Crystallized Vapors', '230000', 'CDD',
  """For a minute, icy pellets fill a 15-foot emanation around Cyrus, making it difficult terrain for everyone but him. When he casts it, and the first time he sustains it each round, he can make a ranged spell attack against a creature within 30 feet for 1d12 cold and 1d12 bludgeoning damage; every third rank adds 1d12 of each.""",
  """Crystallized Vapors surrounds Cyrus with difficult terrain that he alone ignores, so enemies trying to close on him or slip away from his reach spend extra movement while inside Aspera's reach, and the emanation lasts the full minute without sustaining. Its ice attack is part of the casting, so the spell can go into a Spellstrike. The ice deals little damage, sustaining for more ice costs the action he needs for recharging, and the terrain also slows any ally who comes to flank with him. It is a narrow choice."""),

c('Detect Creator', '000002', 'DCD',
  """Over 10 minutes, Cyrus examines the remains of a destroyed undead creature and, for as long as he sustains the spell, senses the direction to its creator if it is within a mile, until he comes within 100 feet. Lead or running water blocks it, and it fails if the undead had no specific creator.""",
  """Detect Creator can lead the group from a destroyed undead to the necromancer or vampire who made it, which is a strong lead in the right investigation. It does nothing else, so a scroll bought for such a hunt is the right way to have it."""),

c('Detect Scrying', '000002', 'CCC',
  """For an hour, Cyrus detects scrying effects within 30 feet of him, and if the spell's rank is higher than a scrying effect's, he glimpses the scryer and learns roughly how far away it is and in which direction. At rank 6 it lasts until his next daily preparations.""",
  """Detect Scrying tells the group when they are being watched by magic and, against weaker scrying, who is watching. That matters when they are being hunted by a powerful enemy, and not otherwise. A wand used each morning, heightened to rank 6 for a whole day, is the best way to have it."""),

c('Elemental Sense', '000002', 'CCC',
  """For 10 minutes, Cyrus gains one elemental sense: echolocation underwater, sensing heat, sensing metal and north, seeing invisible creatures as concealed, tremorsense, or sensing wood. At rank 6 it lasts 8 hours and he can switch senses with a minute's effort.""",
  """Elemental Sense offers several minor senses, the most useful being the ability to see invisible creatures, which See the Unseen does better from a lower rank. The rest are narrow. The rank-6 version can serve as an all-day sense from a wand, but it is not worth a slot."""),
]
