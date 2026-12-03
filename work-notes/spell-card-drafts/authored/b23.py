import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Iron Gut', '000002', 'DCD',
  """For an hour, Cyrus's throat and stomach become elastic and tough, and he can store one object of light Bulk or less in his stomach, storing or retrieving it with an Interact action. He gains +4 to Conceal the Object unless someone searches his mouth and stomach, and anything still inside when the spell ends is expelled for 1d6 damage; at rank 3 it lasts 8 hours.""",
  """Iron Gut is a smuggling spell: a key, a vial, a letter or a ring can pass through a thorough search inside Cyrus's stomach. That suits an infiltration where the group must give up its belongings at a gate, but it holds only one small object and the need comes with a plan. A scroll carried for that purpose is the right way to have it."""),

c('Lock Item', '010000', 'CDD',
  """An object held by a creature within 30 feet becomes fused to its hand on a failed Reflex save, for a round on a success, 4 rounds on a failure or a minute on a critical failure. Disarming or stealing it becomes harder, and dropping, stowing or swapping it takes an action and a Reflex save; a willing creature can choose to fail, and every second rank adds another object or creature.""",
  """Lock Item can stop an enemy from dropping its weapon to draw a potion, a wand or another weapon, or it can protect Aspera from being disarmed for a minute. Neither use comes up often, and in a fight the effect on an enemy is mainly an extra action and a save when it wants to change what it holds. It is a narrow use of a rank-2 slot."""),

c('Magic Mouth', '000002', 'CCD',
  """Cyrus places a message of up to 25 words on a creature or object he touches, along with a trigger. When the trigger occurs within 30 feet, an illusory mouth appears on the target and speaks the message, and the spell ends.""",
  """Magic Mouth leaves a warning, a greeting or a signal that plays when something happens, such as someone entering a room the group has left. Embed Message does the same with a choice of voice and language, though Magic Mouth can also be placed on a creature that is not willing. A scroll is enough for the rare plan that needs it."""),

c('Magnetic Attraction', '010001', 'CDD',
  """Up to 10 metal objects totalling 1 Bulk or less within 60 feet fly to Cyrus's hands or his feet, or to a larger metal object he designates as a lodestone. Objects held or secured by a creature require a Disarm attempt using a spell attack roll in place of Athletics.""",
  """Magnetic Attraction can take keys, coins or a dagger from across a room, or try to pull a small metal weapon from an enemy's grip at range. Disarming with a spell attack roll usually only loosens the grip, and only small weapons and objects qualify. Its uses are scattered and minor, so it rarely earns a slot."""),

c('Magnetic Repulsion', '000100', 'DDD',
  """For a minute, metal shies away from Cyrus: attacks against him with metal objects take −1, or −2 from creatures made of metal, and squares beside him are difficult terrain for creatures in metal armour. In return he needs an extra Interact action before using a metal object, including Striking with a metal weapon, and he is slowed 1 if he wears metal armour.""",
  """Magnetic Repulsion gives a small defence against metal weapons at a heavy cost. Aspera is a metal-headed polearm, so every Strike would need an extra action, which makes Spellstrike almost impossible to fit into a turn, and his lattice armour, woven from metal cables, would leave him slowed as well. It works directly against his fighting.""",
  change='It makes Cyrus spend an extra action before every Strike with Aspera and slows him in metal armour.'),

c('Metal Reverberation', '300000', 'CDD',
  """Cyrus strikes a conjured tuning fork at a metal object within 30 feet, and whenever he casts the spell and the first time he sustains it each round, up to a minute, it deals 1d12 sonic damage to all creatures in the object's space and adjacent spaces with a basic Fortitude save. Every second rank adds 1d12.""",
  """Metal Reverberation deals small sonic damage around a metal object each round, which can include a metal-armoured enemy and anyone standing beside it. Keeping it going costs the action he needs for recharging his Spellstrike, the damage is low for a slot, and it reaches allies who are fighting next to the target. It is not a good trade for a magus."""),

c('Misdirection', '000002', 'CCD',
  """Over a minute, Cyrus makes the magical aura of one creature or object look like that of another until his next daily preparations, so detection effects read the second target's aura in place of the first. A creature reading the aura can try to disbelieve it, and he can dismiss the spell from up to a mile away.""",
  """Misdirection disguises a magic item or a creature's magic as something else, such as making Aspera read as the aura of an ordinary tool or making an enchanted person appear unremarkable to a detection spell. Disguise Magic covers the same need more simply, and the occasions are planned, so a scroll is enough."""),

c('Pave Ground', '000020', 'DDD',
  """For as long as Cyrus sustains it, up to a minute, a 60-foot line along the ground loses its non-magical earthen difficult terrain, such as rubble, sand or rough earth, and he can attempt to counteract magical earthen difficult terrain there. Higher ranks lengthen the line.""",
  """Pave Ground clears a path through rubble or sand so that Cyrus and his allies can move freely, which suits a fighter who depends on reaching flanking squares. It costs an action each round to keep, which he needs for recharging, and it only works on earthen terrain. Fights on such ground are rare enough that it is not worth a slot."""),

c('Peaceful Rest', '000001', 'DCD',
  """A corpse Cyrus touches does not decay, cannot be turned into an undead creature and is left alone by vermin until his next daily preparations, and the time does not count against spells such as raise dead. At rank 5 it lasts indefinitely for 6 gp of embalming fluid.""",
  """Peaceful Rest preserves a fallen ally until they can be raised and stops an enemy necromancer from using the dead, which can matter after a hard fight. A divine ally can usually cast it, so Cyrus needs it only as a scroll for when no one else can."""),

c('Penumbral Disguise', '000001', 'DDD',
  """For 10 minutes, shadows wrap a willing creature Cyrus touches, giving +1 to Stealth checks to Hide in dim light or darkness and masking its features there unless an observer Seeks. Creatures with darkvision see it normally; higher ranks raise the bonus and defeat darkvision.""",
  """Penumbral Disguise hides a creature's identity in the dark, which could keep Cyrus from being recognised on a night-time errand. Most enemies who matter can see in the dark, and a hood or Illusory Disguise does as much, so it is not worth a slot."""),
]
