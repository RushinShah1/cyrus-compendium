import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Enervation', '502000', 'BDD',
  """A 30-foot line of void energy forces every living creature in it to attempt a Fortitude save. A success deals 2d8 persistent void damage, a failure 4d8 persistent void damage and drained 1, and a critical failure the same damage with drained 2 and doomed 1; every second rank adds 1d8 on a success and 2d8 on a failure.""",
  """Enervation is a line, so it works with Expansive Spellstrike, and from level 12 it is a Fortitude payload for Sprinting Spellstrike, which carries the line along his path through a group. Its damage is persistent, so it keeps working through the turn he spends recharging, and even a successful save leaves a creature taking persistent damage. A failure also drains the target, which costs it Hit Points and weakens its Fortitude for the rest of the day.

It does nothing to undead or constructs, which rules it out against some of the enemies most often fought in groups, and persistent damage can end early on a lucky flat check. Against living enemies it is one of the better lines he can choose, and most of his line spells target Reflex, so it adds a Fortitude option.""",
  change='It is a line with strong persistent damage on a Fortitude save, which makes it a good Sprinting Spellstrike payload against living enemies.'),

c('Enhance Senses', '000001', 'DDD',
  """For an hour, a willing creature within 30 feet gains low-light vision, or darkvision if it already has low-light vision, and the range of its imprecise senses doubles. Every second rank adds a target.""",
  """Enhance Senses gives Cyrus, a human, only low-light vision, which does nothing in true darkness. Darkvision gives him what he actually needs from rank 2, and the spell's other benefit, doubling imprecise senses he does not have, adds nothing. It is useful only for an ally who already sees in dim light.""",
  change='For a human it grants only low-light vision, and Darkvision gives him more from a lower rank.'),

c('False Nature', '000003', 'CBC',
  """Over three actions, Cyrus makes an object he holds or that is unattended appear to be a different, unspecific kind of object until his next daily preparations, such as a stone or an antidote. Anyone who saw it before can attempt a Will save, and on a failure their memory of it is rewritten too; others must handle it to try to see through it.""",
  """False Nature can make a weapon look like a walking stick, a stolen relic look like a paperweight or a poison look like a remedy, and it even rewrites the memories of those who saw the object before. Because it lasts all day, it covers a whole infiltration or a long journey through hostile territory. It is a planned deception, so a scroll or wand suits it better than a slot."""),

c('Fetch', '000001', 'DDD',
  """With one action, Cyrus sends his companion teleporting to a spot within 120 feet, where it can perform one Interact action, before it teleports back. He cannot Command the companion in the same turn.""",
  """Fetch lets the familiar Cyrus gains at level 9 grab an object or pull a lever across a room in a single action. That is occasionally clever, but Telekinetic Hand and Far-Flung Fetch do most of the same from lower ranks, so it is not worth a rank-4 slot."""),

c('Filter Air', '000200', 'CDD',
  """A reaction when Cyrus knowingly breathes in an inhaled poison or disease: for a minute, his saves against inhaled poisons and diseases are one degree better than he rolls.""",
  """Filter Air turns a dangerous poison cloud into a minor one for Cyrus, which matters against enemies or traps that rely on poison gas. It protects only him, it needs a rank-4 slot held for the occasion, and a scroll would have to be in his hand at the moment of exposure, which Aspera does not allow. It is worth preparing only when poison gas is expected."""),

c('Fulminating Impact', '200100', 'CDD',
  """Cyrus makes a melee Strike that deals an extra 1d6 electricity and 1d6 sonic damage on a hit, and afterwards his melee Strikes deal an extra 1 electricity and 1 sonic damage for a minute. At rank 8 the first Strike adds 1d12 of each and later Strikes 1d4 of each.""",
  """Fulminating Impact takes two actions to make a single Strike with a small bonus, which is the same cost as a Spellstrike that delivers a whole spell. It has no attack roll or save of its own, so it cannot go into a Spellstrike, and the lasting bonus of 2 damage a Strike is very small for a rank-4 slot. It is a poor trade for a magus."""),

c('Glass Form', '000300', 'CCD',
  """For 10 minutes, a willing creature Cyrus touches becomes living glass: it is concealed, has no scent and cannot bleed, and gains resistance 5 to acid, cold, electricity and piercing but weakness 5 to sonic and bludgeoning, and shatter affects it as an object. Each time a resistance or weakness applies, the duration drops by a minute; every second rank adds 5 to both.""",
  """Glass Form makes Cyrus concealed for up to ten minutes, so every attack against him has a one-in-five chance to miss, and adds useful resistances. Its weakness to bludgeoning is a heavy price, since clubs, hammers, fists and many monsters' slams deal it, and each hit of a relevant type also shortens the spell. It is a good defence against an enemy known to deal piercing or elemental damage, and a poor one otherwise."""),

c('Hop, Skip, Jump', '000030', 'CDD',
  """Cyrus chooses two unoccupied spaces he can see within 120 feet. At the end of his turn he teleports to the first, at the end of his next turn to the second, and at the end of the turn after that back to where he started, landing nearby if a space is occupied.""",
  """Hop, Skip, Jump lets Cyrus attack and then vanish to a safe square at the end of each turn, so enemies who want to strike back must come to him. The destinations have to be chosen in advance, which is hard to plan in a moving fight, and Dimensional Assault and, from level 10, Dimensional Disappearance give him teleports he can aim on the spot. It is rarely the better choice."""),

c('Incarnate Shadow Minuet', '214000', 'CDD',
  """Over three actions, Cyrus's shadow dances to a spot within 30 feet, and every enemy within 20 feet of it attempts a Will save: on a success it is off-guard for a round, and on a failure it also takes 4d6 spirit damage, or 8d6 on a critical failure. At the end of his next turn the shadow returns and leaves a 20-foot burst of darkness centred on Cyrus for a minute; each rank adds 2d6 or 4d6.""",
  """Incarnate Shadow Minuet makes every enemy in a large area off-guard even on a successful save, which turns on Laughing Shadow's extra damage and helps every ally's attacks for a round. It takes a whole turn to cast, though, and when it ends it surrounds Cyrus with magical darkness that he cannot see through without darkvision, which spoils his own fighting and his allies' for a minute. That drawback outweighs the benefit."""),

c('It Is Written', '000300', 'DDD',
  """A mythic spell that costs a Mythic Point: until the end of his next turn, Cyrus can make one attack roll, Perception check, save or skill check that serves a destiny he envisions at mythic proficiency. He is then immune for an hour.""",
  """It Is Written requires a Mythic Point, which only a mythic character has, and Cyrus is not one. It has no place in his spellbook."""),
]
