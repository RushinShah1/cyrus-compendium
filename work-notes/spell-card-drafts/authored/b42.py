import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Personal Ocean', '000200', 'DCD',
  """For a minute, Cyrus is wrapped in a bubble of seawater that fills his space and moves with him; he breathes and perceives normally and gains a swim Speed. The rules of aquatic combat apply to him and to attacks against him, he cannot use fire, and he puts out fires he moves through.""",
  """Personal Ocean applies the rules of fighting underwater to Cyrus. Enemies take a −2 penalty with bludgeoning and slashing attacks against him, and he gains resistance 5 to acid and fire, but his own slashing Strikes with Aspera take the same −2 penalty and he cannot cast fire spells such as Ignition. Because the spell gives him a swim Speed, he is not off-guard while it lasts.

Its best use is crossing a burning building or fighting through fire, where it protects him and puts out the flames he walks through. That is too rare to justify a rank-6 slot, but a scroll is worth carrying when such a place is expected.""",
  change='The aquatic combat rules give him resistance 5 to acid and fire, which makes a scroll worth carrying for fire-heavy places.'),

c('Seize Identity', '201003', 'DDD',
  """A mythic spell that costs a Mythic Point: an intelligent creature within 30 feet attempts a Will save, and unless it critically succeeds, Cyrus takes on its appearance and voice and it cannot speak, for as long as he sustains the spell, with mental damage on a failure. Each time he sustains it, the target ages, taking void damage and growing enfeebled on a failed save.""",
  """Seize Identity requires a Mythic Point, which only a mythic character has, and Cyrus is not one. It has no place in his spellbook, however well it would suit an infiltration."""),

c("Siege Weapon's Blessing", '000100', 'DDD',
  """Over three actions, Cyrus blesses a mounted siege weapon for a minute, so checks to Load it are rolled twice taking the better result, and creatures caught in its area roll their saves twice taking the worse. At rank 9 it lasts 8 hours.""",
  """Siege Weapon's Blessing helps only a crew working a siege engine in a battle between armies. The group is unlikely to fight that way, so it is not worth a slot or an item."""),

c('Skeleton Army', '500000', 'CDD',
  """Over three actions, a Huge army of skeletal hulks rises within 100 feet until the end of Cyrus's next turn. On arrival it deals 4d8 slashing damage to enemies within 20 feet of it with a basic Reflex save, and when it departs it throws skulls that deal 6d6 piercing damage to enemies in a 20-foot burst within 30 feet, frightening those that critically fail.""",
  """Skeleton Army is not a minion that needs commanding: it strikes enemies twice over two turns, affecting only enemies in large areas, so it can be dropped into a melee without harming allies. Its damage is modest for rank 6 and it adds almost nothing else, and it takes a whole turn to cast, so it cannot go into a Spellstrike. It is a reasonable area spell for a magus only when allies are mixed in with the enemies.""",
  change='It deals area damage to enemies only, twice, rather than summoning a minion that needs an action every turn.'),

c('Tentacular Innervation', '022000', 'DDD',
  """Cyrus grows a mass of tentacles from one limb and makes an unarmed Strike with 10 extra feet of reach. On a hit the target is sickened 1 and grabbed by the tentacles, unable to move beyond their reach, until it Escapes or severs them; the tentacles last a minute.""",
  """Tentacular Innervation depends on an unarmed Strike, which Cyrus makes with far less accuracy and damage than a Strike with Aspera, and it cannot go into a Spellstrike. The tether it creates is useful in principle, but Tether and Restraining Chains do the same from lower slots without giving up his weapon."""),

c('True Seeing', '000004', 'CBC',
  """For 10 minutes, Cyrus sees things within 60 feet as they really are: the GM rolls a secret counteract check against each illusion or transmutation there to decide whether he sees through it, without ending it.""",
  """True Seeing lets Cyrus see through disguises, illusory walls and shapechanged creatures, which matters greatly against an impostor or an enemy who hides behind illusions. Truesight does the same in the remaster and states clearly which effects it covers, so this legacy version is the less certain of the two. A scroll used when deception is expected is the right way to have it."""),

c('Corrosive Body', '100300', 'CDD',
  """For a minute, Cyrus becomes living acid: he is immune to acid, any creature that touches him or damages him with an unarmed or non-reach melee attack takes 3d6 acid damage, and the first time each round he deals acid this way he gains 3d6 temporary Hit Points. His acid spells deal an extra die and his unarmed attacks extra acid; at rank 9 the damage and temporary Hit Points increase.""",
  """Corrosive Body punishes every enemy that strikes Cyrus from beside him with an ordinary weapon or its body, and turns that damage into temporary Hit Points for him, so it suits a fight against brutes that close to melee. It is not a battle form, so he keeps Aspera and Spellstrike. The retaliation damage is small for rank 7, enemies with reach avoid it entirely, and its other benefits apply to acid spells and unarmed attacks he rarely uses. It is a narrow defensive choice."""),

c('Dancing Fountain', '320020', 'CDD',
  """Over three actions, a shallow pool spreads in a 30-foot burst centred on Cyrus for as long as he sustains the spell, up to a minute, and each round it performs a display he chooses, never the same twice running. It can push one creature 15 feet on a failed Reflex save, fill the area with concealing spray, or crash down in a 10-foot burst for 10d6 bludgeoning damage with a basic Reflex save.""",
  """Dancing Fountain offers damage, forced movement or concealment each round, but it takes a whole turn to cast and an action every round to keep, which is the action Cyrus needs for recharging his Spellstrike. Its damage is low for rank 7 and its displays alternate whether he wants them to or not. It suits a caster who stands back rather than a magus."""),

c('Diabolical Mantle', '000301', 'CDD',
  """For a minute, Cyrus takes on infernal essence: greater darkvision, immunity to fire, resistance 5 to physical damage except silver and to poison, and weakness 5 to holy damage, and the damage he deals has the unholy trait. Once during the spell he can cast a rank-4 translocate as an innate spell.""",
  """Diabolical Mantle makes Cyrus immune to fire and gives him some resistance to weapons and poison, plus a free Translocate, which suits a fight against fire-using enemies. Its physical resistance is small at rank 7, and its weakness to holy damage and the unholy trait on his attacks can work against him alongside holy allies and their effects. It is a narrow choice."""),

c('Final Fate of The Locust Host', '304000', 'DDD',
  """A mythic spell that costs a Mythic Point: over three actions, Cyrus conjures the vermin-ridden corpse of Deskari within 500 feet until the end of his next turn. On arrival it sickens living enemies within 60 feet, and on departure a swarm deals piercing and poison damage to enemies within 60 feet.""",
  """Final Fate of the Locust Host requires a Mythic Point, which only a mythic character has, and Cyrus is not one. It has no place in his spellbook."""),
]
