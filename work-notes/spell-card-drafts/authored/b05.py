import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Bonewall Bulwark', '220200', 'BDD',
  """Cyrus raises a wall of bones 10 feet high and 10 feet long that passes within 5 feet of him and lasts a minute, with AC 10 and 30 Hit Points, giving cover against creatures on the far side. At the start of each of his turns, its limbs can attack one creature within 5 feet of the wall with his spell attack modifier for 3d10 bludgeoning damage; each rank adds 1d10 and 10 Hit Points.""",
  """Bonewall Bulwark gives Cyrus a free attack at the start of every turn for a minute, with no action and no need to sustain it, so its damage adds up over a whole fight. Placed beside the spot where he means to hold, it also gives him cover from enemies on the other side and narrows the ways they can reach him or his allies. Two actions in the first round buy several rounds of extra damage, which suits the turns when he casts instead of striking.

The attacks use his spell attack modifier, which is lower than Aspera's, and they only reach creatures within 5 feet of the wall, so a mobile enemy can stay clear of it. The wall is easily destroyed if the enemy decides to break it. It is a good choice in a fight he expects to hold in one place, such as a corridor or a doorway, and less useful in an open one.""",
  change='It attacks a creature beside it every round for a minute without any action, which adds steady damage for a single casting.'),

c("Caster's Imposition", '000001', 'DCD',
  """Over three actions, Cyrus curses a creature within 60 feet so that on a failed Will save it cannot take part in a ritual it cannot cast alone, nor use spells provided by a coven, for a minute. The duration becomes an hour at rank 4 and a day at rank 5.""",
  """Caster's Imposition does nothing in an ordinary fight, and it takes a whole turn. Its use is stopping a ritual or a coven: removing one participant can make a ritual impossible to perform or strip a hag coven of its shared spells. That situation is rare and usually known in advance, so a scroll carried for it is the most the spell deserves.""",
  change='It only stops a creature joining rituals or a coven, which almost never comes up, so it is not worth a slot; a scroll covers the rare case.'),

c('Conjured Conveyance', '000002', 'CCC',
  """Over three actions, Cyrus conjures a wooden vehicle for an hour, a skiff, a wagon or a one-person cycle, piloted with Arcana, Driving Lore or Nature against his own spell DC. The wagon carries a pilot and three passengers at 35 feet; each rank adds an hour and makes the vehicle sturdier.""",
  """Conjured Conveyance moves the group faster than walking for an hour or two, and Cyrus can pilot it himself with Arcana, one of his best skills. It cannot carry the whole group with its pilot, it lasts only a few hours even when heightened, and it does nothing in a fight. A scroll or wand is enough for the days when the group has to cover ground quickly."""),

c('Deep Sight', '000003', 'DDD',
  """For an hour Cyrus gains darkvision, or greater darkvision if he already has darkvision. At rank 7 it lasts until his next daily preparations.""",
  """Deep Sight does something Cyrus needs, since as a human he cannot see in darkness. Darkvision does the same from a rank-2 slot, can be cast on an ally from rank 3 and lasts all day from rank 5, while Deep Sight works only on him and needs rank 7 to last the day. There is no reason to carry it in place of Darkvision.""",
  change='Darkvision does the same from a lower rank, can be cast on allies and lasts all day earlier.'),

c('Excise Lexicon', '000001', 'DDD',
  """A creature within 30 feet that shares a language with Cyrus attempts a Will save, and on a failure forgets one ordinary word he chooses, in every language it knows, for a day, or permanently on a critical failure. A success removes it for a minute, a critical success tells the target what he tried, and every second rank removes another word.""",
  """Excise Lexicon could stop a guard understanding the word for intruder or a witness repeating a particular word, but it cannot remove a name and needs a failed Will save. Uses like that are rare and depend on the GM's view of what a missing word prevents, and the spell does nothing in a fight. It is not worth a slot or an item."""),

c('Gasping Marsh', '303000', 'CDD',
  """Invisible poison gas fills a 10-foot burst within 30 feet for as long as Cyrus sustains the spell, up to a minute. Each breathing creature that starts its turn there takes 4d6 poison damage with a basic Fortitude save, becomes sickened 1 on a failure, and is then immune for a minute; each time he sustains it, he can move the gas to a new area within range.""",
  """Gasping Marsh can be centred on his target's square through Expansive Spellstrike, and each creature in it takes moderate poison damage at the start of its turn and may be sickened. Sustaining it lets him move the gas onto another group each round, but every action spent that way is one he needs for recharging. Many of the enemies most likely to be fought in groups, such as undead and constructs, are immune to poison or do not breathe, and the damage arrives only when each creature's turn begins. Rank-3 slots have more dependable area spells."""),

c("Ibex's Harvest", '000200', 'CDD',
  """With one action Cyrus gives a willing creature he touches 10 temporary Hit Points for a minute, and with two actions gives the same to two willing creatures within 20 feet. With three actions, one creature in a 10-foot emanation takes 2d8 mental damage with a basic Will save while each other creature there gains 5 temporary Hit Points; each rank adds 3 temporary Hit Points and 1d8 damage.""",
  """Ibex's Harvest is a quick way to shield himself or an ally for a fight, with temporary Hit Points that cost only one action. The amount is modest for a rank-3 slot, temporary Hit Points do not add together, and False Vitality already gives Cyrus as many for a whole day from a lower slot. Its real use is protecting an ally who is about to take a beating, which is worth an action but rarely a slot."""),

c('Lashing Rope', '200000', 'DDD',
  """Cyrus animates up to 50 feet of rope within 50 feet, which wraps around him for as long as he sustains the spell, up to a minute. When he casts it and each time he sustains it, he can make a melee Strike with the rope, a spell attack with reach and the trip trait for 3d6 slashing damage that counts toward his multiple attack penalty; every second rank adds 2d6.""",
  """Lashing Rope gives Cyrus a weapon with reach and the trip trait that attacks with his spell attack modifier, and that is something he already has in Aspera, which attacks with a better modifier and deals more damage with its runes. Each Strike with the rope also counts toward his multiple attack penalty, so it adds nothing to a turn that Aspera would not do better. It is not worth a slot.""",
  change='The rope duplicates what Aspera already does, with a lower attack modifier and less damage.'),

c('Overwhelming Memory', '024000', 'BDD',
  """Cyrus forces a creature within 30 feet to relive a memory he chooses, for as long as he sustains the spell, up to a minute: gleeful stops it using reactions, romantic fascinates it, terrifying makes it frightened 1 and tragic dazzles it. On a successful Will save the memory lasts until his next turn, and on a failure the target is also stupefied 2, or stupefied 3 on a critical failure, for the spell's duration.""",
  """Overwhelming Memory has an effect on any result but a critical success, and it can go into a Spellstrike because it targets Will. The choice of memory lets him fit the effect to the turn: the terrifying memory frightens an enemy as Fear does, and the gleeful memory stops it using reactions, so his allies can move past it or cast beside it without provoking. On a failed save the target is also stupefied for as long as he sustains the spell, which cuts into an enemy caster's spell DC and makes its spells fail some of the time.

The memory itself lasts only a round, and keeping the stupefied condition going costs the action he needs for recharging. Creatures immune to mental or emotion effects ignore it. It is a good single-target debuff against a spellcaster, though heightened Fear reaches more enemies from the same slot.""",
  change='It has an effect even on a successful save and adds lasting stupefied on a failure, which makes it a real debuff against spellcasters.'),

c('Pyrotechnics', '004001', 'CCD',
  """Cyrus turns a fire within 120 feet into a 20-foot burst of fireworks or of choking smoke for as long as he sustains the spell, up to a minute. A creature starting its turn in the fireworks is dazzled for a round on a successful Fortitude save and blinded for a round on a failure, or for a minute on a critical failure; the smoke hinders sight and sickens creatures that fail, and each creature saves only once a minute.""",
  """Pyrotechnics can blind every creature in a large area on a failed Fortitude save, and even a success dazzles them, which is a strong effect for a rank-3 slot. It needs a fire to work from, such as a brazier, a campfire, a torch or a creature made of fire, and the burst centres on that fire, so its placement depends on the room more than on where the enemies stand. It affects allies in the area as well, and it cannot go into a Spellstrike because it targets a fire.

In a fight around fires or torches it can decide the opening round, and elsewhere it cannot be cast at all. That makes it a spell to carry as a scroll for places where fire is known to be present, rather than one to prepare."""),
]
