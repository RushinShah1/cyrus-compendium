import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Desperate Repair', '000100', 'DDD',
  """A reaction when a shield within 60 feet would be reduced to 0 Hit Points: the shield stays at 1 Hit Point instead of being destroyed. It cannot be saved this way again until it is repaired and the caster's next daily preparations.""",
  """Desperate Repair saves an ally's valuable shield from destruction, which matters for an ally who has invested in a sturdy magic shield. It costs Cyrus his reaction and a rank-5 slot held for the purpose, and he carries no shield himself. It is not worth a slot."""),

c('Diadem of Divine Radiance', '302000', 'DDD',
  """A mythic spell that costs a Mythic Point: for a minute Cyrus wears a diadem of light and, when he casts and sustains it, throws a disc that makes a ranged spell attack at mythic proficiency for 4d8 spirit damage, 1d4 persistent spirit damage and dazzled. The disc also tries to counteract magical darkness; every second rank adds 2d8 and 1d4.""",
  """Diadem of Divine Radiance requires a Mythic Point, which only a mythic character has, and Cyrus is not one. Even with one, its attacks cost the action he needs for recharging his Spellstrike. It has no place in his spellbook."""),

c('Elemental Form', '200030', 'DDD',
  """Cyrus transforms into a Medium elemental battle form of air, earth, fire, metal, water or wood for a minute, with darkvision, temporary Hit Points, the element's movement and attacks, and hands for manipulate actions. Higher ranks make the form larger and its attacks stronger.""",
  """Elemental Form is a battle form, so while it lasts Cyrus cannot use Aspera, Spellstrike or Arcane Cascade. Its fixed attack bonus falls behind his own, and the air form's flight is available to him without giving up his fighting through Fly. It has no place in his plan."""),

c('Ember Doppelgänger', '300000', 'CDD',
  """Over three actions, Cyrus summons a fiery duplicate within 30 feet for as long as he sustains the spell, up to a minute, with AC 10 and 50 Hit Points. When he casts it and the first time he sustains it each turn, it Strides 30 feet and blasts a 10-foot burst within 30 feet for 6d6 fire damage with a basic Reflex save; each rank adds 10 Hit Points and 1d6.""",
  """Ember Doppelgänger gives Cyrus a mobile fire blast every round and a decoy that enemies may attack instead of him. It takes a whole turn to cast and an action every round to keep, which is the action he needs for recharging his Spellstrike, and its damage is moderate for rank 5. It suits a caster who stands back rather than a magus."""),

c('Engrave Memory', '000002', 'DDD',
  """Over a minute, Cyrus stores up to 10 minutes of his memories in a stone of at least 1 Bulk, marked with a symbol hinting at a command word. Any creature that speaks the word receives the memories perfectly for a day as the stone crumbles, with any benefit at the GM's discretion.""",
  """Engrave Memory passes a detailed memory to someone else, such as the layout of a building or a conversation overheard, which could brief an ally or a contact. A written report does most of the same, so it is not worth a slot or an item."""),

c('Entwined Roots', '000400', 'BBB',
  """Over a minute, roots wrap up to five willing living creatures in a 20-foot burst for 10 minutes, giving each resistance 5 to bludgeoning and piercing damage. Missed ranged attacks against them are caught by the roots; the resistance rises to 10 at rank 7 and 15 at rank 9.""",
  """Entwined Roots protects the whole group at once for ten minutes against two of the commonest damage types, which adds up to a great deal of prevented damage over a fight. It takes a minute to cast, so it has to be used before a fight the group can see coming, such as before opening a door or springing an ambush. That makes a scroll or wand as good as a slot, and it is worth carrying in one form or another.""",
  change='It gives resistance to bludgeoning and piercing damage to five allies for a whole fight, which is a strong group defence.'),

c('False Vision', '000002', 'CCC',
  """Over 10 minutes, Cyrus covers a 100-foot burst with an illusion that shows scrying spells whatever he wishes until his next daily preparations, and he can sustain it to change the scene. A scryer using a higher-rank spell can try to disbelieve it, but even then learns nothing true.""",
  """False Vision hides a camp, a hideout or a meeting from enemies who spy with magic, and can feed them a false scene. That matters only when the group knows it is being watched, and then a scroll or wand used for the day is enough."""),

c("Fire's Pathway", '000002', 'CCD',
  """Over a minute, Cyrus steps into a fire large enough to hold him and teleports to any other such fire within 5 miles, learning where those fires are. Higher ranks extend the range up to anywhere on the planet; he travels alone.""",
  """Fire's Pathway lets Cyrus travel or escape alone through large fires, which depends on suitable fires being where he needs them. It cannot bring his allies, so it does not help the group travel. A scroll for a planned solo journey is the most it deserves."""),

c('Flame Dancer', '000100', 'DDD',
  """For a minute, a willing creature within 60 feet has its unarmed Strikes deal an extra 2d6 fire damage, with persistent fire on a critical hit, and can Demoralize with Performance instead of Intimidation. At rank 7 the damage increases and a critical Demoralize makes the target flee.""",
  """Flame Dancer improves only unarmed attacks, which Cyrus does not use, and helps only an ally who fights unarmed. It is not worth a slot."""),

c('Flames of Ego', '040000', 'BDD',
  """A creature within 120 feet attempts a Will save. On a success it glows and is fascinated with itself for a round, spending at least one action that turn on an arrogant display; on a failure this lasts a minute and it cannot act with hostility toward a creature until that creature acts against it; on a critical failure it must spend two actions a turn on the display.""",
  """Flames of Ego costs its target an action even on a successful save, and on a failure it costs an action every turn for a minute, which works much like slowing the enemy. It has no incapacitation trait and can go into a Spellstrike, since it targets Will. Cyrus's own Strike counts as hostile, so the target can still fight him, but the lost action each turn remains. It is a good single-target control spell, especially against a creature with a weak Will.""",
  change='It costs the target an action even on a success, and one every turn for a minute on a failure, without the incapacitation trait.'),
]
