import sys
sys.path.insert(0, '/home/claude/work/tools')
from cardlib import c

CARDS = [
c('Wyvern Sting', '300000', 'CDD',
  """Cyrus touches a creature for 3d4 piercing damage, and if it is hurt it attempts a Fortitude save against wyvern venom. A success deals 5d6 poison damage, while a failure afflicts it with the venom, which deals 5d6 to 8d6 poison damage each round for up to 6 rounds as long as it keeps failing its saves.""",
  """Wyvern Sting can be delivered through a Spellstrike, which carries its touch to the end of Aspera's reach, and it targets Fortitude. Against a creature that keeps failing its saves the venom adds up to heavy damage over a few rounds, but the first round's damage is modest for rank 5, and a creature immune to poison, which includes most undead, constructs and elementals, takes only the small piercing damage. Rank-5 slots have more dependable Fortitude spells."""),

c('Aura of the Unremarkable', '000003', 'CBD',
  """For as long as Cyrus sustains it, up to a minute, he and his allies within a 30-foot emanation seem completely ordinary to other creatures there that fail a Will save, whatever they are doing. Any hostile act against a creature or its allies breaks the effect for them, and observers who later discuss the events can attempt new saves.""",
  """Aura of the Unremarkable lets the group do something conspicuous in plain view, such as searching an office while a clerk watches, questioning someone in a busy street or slipping past a checkpoint with something they should not have. It suits the infiltration and investigation that Cyrus leads, and creatures that fail may never remember what they saw. It breaks the moment anyone acts with hostility, it needs sustaining, and creatures that succeed see everything, so it supports a plan rather than replacing one. A scroll read for a particular job is the best way to have it."""),

c('Bound in Death', '100200', 'CDD',
  """Cyrus links his life to an enemy within 60 feet for as long as he sustains the spell, up to a minute. Each time he takes damage, the enemy attempts a Will save and on a failure takes half the damage in his place, and when he sustains the spell he can deal 6d8 damage to himself to pass on in the same way.""",
  """Bound in Death halves the damage Cyrus takes from one hit each round while the linked enemy keeps failing its saves, and passes that half to the enemy. For someone who stands at the front, that is a real defence, but a successful save gives no protection for a round, and keeping the link costs the action he needs for recharging. Dealing damage to himself in the hope of passing half of it on is a poor trade. It is a weak use of a rank-6 slot."""),

c('Crimson Breath', '201000', 'CDD',
  """Cyrus exhales a crimson mist at a creature he touches, which attempts a Fortitude save. A success deals 8d6 poison damage, while a failure afflicts it with breath of the mantis god, a poison whose stages deal 3d6 or more persistent bleed damage and drain the target, with a new stage each minute.""",
  """Crimson Breath can go into a Spellstrike as a Fortitude payload, but its results are uneven. A successful save deals moderate poison damage at once, while a failure deals less in the first round and relies on persistent bleed and the drained condition to do its work over the rest of the fight. The poison's later saves are against his spell DC. Creatures immune to poison avoid both, and many of them are also immune to bleed. Rank-6 slots have stronger Fortitude spells."""),

c('Ravenous Darkness', '220000', 'DDD',
  """Over three actions, Cyrus fills a 20-foot burst within 120 feet with magical darkness for a minute, as a rank-4 darkness spell. He makes a spell attack against each creature's Fortitude DC, and those hit take 4d6 bludgeoning damage and have shadowy teeth attached, which reduce their Speed by 10 feet, stop them Stepping and deal 1d6 damage at the end of each of their turns in the area.""",
  """Ravenous Darkness hampers creatures inside it, but it takes a whole turn, its damage is very low for rank 6, and the darkness blinds Cyrus and any ally without darkvision as surely as it blinds the enemy. A spell that makes his own side unable to see is a poor choice for someone who needs to find flanking squares and judge his reach.""",
  change='Three actions for very low damage, inside darkness that hampers Cyrus and his allies, is not worth a rank-6 slot.'),

c('Suffocate', '130000', 'BDD',
  """Cyrus draws the breath from a living creature within 30 feet that needs to breathe, dealing 4d8 bludgeoning damage as nonlethal damage on a Fortitude save, with half on a success. On a failure it must hold its breath for as long as he sustains the spell, up to a minute, and on a critical failure it takes double damage and falls unconscious, suffocating; it has the incapacitation trait, and at rank 9 it affects five creatures.""",
  """Suffocate's damage is low, but a failed save forces the target to hold its breath, and under the suffocation rules a creature that speaks, including to cast a spell, loses all its air at once and falls unconscious, while one that attacks or casts loses two rounds of air each turn. An enemy spellcaster that fails is therefore close to helpless, and a fighter that keeps attacking runs out of air within a few rounds. It targets Fortitude, which is usually a caster's weakest save, and it can go into a Spellstrike.

All of that lasts only while Cyrus sustains the spell, which costs the action he needs for recharging, and the incapacitation trait gives enemies of more than twice its rank a better save. Undead, constructs and other creatures that do not breathe are immune.""",
  change='A failed save makes the target hold its breath, which knocks out a caster that speaks and wears down any enemy that keeps fighting.'),

c('Temporal Ward', '030001', 'CBD',
  """Over three actions, Cyrus wards a door or container for 10 minutes, optionally with a password. A creature that tries to open or pass through it attempts a Will save: on a success it must spend an extra action, on a failure its action is wasted, it returns to where it began its turn and its turn ends, and on a critical failure it is also confused for a minute.""",
  """Temporal Ward turns a doorway into a barrier that costs each enemy its turn on a failed save, which can hold a room against a larger force or stop pursuers after a retreat. Only creatures with expert Perception and Thievery can find and disarm it. It takes a whole turn to set and lasts ten minutes, so it is a spell for a fight that is seen coming or an escape that has been planned, and a scroll carried for that purpose suits it better than a slot."""),

c('Blightburn Blast', '200000', 'DDD',
  """A 15-foot cone of radiation deals 4d6 poison damage with a basic Fortitude save, and creatures that fail contract blightburn sickness, a disease that drains and sickens them. The disease's level is twice the spell's rank and it uses Cyrus's spell DC.""",
  """Blightburn Blast is a cone, so it works with Expansive Spellstrike, but its damage is very low for rank 7 and the disease it inflicts takes days to begin, so it does nothing more during the fight. Creatures immune to poison or disease ignore most of it. It is not worth a slot.""",
  change='Its damage is very low for rank 7 and the disease takes days to begin, so it adds nothing to the fight.'),

c('Chrysopoetic Curse', '025000', 'ACD',
  """A creature within 30 feet attempts a Will save against a golden curse for a minute. On a success its armour and clothing turn partly to gold and it becomes encumbered; on a failure its held weapons and objects also turn to gold, leaving it clumsy 3 and lowering their Hardness by 5; on a critical failure the ground in its space also becomes greater difficult terrain.""",
  """Chrysopoetic Curse is a strong debuff against any enemy that wears armour or clothing and carries a weapon. Even a successful save leaves it encumbered for a minute, which makes it clumsy 1 and takes 10 feet off its Speeds, and a failure makes it clumsy 3, lowering its AC and Reflex by 3 for every ally and making his Trip far easier. It has no incapacitation trait, it targets Will and it can go into a Spellstrike.

It does nothing to a creature that wears and carries nothing, such as most animals, dragons and many other monsters, so it is a spell for days when the enemies are armed and armoured. On those days it is one of the best uses of a rank-7 slot.""",
  change='It encumbers armoured enemies even on a successful save and makes armed ones clumsy 3 on a failure, a strong debuff rather than a story effect.'),

c('Control Sand', '211000', 'CDD',
  """A small sandstorm surrounds Cyrus in a 5-foot emanation for as long as he sustains it, up to a minute, dazzling creatures that enter it or start their turn there unless they succeed at a Fortitude save. He also chooses an effect, which he can change each time he sustains it: a sand shield he can Shield Block with, a jet of sand dealing 8d6 slashing damage to one creature within 30 feet, or a 30-foot sandstorm that deals 6d4 slashing damage and forces creatures to hold their breath.""",
  """Control Sand gives Cyrus several small benefits for the price of an action every round, which is the action he needs for recharging his Spellstrike. The sand shield lets him Shield Block without a hand free, but it costs his reaction. The sandblast's damage is low for rank 7, and the sandstorm harms his allies as much as his enemies. None of its options is strong enough to justify the upkeep."""),
]
