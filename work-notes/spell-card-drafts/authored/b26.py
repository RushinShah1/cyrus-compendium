import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Tremorsense', '000002', 'CCC',
  """For 10 minutes, Cyrus gains tremorsense as an imprecise sense out to 30 feet, detecting creatures that move along or burrow through the surface he stands on. It lasts an hour at rank 3 and 8 hours at rank 5.""",
  """Tremorsense lets Cyrus locate an invisible creature that is walking near him, which turns it from undetected into merely hidden and lets him aim at its square. It also warns of burrowing enemies. It does nothing against fliers or creatures that stand still, and See the Unseen deals with invisibility better, so it is a backup for a scroll or a long-lasting wand rather than a slot."""),

c('Umbral Extraction', '100001', 'DDD',
  """For 3 rounds, Cyrus can use the Steal action against an enemy spellcaster within his reach to take one of its prepared spells or spontaneous slots at random, dealing a little mental damage and storing the spell in a temporary slot he can cast it from. One attempt comes with the casting.""",
  """Umbral Extraction depends on a Thievery check to Steal from an enemy caster within reach in the middle of a fight, and the spell it takes is chosen at random and is one rank below the slot spent. The trade is uncertain at best and costs him the actions he needs for Spellstrike, so it is not worth a slot.""",
  change='It relies on a Thievery check to Steal within reach and takes a random, lower-rank spell, which is too uncertain to be worth a slot.'),

c('Uncover Device', '000001', 'DDD',
  """For a minute, Cyrus channels electricity through a metal trap or device within 60 feet, gaining +2 to Thievery checks to Disable it and to Aid an ally doing so.""",
  """Uncover Device helps disarm one metal trap or lock, which is the job of the ally who handles Thievery. A +2 bonus for one device does not justify a slot or an item for Cyrus."""),

c('Vanish Weapon', '020000', 'CDD',
  """A reaction when a creature hits Cyrus with a melee weapon Strike without a critical hit, or misses him: he attempts to Disarm it using a melee spell attack roll, with no hand needed. If the weapon is knocked free, it vanishes into an extradimensional space from which he can draw it until the end of his next turn.""",
  """Vanish Weapon lets Cyrus try to Disarm an attacker without letting go of Aspera, and a weapon it knocks free is taken away rather than left on the ground. It uses his spell attack modifier against the attacker's Reflex DC, and a Disarm usually only loosens a grip unless it critically succeeds. It costs his reaction, which he keeps for Reactive Strike, so it suits a fight against one enemy whose weapon is its main threat."""),

c('Veil Of Spirits', '002000', 'DDD',
  """Over three actions, Cyrus fills a 20-foot burst within 120 feet with a spiritual mist for a minute. Each creature that starts its turn there attempts a Reflex save and is dazzled for a round on a success, or dazzled and given weakness to spirit damage on a failure.""",
  """Veil of Spirits takes a whole turn and dazzles everyone who starts a turn in it, allies included. Its weakness to spirit damage only helps an ally who deals spirit damage, and Cyrus does not, so for him it is a turn spent on a mild penalty that hampers his own side as well.""",
  change='Judged on its own, it costs a whole turn for dazzling that also hits allies, and its weakness helps only spirit damage.'),

c('Voice on the Breeze', '000002', 'DCD',
  """Cyrus whispers a message of up to 25 words into the wind, which carries it to a familiar place within 10 miles at a speed he chooses and whispers it there, whether or not anyone is present. At rank 4 it reaches 1,000 miles and carries 100 words.""",
  """Voice on the Breeze sends a one-way message to a place rather than a person, such as a safe house or an ally's camp, which works only if someone is there to hear it. Sending reaches a particular creature and allows a reply, so this is useful mainly as a cheaper scroll for leaving word at a known location."""),

c("Warrior's Regret", '201000', 'CDD',
  """A creature Cyrus touches attempts a Will save. On a success, at the end of its next turn it takes 1d8 mental damage for each different creature it damaged that turn, up to 4d8; on a failure this repeats every turn until it spends a round harming no one, and on a critical failure until it atones. Every second rank adds 1d8 per creature.""",
  """Warrior's Regret punishes an enemy for attacking, and it can go into a Spellstrike since it targets Will. Most enemies damage only one or two creatures a turn, so the damage is small, and it is largest against creatures with area attacks or many attacks. It never stops the enemy fighting, so it is a weak use of a rank-2 slot."""),

c('Watchdog', '000002', 'DDD',
  """Over 10 minutes, Cyrus sets his companion to guard a spot for up to 8 hours while he stays within a mile. When any creature comes within 30 feet of it, he is alerted as by alarm and sees the creature through his companion's eyes, and when the spell ends the companion teleports to him.""",
  """Watchdog lets the familiar Cyrus gains at level 9 stand guard over a camp's entrance and show him whoever approaches. Alarm does the same job from a rank-1 slot, or a cheap wand, without putting the familiar in harm's way, so this is not worth a slot."""),

c('Waterproof', '000001', 'DDD',
  """For an hour, an object of up to 10 Bulk that Cyrus touches cannot get wet and gains acid resistance 10 and +2 to saves and DCs against damaging water and acid effects. It lasts a day at rank 4 and permanently at rank 8.""",
  """Waterproof keeps a spellbook, a map or a pack dry while crossing a river. Oilcloth and a sealed case do the same, so it is not worth a slot or an item."""),

c('Bind Undead', '010001', 'DDD',
  """Cyrus takes control of a mindless undead creature within 30 feet whose level is no higher than the spell's rank, which becomes his minion for a day. Any hostile action by him or an ally against it ends the spell.""",
  """Bind Undead turns a weak mindless undead into a servant for a day, which can carry loads or walk ahead to set off traps. It affects only undead far below Cyrus's level, and in a fight commanding the minion costs the action he needs for recharging his Spellstrike, so it adds little."""),
]
